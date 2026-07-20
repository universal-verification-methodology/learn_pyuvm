# Module 03 — cocotb DUT handle

**Module id:** module03-cocotb-dut-handle  
**Lab:** cocotb-dut-handle  
**Tracks:** A · B

## Slide 1 — cocotb DUT handle

Triggers tell you when to act. The DUT handle tells you what to poke and peek. This module is that handle: how dotted paths walk the design hierarchy from Python, and how `.value` reads or writes a signal. Get this right and every later driver or monitor is just choosing the right leaf.

## Slide 2 — Path walk and .value

`dut` is the hierarchy root the simulator hands your test. Attribute dots walk instances—`dut.uart.txd` means the txd signal under uart under the top. Reading `.value` peeks; assigning `.value` pokes. A missing name raises AttributeError—there is no silent None for a bad path. Deeper nests like `dut.core.regs.r0` are the same idea: keep walking attributes until you reach the leaf.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the cocotb DUT handle sketch. You will see a challenge panel, a path resolver, and peek or poke controls. Load the starter—`dut.uart.txd` resolves with value one—then try a deeper path and a missing-path demo so you see AttributeError in the sketch. Work a few challenges and use Check when ready. Orient here; do not tour every button.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb track, open this module’s DUT sketch example. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—the comment header shows the real cocotb poke and peek shape. Finally, run the demo with Python three; it resolves `uart.txd`, peeks, pokes to zero, then shows AttributeError on a ghost path.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,18p' — print the DUT-handle sketch header
sed -n '1,18p' dut_handle_demo.py

# python3 dut_handle_demo.py — resolve, peek, poke, missing path
python3 dut_handle_demo.py
```

## Slide 5 — Pitfalls to watch

Watch for inventing hierarchy names that are not in the netlist—AttributeError is the signal you mistyped the path. A common trap is forgetting `.value`; the handle is not the bit by itself. Another miss is treating a successful resolve as correct stimulus—peek after poke to confirm what the DUT saw. The browser tree is literacy; real fidelity is driving live handles against your simulator’s DUT.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, load the starter and try one missing-path challenge. On the real track, restate path walk and `.value` in your own words, then run the demo. When you are ready, take the short quiz, then continue to cocotb versus UVM roles in the next module.
