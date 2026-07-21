# Module 02 examples — cocotb triggers

Track A (real cocotb / pyuvm literacy). Pair with Track B `cocotb-triggers` when you want the browser sketch.

## Local sketch

```text
examples/triggers_sketch/
└── trigger_timeline.py   # RisingEdge / Timer / First stand-ins
```

```bash
cd examples/triggers_sketch
pwd
ls -la
sed -n '1,22p' trigger_timeline.py
python3 trigger_timeline.py
```

## Prompts

1. Restate **RisingEdge**, **Timer**, **First**, and **Combine** in one sentence each.
2. Sketch a tiny async test that waits one rising edge, then a 25 ns timer.
3. Point to `await RisingEdge` / `Timer` usage in [`../../learn_cocotb/examples/cocotb-hello/module1/tests/cocotb_tests/`](../../learn_cocotb/examples/cocotb-hello/module1/tests/cocotb_tests/) if that tree is available.

## Stretch (optional)

Redo the same idea with the `cocotb-triggers` starter (RisingEdge @10, then First edge-vs-timer / Combine).
