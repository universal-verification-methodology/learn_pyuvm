# Two learning tracks

## Track A — Real cocotb / pyuvm

Practice with local Python + cocotb + pyuvm (+ Verilator or other).

- Prompts under each `moduleNN-*/EXAMPLES.md`
- Full examples in [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/)
- Self-check: `./scripts/module.sh NN --check`
- Module 10 is **offline-only**

## Track B — Browser lab

- Local tools: http://127.0.0.1:8080/tools/
- Live: https://universal-verification-methodology.github.io/learning/tools/
- **pyuvm-specific (shipped):** `python-async-tb` / `cocotb-triggers` / `cocotb-dut-handle` / `cocotb-uvm-map`
- **Shared UVM sketches (shipped):** `uvm-phases` / `uvm-factory` / `uvm-agent` / `uvm-seq-flow` / `uvm-configdb` / `uvm-objections` / `uvm-scoreboard` / `uvm-multi-agent` (and related)
- **Optional literacy:** `tb-anatomy`, `tb-vs-uvm-map`

## Recommended path

1. Intro + install cocotb/pyuvm
2. Browser sketch for the idea, then Track A for fidelity (or either alone)
3. Shared UVM-role modules via sketches + course examples
4. Module 10 offline Makefile run
5. Wrap, then continue on the syllabus ladder (or revisit weak labs)
