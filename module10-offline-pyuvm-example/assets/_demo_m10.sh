#!/usr/bin/env bash
# Demo for learn_pyuvm module10 — in-course cocotb-hello (dry layout)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
HELLO="$(cd "$ROOT/../learn_cocotb/examples/cocotb-hello" && pwd)"
echo "== cocotb-hello =="
echo "$HELLO"
ls -la "$HELLO" "$HELLO/dut" "$HELLO/tests"
echo "== Makefile head =="
head -20 "$HELLO/tests/Makefile"
echo "(Full make run omitted in demo capture — learners run from tests/: make SIM=verilator TEST=test_and_gate)"
