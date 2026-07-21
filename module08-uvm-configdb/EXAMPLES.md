# Module 08 examples — ConfigDB & objections

Track A (cocotb / pyuvm literacy). Pair with Track B `uvm-configdb` (primary) and optional `uvm-objections`.

## Local sketch

```text
examples/config_sketch/
└── config_objections.py   # set/get vif HIT + objection reminder
```

```bash
cd examples/config_sketch
pwd
ls -la
sed -n '1,18p' config_objections.py
python3 config_objections.py
```

## Prompts

1. Restate **set / get / walk-up / specificity** in one sentence each.
2. Explain why an **objection** must be dropped for run to end.
3. Optional: peek at ConfigDB / objection usage in [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/) if available.

## Stretch

Redo with `uvm-configdb` starter (vif HIT), then open `uvm-objections` and raise/drop until total is zero.
