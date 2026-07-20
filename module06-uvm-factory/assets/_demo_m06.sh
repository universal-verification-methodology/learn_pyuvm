#!/usr/bin/env bash
# Track A demo for module06-uvm-factory (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/factory_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,18p" factory_override.py'
sed -n '1,18p' factory_override.py
echo
printf '%s\n' '$ python3 factory_override.py'
python3 factory_override.py
echo
