#!/usr/bin/env bash
#
# Delete generated files the generator no longer emits.
#
# openapi-generator only ever writes; when a schema is renamed or dropped from
# the spec, its model, doc, and test stub stay behind. Those orphans still ship
# in the wheel and rot as the generator and pydantic move on -- three of them
# (null_enum, stats_dict_field, team_game_list_results_field) stopped importing
# and broke CI for months before anyone traced it back here.
#
# .openapi-generator/FILES lists everything the last run emitted, so tracked
# models/apis/docs missing from it are orphans. Test stubs can't be judged that
# way: the generator skips tests that already exist and leaves them out of
# FILES, so a stub is an orphan when the module it imports is gone.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MANIFEST="$ROOT/.openapi-generator/FILES"

# An empty or truncated manifest would make every generated file look orphaned.
grep -qxF rscapi/__init__.py "$MANIFEST" 2>/dev/null \
  || { echo "ERROR: $MANIFEST missing or incomplete; refusing to prune" >&2; exit 1; }

cd "$ROOT"
STALE=()
# ls-files still lists files deleted but not yet staged, hence the -e checks.
while read -r f; do
  [[ -e $f ]] && STALE+=("$f")
done < <(git ls-files -- rscapi/models/ rscapi/api/ docs/ | grep -vxFf "$MANIFEST")
[[ ${#STALE[@]} -gt 0 ]] && rm -- "${STALE[@]}"

while read -r t; do
  m=$(basename "$t" .py); m=${m#test_}
  if [[ -e $t && ! -f rscapi/models/$m.py && ! -f rscapi/api/$m.py ]]; then
    rm -- "$t"
    STALE+=("$t")
  fi
done < <(git ls-files -- 'test/test_*.py')

if [[ ${#STALE[@]} -gt 0 ]]; then
  echo "Pruned ${#STALE[@]} stale generated files:"
  printf '  %s\n' "${STALE[@]}"
fi
