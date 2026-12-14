#!/usr/bin/env bash
# make build-locale for every touched (episode, locale); builds them in order and stops starting new ones after
# BUDGET_MIN minutes (default 50), because a localized booklet takes 2.5 to 4 minutes and the job has a 60 minute
# limit. Booklets not built are listed and the step fails: a maintainer builds them (docs/quality-gate.md).
# usage: .github/scripts/ci_localization.sh <pairs file>      lines: "<id> <locale>"
set -uo pipefail
PAIRS="${1:?pairs file}"
BUDGET=$(( ${BUDGET_MIN:-50} * 60 ))
START=$(date +%s)
fail=0; skipped=""
while read -r id loc; do
  [ -n "$id" ] || continue
  if [ $(( $(date +%s) - START )) -ge "$BUDGET" ]; then skipped="$skipped $id@$loc"; continue; fi
  echo "== make build-locale LOCALE=$loc EP=$id"
  make build-locale LOCALE="$loc" EP="$id" || { echo "FAILED: $id@$loc"; fail=1; }
done < "$PAIRS"
if [ -n "$skipped" ]; then
  echo "NOT BUILT (time budget of $((BUDGET/60)) minutes used up):$skipped"
  echo "Too many localized booklets for one run. A maintainer builds these with make build-locale."
  fail=1
fi
exit $fail
