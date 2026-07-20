---
marp: true
title: Run a pyuvm example
paginate: true
---

# Run a pyuvm example

Browser sketches taught async tests, triggers, DUT handles, and UVM roles

---

## Why leave the browser
- Sketches are concept literacy, they do not compile a DUT or exercise cocotb Makefiles
- The glue you will keep at work
- The monorepo links the legacy learn-uvm-pyuvm tree for that practice surface
- One clean pass on a small and-gate cocotb test is enough for this module

---

## Offline workflow
- Here is the rhythm
- Open the legacy course next to this curriculum
- Activate its virtual environment so cocotb and pyuvm are on your path
- Change into the module-one cocotb tests folder
- Run make with Verilator as the simulator and the and-gate test selected
- Watch compile finish, then the cocotb runner start

---

## Real shell practice
![Real shell session](assets/real-shell.png)

---

## Real shell practice — try these

```
# cd learn_uvm_pyuvm — enter the legacy offline course
cd courses/learn_uvm_pyuvm

# source .venv/bin/activate — put cocotb and pyuvm on PATH
source .venv/bin/activate

# (or) export PATH="$PWD/.venv/bin:$PATH"

# ls module1/tests/cocotb_tests — find Makefile and test_and_gate.py
ls module1/tests/cocotb_tests

# make SIM=verilator TEST=test_and_gate — compile and run
cd module1/tests/cocotb_tests
make SIM=verilator TEST=test_and_gate

```

---

## Pitfalls to watch
- Without the virtual environment
- Make must run from the test folder that owns the Makefile
- A browser sketch pass is not a simulator pass, offline needs a real binary
- The first Verilator plus cocotb compile can take a minute
- Pyuvm examples sit beside these cocotb tests when you are ready to climb the stack

---

## Your turn
- Complete the offline checklist
- Prefer module-one and-gate unless your site policy points elsewhere
- When you are ready

