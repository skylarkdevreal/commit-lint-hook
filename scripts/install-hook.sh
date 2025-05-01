#!/usr/bin/env bash
# install hook into .git/hooks/commit-msg
set -euo pipefail
HOOK_DIR=".git/hooks"
mkdir -p ""
cp hooks/commit-msg "/commit-msg"
chmod +x "/commit-msg"
echo 'commit-msg hook installed.'
