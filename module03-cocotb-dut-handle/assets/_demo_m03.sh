#!/usr/bin/env bash
# Track A demo for module03-cocotb-dut-handle (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/dut_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,18p" dut_handle_demo.py'
sed -n '1,18p' dut_handle_demo.py
echo
printf '%s\n' '$ python3 dut_handle_demo.py'
python3 dut_handle_demo.py
echo
