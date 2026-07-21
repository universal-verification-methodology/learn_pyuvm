# Module 01 examples — Python async TB

Track A (real cocotb / pyuvm literacy). Pair with Track B `python-async-tb` when you want the browser sketch.

## Local sketch

```text
examples/async_sketch/
└── sketch_timeline.py   # decorator / async / await shape + enter→DONE demo
```

```bash
cd examples/async_sketch
pwd
ls -la
sed -n '1,20p' sketch_timeline.py
python3 sketch_timeline.py
```

## Prompts

1. Restate why a cocotb test is **`async def`** and what **`await`** does in one sentence each.
2. Sketch `@cocotb.test()` + one `await Timer(...)` on paper, then mark enter → suspend → resume → DONE.
3. Point to a real `@cocotb.test` in [`../../learn_cocotb/examples/cocotb-hello/module1/tests/cocotb_tests/`](../../learn_cocotb/examples/cocotb-hello/module1/tests/cocotb_tests/) if that tree is available.

## Stretch (optional)

Redo the same idea with the `python-async-tb` starter (Run DONE, then Demo plain def / Step the timeline).
