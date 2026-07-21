# Module 09 examples — Scoreboard & multi-agent

Track A (cocotb / pyuvm literacy). Pair with Track B `uvm-scoreboard` and `uvm-multi-agent`.

## Local sketch

```text
examples/scoreboard_sketch/
└── scoreboard_compare.py   # expect/actual 0xA5 → PASS + multi-agent note
```

```bash
cd examples/scoreboard_sketch
pwd
ls -la
sed -n '1,18p' scoreboard_compare.py
python3 scoreboard_compare.py
```

## Prompts

1. Restate **expect vs actual** and what an **orphan** means in one sentence each.
2. Sketch predict → expect and observe → actual into one compare.
3. Optional: peek at a scoreboard in [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/) if available.

## Stretch

Redo with `uvm-scoreboard` starter (Compare PASS), then open `uvm-multi-agent` (UART+SPI → shared sb).
