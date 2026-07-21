# Module 00: Welcome to pyuvm

**Kind:** `intro` · Dual-track course welcome

← Start · [Course README](../README.md) · [Python async TB →](../module01-python-async-tb/README.md)

## What this course is

**learn_pyuvm** is Python verification: **cocotb → pyuvm**, mapped against SV UVM ideas from **learn_uvm2017**.

| Track | Where you practice | Best for |
|-------|--------------------|----------|
| **A — Real cocotb/pyuvm** | Local Python + cocotb + pyuvm + Verilator (or other) | Fidelity, real DUT tests |
| **B — Browser lab** | Conceptual sketches on the platform | Async / trigger / UVM-role diagrams |

Offline example: [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/). Sibling SV path: **learn_uvm2017**.

> **Tooling note:** pyuvm-specific sketches (`python-async-tb`, `cocotb-triggers`, `cocotb-dut-handle`, `cocotb-uvm-map`) are **shipped**, plus shared UVM sketches. Optional literacy: [`tb-anatomy`](http://127.0.0.1:8080/tools/tb-anatomy/index.html), [`tb-vs-uvm-map`](http://127.0.0.1:8080/tools/tb-vs-uvm-map/index.html).

## Setup (Track A)

1. Python 3 + cocotb + pyuvm (+ Verilator recommended) — see install scripts under [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/).
2. Confirm you can run a tiny cocotb/pyuvm example from that repo.
3. Open this repo at `courses/learn_pyuvm`.

## Setup (Track B)

1. Serve the platform: `python -m http.server 8080 --directory platform` (from monorepo root).
2. Open http://127.0.0.1:8080/tools/index.html — Python / cocotb sketches plus shared UVM sketches.
3. Open one sketch once so you know challenge / workspace / Check.

## How to move through modules

1. Read the module **README** (outcomes).
2. Prefer browser first for the idea, then Track A for fidelity (or either alone).
3. Check off **CHECKLIST.md**.
4. Optional: watch the module clip (`video.mp4`) / skim slides.

## Media

| Artifact | Path |
|----------|------|
| Outline | [outline.yaml](outline.yaml) |
| Transcript | [transcript.md](transcript.md) |
| Quiz | [quiz.json](quiz.json) |
| Slides / video | `slides.pptx` · `slides.pdf` · `video.mp4` (module-slides) |

## Next

→ [Module 01: Python async TB](../module01-python-async-tb/README.md)
