#!/usr/bin/env bash
# Check action entry. Does not read rule text from the action checkout.
set -euo pipefail

CONSUMER="${GITHUB_WORKSPACE:-.}"
MODE="${RULEJIG_CHECK_MODE:-offline}"
SOURCE="${RULEJIG_SOURCE:-https://github.com/kiloz/rulejig.git}"
ACTION_PATH="${RULEJIG_ACTION_PATH:?}"
MIRROR_ROOT="$(cd "${ACTION_PATH}/../../.." && pwd)"

if [[ "$MODE" == "offline" ]]; then
  bash "${MIRROR_ROOT}/tools/factory-offline-check" "$CONSUMER"
  exit 0
fi

if [[ "$MODE" != "full" ]]; then
  echo "error: mode must be offline or full" >&2
  exit 1
fi

PIN_FILE="${CONSUMER}/.rulejig/rules-VERSION"
if [[ ! -f "$PIN_FILE" ]]; then
  PIN_FILE="${CONSUMER}/.factory/rules-VERSION"
fi
if [[ ! -f "$PIN_FILE" ]]; then
  echo "MISSING: ${PIN_FILE}" >&2
  exit 1
fi
PIN="$(tr -d '[:space:]' < "$PIN_FILE")"
# shellcheck source=../../../tools/factory-rules-common.sh
source "${MIRROR_ROOT}/tools/factory-rules-common.sh"
factory_guard_source "$SOURCE"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/rulejig-check.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
CLONE_SRC="$SOURCE"
if [[ -d "$SOURCE" ]]; then
  CLONE_SRC="file://$(cd "$SOURCE" && pwd)"
fi
git clone --quiet --depth 1 --branch "v${PIN}" "$CLONE_SRC" "$TMP"
factory_guard_public_tree "$TMP"
bash "${MIRROR_ROOT}/tools/factory-offline-check" "$CONSUMER"
bash "${TMP}/tools/factory-rules-check" --source "$TMP" "$CONSUMER"
