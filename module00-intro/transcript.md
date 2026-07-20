# Module 00 — Welcome to pyuvm

**Module id:** module00-intro  
**Lab:** none (intro)  
**Tracks:** A · B (course setup)

## Slide 1 — Welcome to pyuvm

Python can drive chips too. This short clip welcomes you to learn pyuvm—Python verification that starts with cocotb and grows into pyuvm ideas mapped against SystemVerilog UVM. You will see how the course is meant to be used, not every API on day one. Two practice tracks share the same ideas: a real cocotb shell and browser sketches.

## Slide 2 — Why Python verification

Simulators still own time and the DUT. What changes is the testbench language: async Python coroutines, triggers, and a DUT handle instead of a pure SystemVerilog class hierarchy. That path is practical when your team already lives in Python, or when you want a lighter on-ramp before—or beside—a full Accellera UVM farm. This course is cocotb into pyuvm, not a replacement for the SystemVerilog UVM twenty seventeen path.

## Slide 3 — Two tracks, one idea

Every lab module offers two ways to practice. The real cocotb track uses local Python with cocotb, pyuvm, and a simulator such as Verilator, so installs, awaits, and Makefile runs feel like work you will keep. The browser lab track uses interactive sketches on the learning platform—async test shape, triggers, DUT handle, and shared UVM role diagrams—so you can build intuition without finishing every install first. You may do either track, or both. The usual rhythm is browser first for the idea, then a real Python run for fidelity.

## Slide 4 — Set up the real cocotb track

Install Python three, cocotb, and pyuvm. Verilator is a common free simulator choice; other tools work if your flow already has them. Open the legacy offline course tree linked from this repo—it holds runnable examples. Confirm you can run one tiny cocotb or pyuvm test once. Module ten in this course is the dedicated offline run; you do not need a perfect farm on day one, only a path that works on your machine.

## Slide 5 — Set up the browser lab track

![Tools index on the platform](assets/lab-tools-index.png)

From the monorepo, serve the platform folder with a simple local web server, then open the tools index in your browser. Look for the Python and cocotb sketches—async testbench, triggers, DUT handle, and the cocotb to UVM map—plus the shared UVM sketches you will reuse later. If you prefer, use the published tools site instead. Either way, open one sketch once so you know the layout: challenge panel, workspace, and Check.

## Slide 6 — How to move through modules

For each module, read the README for the outcome, pick a track—or both—then work the checklist and the short quiz when you are ready. SystemVerilog UVM twenty seventeen—the sibling Accellera course—covers the same methodology in SystemVerilog; this path stays with Python. When you finish this intro checklist, continue to the first lab: Python async testbench.
