#!/usr/bin/env bash
# Track A demo for module05-uvm-phases (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/phases_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,20p" phase_timeline.py'
sed -n '1,20p' phase_timeline.py
echo
printf '%s\n' '$ python3 phase_timeline.py'
python3 phase_timeline.py
echo
