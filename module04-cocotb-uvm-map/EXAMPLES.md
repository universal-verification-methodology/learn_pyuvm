# Module 04 examples — cocotb ↔ UVM roles

Track A (cocotb / pyuvm literacy). Pair with Track B `cocotb-uvm-map` for the role bridge.

## Local sketch

```text
examples/role_map_sketch/
└── role_map.py   # six cocotb/pyuvm ↔ SV UVM pairs
```

```bash
cd examples/role_map_sketch
pwd
ls -la
sed -n '1,20p' role_map.py
python3 role_map.py
```

## Prompts

1. Restate how **cocotb**, **pyuvm**, and **SV UVM** relate in one sentence.
2. Pick three roles (e.g. DUT handle, await, agent) and name the SV UVM cousin for each.
3. Optional: peek at [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/) for a matching example.

## Stretch

Redo the same idea with the `cocotb-uvm-map` starter (Mark mapped across the six pairs).
