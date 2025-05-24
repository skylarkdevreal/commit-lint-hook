#!/usr/bin/env bash
set -euo pipefail
f=${1:-.git/COMMIT_EDITMSG}
python3 src/check_commit.py "$f"
