# Module 06 examples — Factory (shared sketch)

Track A (cocotb / pyuvm literacy). Pair with Track B `uvm-factory` (shipped shared sketch).

## Local sketch

```text
examples/factory_sketch/
└── factory_override.py   # create + type override → error_driver
```

```bash
cd examples/factory_sketch
pwd
ls -la
sed -n '1,18p' factory_override.py
python3 factory_override.py
```

## Prompts

1. Restate **requested vs constructed** type in one sentence.
2. Contrast **type override** vs **instance override** in one sentence each.
3. Optional: peek at factory / override usage in [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/) if available.

## Stretch

Redo the same idea with the `uvm-factory` starter (create base_driver → error_driver, then try instance override).
