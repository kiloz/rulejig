#!/usr/bin/env bash
# Sync action entry. Rule bytes come from the tagged source remote, not this checkout.
set -euo pipefail

CONSUMER="${GITHUB_WORKSPACE:-.}"
ACTION_PATH="${RULEJIG_ACTION_PATH:?}"
MIRROR_ROOT="$(cd "${ACTION_PATH}/../../.." && pwd)"
CONSTRAINT="${RULEJIG_CONSTRAINT:-latest}"
WANT="${RULEJIG_VERSION:-}"
BASE="${RULEJIG_BASE:-main}"
AUTO_MERGE="${RULEJIG_AUTO_MERGE:-false}"
SOURCE="${RULEJIG_SOURCE:-https://github.com/kiloz/rulejig.git}"
SYNC_TOKEN="${RULEJIG_SYNC_TOKEN:-}"

bash "${MIRROR_ROOT}/tools/rulejig-auto-merge-guard" "$AUTO_MERGE" "$SYNC_TOKEN"
# shellcheck source=../../../tools/factory-rules-common.sh
source "${MIRROR_ROOT}/tools/factory-rules-common.sh"
factory_guard_source "$SOURCE"

PIN=""
if [[ -f "${CONSUMER}/.rulejig/rules-VERSION" ]]; then
  PIN="$(tr -d '[:space:]' < "${CONSUMER}/.rulejig/rules-VERSION")"
elif [[ -f "${CONSUMER}/.factory/rules-VERSION" ]]; then
  PIN="$(tr -d '[:space:]' < "${CONSUMER}/.factory/rules-VERSION")"
fi

TMP="$(mktemp -d "${TMPDIR:-/tmp}/rulejig-sync.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
CLONE_SRC="$SOURCE"
if [[ -d "$SOURCE" ]]; then
  CLONE_SRC="file://$(cd "$SOURCE" && pwd)"
fi
git clone --quiet --bare "$CLONE_SRC" "${TMP}/mirror.git"

pick_version() {
  local tag ver best=""
  if [[ -n "$WANT" ]]; then
    echo "${WANT#v}"
    return
  fi
  while read -r tag; do
    ver="${tag#v}"
    [[ "$ver" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || continue
    if [[ "$CONSTRAINT" == "latest" ]]; then
      best="$ver"
      continue
    fi
    if [[ "$CONSTRAINT" == ^* ]]; then
      local floor="${CONSTRAINT#^}"
      local fmaj="${floor%%.*}"
      local vmaj="${ver%%.*}"
      [[ "$vmaj" == "$fmaj" ]] || continue
      if [[ "$(printf '%s\n%s\n' "$floor" "$ver" | sort -V | tail -1)" == "$ver" ]]; then
        best="$ver"
      fi
    fi
  done < <(git -C "${TMP}/mirror.git" tag -l 'v*.*.*' | sed 's/\^{}//' | sort -V)
  [[ -n "$best" ]] || { echo "error: no tag matches constraint ${CONSTRAINT}" >&2; exit 1; }
  echo "$best"
}

TARGET="$(pick_version)"
if [[ -n "$PIN" && "$PIN" == "$TARGET" ]]; then
  echo "ok: already on v${TARGET}"
  exit 0
fi

git -c advice.detachedHead=false clone --quiet --depth 1 --branch "v${TARGET}" "$CLONE_SRC" "${TMP}/src"
factory_guard_public_tree "${TMP}/src"
bash "${TMP}/src/tools/factory-rules-sync" --source "${TMP}/src" --pin "$TARGET" "$CONSUMER"
bash "${MIRROR_ROOT}/tools/factory-write-sha256" "$CONSUMER"
if [[ -f "${CONSUMER}/.rulejig/config.yml" ]] && grep -q '^private:' "${CONSUMER}/.rulejig/config.yml"; then
  PRIVATE_SYNC="${MIRROR_ROOT}/tools/factory-private-sync"
  if [[ ! -x "$PRIVATE_SYNC" && ! -f "$PRIVATE_SYNC" ]]; then
    echo "error: private org is listed but factory-private-sync is missing" >&2
    exit 1
  fi
  bash "$PRIVATE_SYNC" "$CONSUMER"
fi

# The sync tool saw a temp clone. Record where that clone came from.
factory_write_source "$CONSUMER" "$(factory_source_label "$CLONE_SRC")" "$CLONE_SRC" "v${TARGET}" \
  "$(git -C "${TMP}/src" rev-parse HEAD)"

if [[ "${RULEJIG_SYNC_APPLY_ONLY:-}" == "1" ]]; then
  echo "ok: applied v${TARGET} (no PR)"
  exit 0
fi

BRANCH="factory/rules-v${TARGET}"
git -C "$CONSUMER" config user.name "rulejig-sync"
git -C "$CONSUMER" config user.email "sync@rulejig.local"
git -C "$CONSUMER" checkout -B "$BRANCH"
# git add fails on a pathspec that matches nothing, so name only paths in use.
STAGE=(.cursor/rules .rulejig)
# .factory is staged only to record the removal of legacy metadata.
if [[ -n "$(git -C "$CONSUMER" ls-files -- .factory)" ]]; then
  STAGE+=(.factory)
fi
# Process packs such as issue_templates and license live outside .rulejig.
PROCESS_SHA="$(factory_process_sha_path "$CONSUMER")"
if [[ -f "$PROCESS_SHA" ]]; then
  while read -r _hash path; do
    [[ -n "${path:-}" ]] && STAGE+=("$path")
  done < "$PROCESS_SHA"
fi
git -C "$CONSUMER" add -A -- "${STAGE[@]}"
if git -C "$CONSUMER" diff --cached --quiet; then
  echo "ok: no file changes for v${TARGET}"
  exit 0
fi
git -C "$CONSUMER" commit -m "Sync RuleJig rules to v${TARGET}"

TOKEN="${SYNC_TOKEN:-${GITHUB_TOKEN:-}}"
if [[ -z "$TOKEN" ]]; then
  echo "error: GITHUB_TOKEN or sync-token is required to open the sync PR" >&2
  exit 1
fi

REMOTE_URL="$(git -C "$CONSUMER" remote get-url origin)"
case "$REMOTE_URL" in
  https://github.com/*)
    PUSH_URL="$REMOTE_URL"
    ;;
  *)
    PUSH_URL="$REMOTE_URL"
    ;;
esac

b64="$(printf 'x-access-token:%s' "$TOKEN" | base64 | tr -d '\n')"
GIT_TERMINAL_PROMPT=0 git -C "$CONSUMER" -c "http.extraHeader=AUTHORIZATION: basic ${b64}" \
  push --force origin "HEAD:refs/heads/${BRANCH}"

export GH_TOKEN="$TOKEN"
if gh pr view "$BRANCH" --json number >/dev/null 2>&1; then
  gh pr edit "$BRANCH" --title "Sync RuleJig rules to v${TARGET}" --body "Updates pinned RuleJig rules to v${TARGET}."
else
  gh pr create --base "$BASE" --head "$BRANCH" --title "Sync RuleJig rules to v${TARGET}" \
    --body "Updates pinned RuleJig rules to v${TARGET}." --label factory-sync || \
  gh pr create --base "$BASE" --head "$BRANCH" --title "Sync RuleJig rules to v${TARGET}" \
    --body "Updates pinned RuleJig rules to v${TARGET}."
fi

if [[ "$AUTO_MERGE" == "true" ]]; then
  gh pr merge "$BRANCH" --auto --squash
fi
echo "ok: sync PR for v${TARGET}"
