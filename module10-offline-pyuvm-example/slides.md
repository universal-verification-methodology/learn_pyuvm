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
- The monorepo ships an and-gate hello under learn_cocotb/examples/cocotb-hello for that
- One clean pass is enough for this module; you can deepen pyuvm tests later at your pace

---

## Offline workflow
- Here is the rhythm
- Open examples/cocotb-hello next to this curriculum
- Activate a virtual environment, or install cocotb with pip, so the Python package resolves
- Change into the tests folder that owns the Makefile
- Run make with Verilator as the simulator and the and-gate test selected
- Watch compile finish, then the cocotb runner start

---

## Real shell practice
- In the real track
- Activate a virtual environment, or install cocotb, so the package resolves
- List the folder; you should see the Makefile and the and-gate test file
- Then run make
- SIM selects the simulator, here Verilator
- Say the working directory aloud before make so you know where the build runs from

---

## Real shell practice — try these

```
# enter the in-course cocotb hello tests folder
cd courses/learn_cocotb/examples/cocotb-hello/tests

# optional: source a venv with cocotb installed
# source ../../../../.venv/bin/activate

# make SIM=verilator TEST=test_and_gate — compile and run
make SIM=verilator TEST=test_and_gate

```

---

## Pitfalls to watch
- Without cocotb on PATH
- Make must run from the tests folder that owns the Makefile
- A browser sketch pass is not a simulator pass, offline needs a real binary
- The first Verilator plus cocotb compile can take a minute
- Pyuvm examples climb the stack after this cocotb smoke works

---

## Your turn
- Complete the offline checklist
- Prefer the in-course cocotb-hello unless your site policy points elsewhere
- When you are ready

