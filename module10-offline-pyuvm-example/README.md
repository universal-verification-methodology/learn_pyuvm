# Module 10: Run a pyuvm example

**Kind:** `offline` · Activity: course repo / Makefile

[← Scoreboard & multi-agent](../module09-uvm-scoreboard/README.md) · [Course README](../README.md) · [pyuvm complete →](../module11-wrap/README.md)

## Outcomes

After this module you can **build and run** a cocotb (and later pyuvm) example offline (not in the browser).

## Practice surface (Track A only)

1. Open the sibling cocotb hello: [`../../learn_cocotb/examples/cocotb-hello/`](../../learn_cocotb/examples/cocotb-hello/).
2. From `tests/`, run `make SIM=verilator TEST=test_and_gate`.
3. Capture the command line and pass/fail; check off [CHECKLIST.md](CHECKLIST.md).

```bash
cd courses/learn_cocotb/examples/cocotb-hello/tests
make SIM=verilator TEST=test_and_gate
```

## Track B

Optional: [`tb-vs-uvm-map`](https://universal-verification-methodology.github.io/learning/tools/tb-vs-uvm-map/) · [`tb-anatomy`](https://universal-verification-methodology.github.io/learning/tools/tb-anatomy/).

## Media

| Artifact | Path |
|----------|------|
| Outline | [outline.yaml](outline.yaml) |
| Transcript | [transcript.md](transcript.md) |
| Quiz | [quiz.json](quiz.json) |
| Slides / video | `slides.pptx` · `slides.pdf` · `video.mp4` (module-slides) |
