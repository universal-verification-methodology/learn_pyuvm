# Module 07 examples — Agent / seq flow

Track A (cocotb / pyuvm literacy). Pair with Track B `uvm-agent` (primary) and optional `uvm-seq-flow`.

## Local sketch

```text
examples/agent_sketch/
└── agent_anatomy.py   # active agent + seq flow line
```

```bash
cd examples/agent_sketch
pwd
ls -la
sed -n '1,18p' agent_anatomy.py
python3 agent_anatomy.py
```

## Prompts

1. Restate **sequencer / driver / monitor** in one sentence each.
2. Contrast **active** vs **passive** agent in one sentence.
3. Optional: peek at an agent in [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/) if available.

## Stretch

Redo with `uvm-agent` starter (active + driver), then step `uvm-seq-flow` once from sequencer toward the DUT.
