# Module 03 examples — cocotb DUT handle

Track A (real cocotb / pyuvm literacy). Pair with Track B `cocotb-dut-handle` when you want the browser sketch.

## Local sketch

```text
examples/dut_sketch/
└── dut_handle_demo.py   # path walk · peek/poke · AttributeError
```

```bash
cd examples/dut_sketch
pwd
ls -la
sed -n '1,18p' dut_handle_demo.py
python3 dut_handle_demo.py
```

## Prompts

1. Restate what **`dut`** is and how **`dut.uart.txd.value`** peeks/pokes in one sentence each.
2. Sketch a tiny hierarchy (top → uart → txd/rxd) and mark one missing path that would raise AttributeError.
3. Point to `dut.…` poke/peek usage in [`../../learn_cocotb/examples/cocotb-hello/module1/tests/cocotb_tests/`](../../learn_cocotb/examples/cocotb-hello/module1/tests/cocotb_tests/) if that tree is available.

## Stretch (optional)

Redo the same idea with the `cocotb-dut-handle` starter (resolve txd, Peek/Poke, then Demo miss).
