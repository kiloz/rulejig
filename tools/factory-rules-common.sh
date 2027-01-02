# Shared source resolution, portable SHA-256, and provenance for sync/check.
# Sourced by factory-rules-sync and factory-rules-check. Not executed alone.

FACTORY_CANONICAL_URL="https://github.com/kiloz/rulejig.git"
FACTORY_CANONICAL_SOURCE="kiloz/rulejig"

# Pin metadata lives in .rulejig/. Check still reads .factory/ during the migration window.
factory_pin_path() {
  local consumer="$1"
  if [[ -f "${consumer}/.rulejig/rules-VERSION" ]]; then
    printf '%s\n' "${consumer}/.rulejig/rules-VERSION"
  elif [[ -f "${consumer}/.factory/rules-VERSION" ]]; then
    printf '%s\n' "${consumer}/.factory/rules-VERSION"
  else
    printf '%s\n' "${consumer}/.rulejig/rules-VERSION"
  fi
}

factory_sha_path() {
  local consumer="$1"
  if [[ -f "${consumer}/.rulejig/rules-SHA256" ]]; then
    printf '%s\n' "${consumer}/.rulejig/rules-SHA256"
  elif [[ -f "${consumer}/.factory/rules-SHA256" ]]; then
    printf '%s\n' "${consumer}/.factory/rules-SHA256"
  else
    printf '%s\n' "${consumer}/.rulejig/rules-SHA256"
  fi
}

factory_private_sha_path() {
  local consumer="$1"
  printf '%s\n' "${consumer}/.rulejig/private-SHA256"
}

# Public copies live under rj/ or legacy factory-*.mdc. Other namespaces are private.
factory_is_private_rule_rel() {
  local rel="$1"
  [[ "$rel" == .cursor/rules/*/*.mdc && "$rel" != .cursor/rules/rj/* ]]
}

factory_remove_legacy_meta() {
  local consumer="$1"
  rm -f "${consumer}/.factory/rules-VERSION" "${consumer}/.factory/rules-SOURCE" "${consumer}/.factory/rules-SHA256"
  rmdir "${consumer}/.factory" 2>/dev/null || true
}

factory_is_git_url() {
  local src="$1"
  [[ "$src" == git@* || "$src" == http://* || "$src" == https://* || "$src" == ssh://* || "$src" == file://* ]]
}

factory_hash_file() {
  local path="$1"
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$path" | awk '{ print $1 }'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$path" | awk '{ print $1 }'
  else
    openssl dgst -sha256 -r "$path" | awk '{ print $1 }'
  fi
}

# Clone tag v<pin> into dest. Never falls back to the default branch.
factory_clone_tag() {
  local url="$1" pin="$2" dest="$3"
  GIT_TERMINAL_PROMPT=0 git -c advice.detachedHead=false clone --quiet --depth 1 --branch "v${pin}" "$url" "$dest"
}

factory_source_label() {
  local url="$1"
  case "$url" in
    "$FACTORY_CANONICAL_URL"|git@github.com:kiloz/rulejig.git|ssh://git@github.com/kiloz/rulejig.git)
      printf '%s\n' "$FACTORY_CANONICAL_SOURCE"
      ;;
    https://github.com/*|http://github.com/*)
      local rest="${url#*github.com/}"
      rest="${rest%.git}"
      printf '%s\n' "$rest"
      ;;
    *)
      printf '%s\n' "$url"
      ;;
  esac
}

factory_write_source() {
  local consumer="$1" source="$2" url="$3" tag="$4" commit="$5"
  mkdir -p "${consumer}/.rulejig"
  cat > "${consumer}/.rulejig/rules-SOURCE" <<EOF
source=${source}
url=${url}
tag=${tag}
commit=${commit}
EOF
}

factory_process_sha_path() {
  local consumer="$1"
  printf '%s\n' "${consumer}/.rulejig/process-SHA256"
}

factory_archive_pin() {
  local repo="$1" tag="$2" dest="$3"
  local paths=(rules VERSION)
  local extra
  for extra in templates agile process LICENSE .github/ISSUE_TEMPLATE; do
    if git -C "$repo" cat-file -e "${tag}:${extra}" >/dev/null 2>&1; then
      paths+=("$extra")
    fi
  done
  git -C "$repo" archive "$tag" "${paths[@]}" | tar -x -C "$dest"
}

factory_write_process_sha256() {
  local consumer="$1"
  shift
  local out
  out="$(factory_process_sha_path "$consumer")"
  mkdir -p "${consumer}/.rulejig"
  if [[ $# -eq 0 ]]; then
    rm -f "$out"
    return 0
  fi
  local tmp rel
  tmp="$(mktemp)"
  : > "$tmp"
  for rel in "$@"; do
    printf '%s  %s\n' "$(factory_hash_file "${consumer}/${rel}")" "$rel" >> "$tmp"
  done
  LC_ALL=C sort -k2 "$tmp" > "$out"
  rm -f "$tmp"
}

factory_verify_process_sha256() {
  local consumer="$1"
  local sha_file
  sha_file="$(factory_process_sha_path "$consumer")"
  if [[ ! -f "$sha_file" ]]; then
    return 0
  fi
  local fail=0 hash path target got
  while read -r hash path; do
    [[ -n "${path:-}" ]] || continue
    target="${consumer}/${path}"
    if [[ ! -f "$target" ]]; then
      echo "MISSING: ${path}" >&2
      fail=1
      continue
    fi
    got="$(factory_hash_file "$target")"
    if [[ "$got" != "$hash" ]]; then
      echo "DRIFT: ${path}" >&2
      fail=1
    fi
  done < "$sha_file"
  [[ "$fail" -eq 0 ]]
}

factory_write_named_sha256() {
  local consumer="$1" out="$2" kind="$3"
  mkdir -p "${consumer}/.rulejig"
  local tmp path rel
  tmp="$(mktemp)"
  : > "$tmp"
  shopt -s nullglob
  for path in "${consumer}/.cursor/rules"/*/*.mdc "${consumer}/.cursor/rules"/factory-*.mdc; do
    [[ -f "$path" ]] || continue
    rel="${path#"${consumer}/"}"
    if [[ "$kind" == "public" ]] && factory_is_private_rule_rel "$rel"; then
      continue
    fi
    if [[ "$kind" == "private" ]] && ! factory_is_private_rule_rel "$rel"; then
      continue
    fi
    printf '%s  %s\n' "$(factory_hash_file "$path")" "$rel" >> "$tmp"
  done
  LC_ALL=C sort -k2 "$tmp" > "$out"
  rm -f "$tmp"
}

factory_consumer_has_private_rules() {
  local consumer="$1" path rel
  shopt -s nullglob
  for path in "${consumer}/.cursor/rules"/*/*.mdc; do
    [[ -f "$path" ]] || continue
    rel="${path#"${consumer}/"}"
    if factory_is_private_rule_rel "$rel"; then
      return 0
    fi
  done
  return 1
}

factory_write_sha256() {
  local consumer="$1"
  local out="${consumer}/.rulejig/rules-SHA256"
  local private_out
  private_out="$(factory_private_sha_path "$consumer")"
  mkdir -p "${consumer}/.rulejig"
  # Split checksums once private rules exist. Combined 0.4.8 files stay valid
  # until that consumer re-syncs, because verify still reads a combined SHA
  # when private-SHA256 is absent.
  if factory_consumer_has_private_rules "$consumer"; then
    factory_write_named_sha256 "$consumer" "$out" public
    factory_write_named_sha256 "$consumer" "$private_out" private
  else
    factory_write_named_sha256 "$consumer" "$out" all
    rm -f "$private_out"
  fi
}

factory_verify_sha_file() {
  local consumer="$1" sha_file="$2"
  local fail=0 hash path target got
  while read -r hash path; do
    [[ -n "${path:-}" ]] || continue
    target="${consumer}/${path}"
    if [[ ! -f "$target" ]]; then
      echo "MISSING: ${path}" >&2
      fail=1
      continue
    fi
    got="$(factory_hash_file "$target")"
    if [[ "$got" != "$hash" ]]; then
      echo "DRIFT: ${path}" >&2
      fail=1
    fi
  done < "$sha_file"
  [[ "$fail" -eq 0 ]]
}

factory_verify_sha256() {
  local consumer="$1"
  local sha_file private_file
  sha_file="$(factory_sha_path "$consumer")"
  private_file="$(factory_private_sha_path "$consumer")"
  if [[ ! -f "$sha_file" ]]; then
    echo "MISSING: ${sha_file}" >&2
    return 1
  fi
  local fail=0 hash path
  declare -A expected=()
  if ! factory_verify_sha_file "$consumer" "$sha_file"; then
    fail=1
  fi
  while read -r hash path; do
    [[ -n "${path:-}" ]] || continue
    expected["$path"]=1
  done < "$sha_file"
  if [[ -f "$private_file" ]]; then
    if ! factory_verify_sha_file "$consumer" "$private_file"; then
      fail=1
    fi
    while read -r hash path; do
      [[ -n "${path:-}" ]] || continue
      expected["$path"]=1
    done < "$private_file"
  fi
  shopt -s nullglob
  for path in "${consumer}/.cursor/rules"/*/*.mdc "${consumer}/.cursor/rules"/factory-*.mdc; do
    [[ -f "$path" ]] || continue
    local rel="${path#"${consumer}/"}"
    if [[ -z "${expected[$rel]:-}" ]]; then
      echo "EXTRA: ${rel}" >&2
      fail=1
    fi
  done
  [[ "$fail" -eq 0 ]]
}

# Consumer actions read public sources only. The private authoring repo is never one.
factory_guard_source() {
  local src="$1" lower
  if [[ "$src" =~ ^https?://[^/]*@ ]]; then
    echo "error: source URL must not contain credentials. Use ${FACTORY_CANONICAL_URL}." >&2
    return 1
  fi
  lower="$(printf '%s' "$src" | tr '[:upper:]' '[:lower:]')"
  if [[ "$lower" =~ github\.com[/:]kiloz/(rulejig-private|www-softwarefactory)(\.git)?/?$ ]]; then
    echo "error: the private authoring repo is not a consumer source. Use ${FACTORY_CANONICAL_URL}." >&2
    return 1
  fi
}

# A cloned consumer source may hold public rj/ rules only.
factory_guard_public_tree() {
  local tree="$1" dir
  for dir in "${tree}"/rules/*/; do
    [[ -d "$dir" ]] || continue
    if [[ "$(basename "$dir")" != "rj" ]]; then
      echo "error: source carries private rules. Consumer actions read public sources only. Use ${FACTORY_CANONICAL_URL}." >&2
      return 1
    fi
  done
}
