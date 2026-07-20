#!/usr/bin/env bash
# Track A demo for module04-cocotb-uvm-map (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/role_map_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,20p" role_map.py'
sed -n '1,20p' role_map.py
echo
printf '%s\n' '$ python3 role_map.py'
python3 role_map.py
echo
