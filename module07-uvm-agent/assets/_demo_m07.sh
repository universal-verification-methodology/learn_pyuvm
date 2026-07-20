#!/usr/bin/env bash
# Track A demo for module07-uvm-agent (session frame for slides).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EX="$ROOT/examples/agent_sketch"
cd "$EX"

echo '# real shell session (Track A)'
echo
printf '%s\n' '$ pwd'
pwd
echo
printf '%s\n' '$ ls -la'
ls -la
echo
printf '%s\n' '$ sed -n "1,18p" agent_anatomy.py'
sed -n '1,18p' agent_anatomy.py
echo
printf '%s\n' '$ python3 agent_anatomy.py'
python3 agent_anatomy.py
echo
