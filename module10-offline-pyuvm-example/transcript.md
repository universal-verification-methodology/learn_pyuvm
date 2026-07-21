# Module 10 — Run a pyuvm example

**Module id:** module10-offline-pyuvm-example
**Lab:** none (offline · course Makefile)
**Tracks:** A only

## Slide 1 — Run a pyuvm example

Browser sketches taught async tests, triggers, DUT handles, and UVM roles. This module is Track A only: you open the sibling cocotb hello and run a real cocotb example with Verilator. You leave with a command line you can repeat—activate the environment, make, run, and read pass or fail. No browser lab required here—just the live toolchain.

## Slide 2 — Why leave the browser

Sketches are concept literacy—they do not compile a DUT or exercise cocotb Makefiles. Offline runs force you through Python packages, simulator flags, MODULE and TOPLEVEL wiring, and the glue you will keep at work. The monorepo ships an and-gate hello under learn_cocotb/examples/cocotb-hello for that practice surface. One clean pass is enough for this module; you can deepen pyuvm tests later at your pace.

## Slide 3 — Offline workflow

Here is the rhythm. Open examples/cocotb-hello next to this curriculum. Activate a virtual environment—or install cocotb with pip—so the Python package resolves. Change into the tests folder that owns the Makefile. Run make with Verilator as the simulator and the and-gate test selected. Watch compile finish, then the cocotb runner start. Capture the command and the pass or fail line in your notes. Other simulators swap the SIM knob—same idea, different Make recipe.

## Slide 4 — Real shell practice

In the real track, change into the cocotb-hello tests folder so your shell sits where the Makefile lives. Activate a virtual environment—or install cocotb—so the package resolves. List the folder; you should see the Makefile and the and-gate test file. Then run make. SIM selects the simulator—here Verilator—and TEST names which cocotb module to run—here the and-gate test. Say the working directory aloud before make so you know where the build runs from.

```bash
# enter the in-course cocotb hello tests folder
cd courses/learn_cocotb/examples/cocotb-hello/tests

# optional: source a venv with cocotb installed
# source ../../../../.venv/bin/activate

# make SIM=verilator TEST=test_and_gate — compile and run
make SIM=verilator TEST=test_and_gate
```

## Slide 5 — Pitfalls to watch

Without cocotb on PATH, system Python may fail the import—activate a venv first, or pip install. Make must run from the tests folder that owns the Makefile; the wrong directory fails quietly or builds nothing useful. A browser sketch pass is not a simulator pass—offline needs a real binary. The first Verilator plus cocotb compile can take a minute; later rebuilds are faster when objects exist. Pyuvm examples climb the stack after this cocotb smoke works.

## Slide 6 — Your turn

Complete the offline checklist: locate a runnable example, build it, observe pass or fail, and note your simulator and package versions. Prefer the in-course cocotb-hello unless your site policy points elsewhere. When you are ready, take the short quiz, then continue to the wrap module that closes this pyuvm path.
