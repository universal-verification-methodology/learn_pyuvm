# Module 10 — Run a pyuvm example

**Module id:** module10-offline-pyuvm-example  
**Lab:** none (offline · course Makefile)  
**Tracks:** A only

## Slide 1 — Run a pyuvm example

Browser sketches taught async tests, triggers, DUT handles, and UVM roles. This module is Track A only: you open the legacy pyuvm course tree and run a real cocotb or pyuvm example with Verilator. You leave with a command line you can repeat—activate the environment, make, run, and read pass or fail. No browser lab required here—just the live toolchain.

## Slide 2 — Why leave the browser

Sketches are concept literacy—they do not compile a DUT or exercise cocotb Makefiles. Offline runs force you through Python packages, simulator flags, MODULE and TOPLEVEL wiring, and the glue you will keep at work. The monorepo links the legacy learn-uvm-pyuvm tree for that practice surface. One clean pass on a small and-gate cocotb test is enough for this module; you can deepen pyuvm tests later at your pace.

## Slide 3 — Offline workflow

Here is the rhythm. Open the legacy course next to this curriculum. Activate its virtual environment so cocotb and pyuvm are on your path. Change into the module-one cocotb tests folder. Run make with Verilator as the simulator and the and-gate test selected. Watch compile finish, then the cocotb runner start. Capture the command and the pass or fail line in your notes. Other simulators swap the SIM knob—same idea, different Make recipe.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb track, change into the legacy offline course tree so your shell sits where the examples live. Activate the virtual environment—or prepend its bin folder to your path—so cocotb and pyuvm resolve. List the cocotb tests directory; you should see the Makefile and the and-gate test file. Then change into that folder and run make. SIM selects the simulator—here Verilator—and TEST names which cocotb module to run—here the and-gate test. Say the working directory aloud before make so you know where the build runs from.

```bash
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

## Slide 5 — Pitfalls to watch

Without the virtual environment, system Python may lack cocotb—activate first, or fix PATH. Make must run from the test folder that owns the Makefile; the wrong directory fails quietly or builds nothing useful. A browser sketch pass is not a simulator pass—offline needs a real binary. The first Verilator plus cocotb compile can take a minute; later rebuilds are faster when objects exist. Pyuvm examples sit beside these cocotb tests when you are ready to climb the stack.

## Slide 6 — Your turn

Complete the offline checklist: locate a runnable example, build it, observe pass or fail, and note your simulator and package versions. Prefer module-one and-gate unless your site policy points elsewhere. When you are ready, take the short quiz, then continue to the wrap module that closes this pyuvm path.
