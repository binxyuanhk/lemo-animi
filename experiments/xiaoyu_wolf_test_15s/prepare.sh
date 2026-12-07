#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
echo "== Sync approved 15-second test files =="
git pull --ff-only myfork codex/xiaoyu-wolf-test
S="$PWD/plugin/skills/lemo-animi/scripts"
PY="$(sh "$S/setup.sh" python)"
"$PY" experiments/xiaoyu_wolf_test_15s/configure.py --film-dir xiaoyu_wolf_test_15s
echo
echo "Prepared. Image assets are still required in xiaoyu_wolf_test_15s/src/ before a real render."
