# Module 10 examples — Run a pyuvm example

Offline only (Track A). Follow [`../learn_uvm_pyuvm/`](../learn_uvm_pyuvm/).

## Local sketch

```text
examples/offline_sketch/
└── offline.txt   # intended flow reminder
```

## Prompt

```bash
cd courses/learn_uvm_pyuvm
export PATH="$PWD/.venv/bin:$PATH"   # or: source .venv/bin/activate
cd module1/tests/cocotb_tests
make SIM=verilator TEST=test_and_gate
```

1. Record working directory, command line, and pass/fail.
2. Note one thing you would change next time (pyuvm test, different SIM, …).
