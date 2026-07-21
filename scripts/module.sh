#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
NN="${1:-}"
shift || true
if [[ -z "$NN" || "$NN" == "--help" ]]; then
  echo "Usage: $0 NN [--check|--demo|--help]"
  exit 0
fi
NN="$(printf '%02d' "$((10#$NN))")"
MOD_DIR="$(find "$ROOT" -maxdepth 1 -type d -name "module${NN}-*" | head -1)"
if [[ -z "$MOD_DIR" ]]; then
  echo "No module directory for $NN"
  exit 1
fi
ACTION="${1:---check}"
case "$ACTION" in
  --check)
    echo "Module $NN self-check (Track A environment)"
    echo "Module dir: $MOD_DIR"
    command -v bash >/dev/null && echo "[OK] bash"
    if command -v python3 >/dev/null 2>&1; then
      echo "[OK] python3: $(python3 --version 2>&1)"
    elif command -v python >/dev/null 2>&1; then
      echo "[OK] python: $(python --version 2>&1)"
    else
      echo "[INFO] python not on PATH"
    fi
    python_bin="$(command -v python3 || command -v python || true)"
    if [[ -n "$python_bin" ]]; then
      "$python_bin" -c "import cocotb" 2>/dev/null && echo "[OK] cocotb import" || echo "[INFO] cocotb not importable"
      "$python_bin" -c "import pyuvm" 2>/dev/null && echo "[OK] pyuvm import" || echo "[INFO] pyuvm not importable"
    fi
    HELLO="$(cd "$ROOT/.." && pwd)/learn_cocotb/examples/cocotb-hello"
    if [[ -d "$HELLO" ]]; then
      echo "[OK] cocotb-hello: $HELLO"
    else
      echo "[INFO] learn_cocotb/examples/cocotb-hello missing"
    fi
    [[ -f "$MOD_DIR/EXAMPLES.md" ]] && echo "[OK] EXAMPLES.md"
    [[ -f "$MOD_DIR/CHECKLIST.md" ]] && echo "[OK] CHECKLIST.md"
    ;;
  --demo)
    echo "Demo: open $MOD_DIR/EXAMPLES.md and README.md"
    ;;
  *)
    echo "Unknown option: $ACTION"
    exit 1
    ;;
esac
