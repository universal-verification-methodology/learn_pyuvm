#!/usr/bin/env bash
# Track A demo for module09-uvm-scoreboard (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/scoreboard_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,18p" scoreboard_compare.py'
sed -n '1,18p' scoreboard_compare.py
echo
printf '%s\n' '$ python3 scoreboard_compare.py'
python3 scoreboard_compare.py
echo
