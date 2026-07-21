# Module 05 examples — UVM phases (shared sketch)

Track A (cocotb / pyuvm literacy). Pair with Track B `uvm-phases` (shipped shared sketch).

## Local sketch

```text
examples/phases_sketch/
└── phase_timeline.py   # build→report spine + run/objection marker
```

```bash
cd examples/phases_sketch
pwd
ls -la
sed -n '1,20p' phase_timeline.py
python3 phase_timeline.py
```

## Prompts

1. Restate **build / connect / run / check / report** in one sentence each.
2. Explain why an **objection** in `run_phase` keeps the test alive.
3. Optional: peek at a `run_phase` in [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/) if available.

## Stretch

Redo the same idea with the `uvm-phases` starter (run + objection, then Drop / Step).
