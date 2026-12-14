#!/usr/bin/env bash
# The proof that booklets a pull request did not touch are unchanged (docs/quality-gate.md, "The unchanged-proof").
# It calls the same make target a contributor runs: fast mode when no shared build input changed (nothing is built),
# FULL=1 (every English booklet built in both trees) when one did. The localized editions of a shared change are the
# maintainer's to prove (docs/quality-gate.md).
# Needs: GITHUB_BASE_REF, a full-depth checkout, .venv (make setup), macOS (the PDFs embed macOS fonts).
set -euo pipefail
BASE="origin/${GITHUB_BASE_REF:?GITHUB_BASE_REF is not set}"
MODE="$(.venv/bin/python -I tools/unchanged.py mode --base "$BASE")"
echo "unchanged-proof mode: $MODE"
if [ "$MODE" = full ]; then
  make unchanged BASE="$BASE" FULL=1
else
  make unchanged BASE="$BASE"
fi
