#!/usr/bin/env bash
# Track A demo for module02-cocotb-triggers (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/triggers_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,22p" trigger_timeline.py'
sed -n '1,22p' trigger_timeline.py
echo
printf '%s\n' '$ python3 trigger_timeline.py'
python3 trigger_timeline.py
echo
