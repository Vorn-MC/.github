#!/usr/bin/env bash
set -euo pipefail

errors=0
fail() { echo "::error::$*"; errors=$((errors + 1)); }

for file in README.md AGENTS.md LICENSE; do
  [ -f "$file" ] || fail "Missing $file"
done

if [ "${REQUIRE_CHANGELOG:-true}" = "true" ] && [ ! -f CHANGELOG.md ]; then
  fail "Missing CHANGELOG.md"
fi

if [ "${REQUIRE_CI:-true}" = "true" ]; then
  if ! grep -Rqs "Vorn-MC/.github/.github/workflows/reusable-" .github/workflows 2>/dev/null; then
    fail "No reusable workflow caller found in .github/workflows"
  fi
fi

if ! grep -qs "Vorn-MC/.github" AGENTS.md; then
  fail "AGENTS.md does not link to Vorn-MC/.github"
fi

mapfile -t metadata < <(find . -path ./.git -prune -o -name fabric.mod.json -print)
if [ "${#metadata[@]}" -eq 0 ]; then
  fail "No fabric.mod.json found"
else
  for file in "${metadata[@]}"; do
    python3 - "$file" "${MOD_ID:-}" <<'PY'
import json
import sys

path, expected = sys.argv[1], sys.argv[2]
try:
    data = json.load(open(path))
except Exception as exc:
    print(f"::error::{path}: invalid JSON: {exc}")
    sys.exit(1)

for key in ("id", "name", "version", "license"):
    if key not in data:
        print(f"::error::{path}: missing {key}")
        sys.exit(1)

if expected and data["id"] != expected:
    print(f"::error::{path}: id is {data['id']}, expected {expected}")
    sys.exit(1)

print(f"::notice::{path}: metadata OK")
PY
  done
fi

if [ -n "${PACKAGE_ROOT:-}" ] && [ ! -d "$PACKAGE_ROOT" ]; then
  fail "Package root not found: $PACKAGE_ROOT"
fi

if [ "$errors" -gt 0 ]; then
  echo "::error::$errors convention error(s)"
  exit 1
fi

echo "All convention checks passed."
