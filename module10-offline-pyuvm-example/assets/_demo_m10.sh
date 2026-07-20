#!/usr/bin/env bash
# Track A demo for module10-offline-pyuvm-example (session frame for slides).
# Uses learn_uvm_pyuvm .venv + module1 cocotb and_gate.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo '# real shell session (Track A — offline cocotb/pyuvm run)'
echo

printf '%s\n' '$ pwd'
pwd
echo

printf '%s\n' '$ ls examples/offline_sketch/'
ls examples/offline_sketch/
echo

printf '%s\n' '$ cat examples/offline_sketch/offline.txt'
cat examples/offline_sketch/offline.txt
echo

LEGACY="$(cd "$ROOT/../../learn_uvm_pyuvm" && pwd)"
TEST_DIR="$LEGACY/module1/tests/cocotb_tests"
VENV="$LEGACY/.venv"

if [ ! -d "$LEGACY" ]; then
  echo '# legacy learn_uvm_pyuvm not present — offline.txt is enough for this module'
  exit 0
fi

printf '%s\n' '$ cd ../../learn_uvm_pyuvm && pwd'
cd "$LEGACY"
pwd
echo

if [ -d "$VENV/bin" ]; then
  printf '%s\n' '$ export PATH="$PWD/.venv/bin:$PATH"'
  export PATH="$VENV/bin:$PATH"
  # Stale shebangs (venv moved) look like "found" but fail at exec — rewrite to this tree
  if ! cocotb-config --makefiles >/dev/null 2>&1; then
    printf '%s\n' '# rewrite .venv/bin shebangs to current path (moved tree)'
    for f in "$VENV/bin"/*; do
      [ -f "$f" ] || continue
      if head -1 "$f" 2>/dev/null | grep -qE '^#!/.*/\.venv/bin/python'; then
        sed -i "1s|^#!.*python3|#!$VENV/bin/python3|" "$f"
      fi
    done
  fi
  echo "cocotb-config=$(command -v cocotb-config)"
  echo "makefiles=$(cocotb-config --makefiles)"
  echo
fi

printf '%s\n' '$ ls module1/tests/cocotb_tests/'
ls module1/tests/cocotb_tests/
echo

printf '%s\n' '$ head -22 module1/tests/cocotb_tests/Makefile'
head -22 module1/tests/cocotb_tests/Makefile
echo

cd "$TEST_DIR"
printf '%s\n' '$ make SIM=verilator TEST=test_and_gate'
# Keep capture readable: show last lines of a real run
if make SIM=verilator TEST=test_and_gate 2>&1 | tee /tmp/m10_cocotb_run.log | tail -40; then
  echo
  echo '# tip: cold Verilator+cocotb build may take a minute; later rebuilds are faster'
else
  echo
  echo '# make failed — see /tmp/m10_cocotb_run.log; offline.txt still documents the intended flow'
  tail -20 /tmp/m10_cocotb_run.log || true
fi
echo
