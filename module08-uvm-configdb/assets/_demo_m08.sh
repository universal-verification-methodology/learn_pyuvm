#!/usr/bin/env bash
# Track A demo for module08-uvm-configdb (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/config_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,18p" config_objections.py'
sed -n '1,18p' config_objections.py
echo
printf '%s\n' '$ python3 config_objections.py'
python3 config_objections.py
echo
