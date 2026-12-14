#!/usr/bin/env bash
# Which booklets does this pull request touch? Writes four files into $1 (default $RUNNER_TEMP):
#   touched.txt       tools/gate.py touched: one key per line, "<id>" (English) or "<id>@<locale>"
#   ids.txt           the distinct episode ids; MS-1 (a smoke test) when nothing is touched
#   pairs.txt         "<id> <locale>" for every touched edition; "MS-1 it-IT" (a smoke test) when none
#   smoke.txt         the word "smoke" when nothing was touched, else empty
# Needs: GITHUB_BASE_REF (set by GitHub on pull_request events), a full-depth checkout, python with PyYAML.
# usage: .github/scripts/ci_touched.sh [outdir] [python]
set -euo pipefail
OUT="${1:-${RUNNER_TEMP:-/tmp}}"
PY="${2:-python}"
BASE="origin/${GITHUB_BASE_REF:?GITHUB_BASE_REF is not set}"
mkdir -p "$OUT"
"$PY" -I tools/gate.py touched --base "$BASE" | sed '/^$/d' > "$OUT/touched.txt"
sed 's/@.*//' "$OUT/touched.txt" | sort -u > "$OUT/ids.txt"
{ grep '@' "$OUT/touched.txt" || true; } | sed 's/@/ /' | sort -u > "$OUT/pairs.txt"
: > "$OUT/smoke.txt"
if [ ! -s "$OUT/ids.txt" ]; then echo "MS-1" > "$OUT/ids.txt"; echo smoke > "$OUT/smoke.txt"; fi
if [ ! -s "$OUT/pairs.txt" ]; then echo "MS-1 it-IT" > "$OUT/pairs.txt"; fi
echo "touched booklets: $(wc -l < "$OUT/touched.txt" | tr -d ' ')   (ids: $(tr '\n' ' ' < "$OUT/ids.txt"))"
