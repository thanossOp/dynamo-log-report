#!/bin/bash
set -euo pipefail

LOG_DIR=/logs/verifier
mkdir -p "$LOG_DIR"

# pytest and pytest-json-ctrf are baked into the environment image.
if pytest /tests/test_outputs.py -rA --json-ctrf="$LOG_DIR/ctrf.json"; then
  echo 1 > "$LOG_DIR/reward.txt"
else
  echo 0 > "$LOG_DIR/reward.txt"
fi

# Always exit 0; pass/fail lives in reward.txt
exit 0