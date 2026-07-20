---
marp: true
title: cocotb DUT handle
paginate: true
---

# cocotb DUT handle

Triggers tell you when to act

---

## Path walk and .value
- `dut` is the hierarchy root the simulator hands your test
- Attribute dots walk instances
- Reading `.value` peeks; assigning `.value` pokes
- A missing name raises AttributeError, there is no silent None for a bad path
- Deeper nests like `dut.core.regs.r0` are the same idea

---

## Browser lab
![Browser lab starter](assets/lab-starter.png)

---

## Real shell practice
![Real shell session](assets/real-shell.png)

---

## Real shell practice — try these

```
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,18p' — print the DUT-handle sketch header
sed -n '1,18p' dut_handle_demo.py

# python3 dut_handle_demo.py — resolve, peek, poke, missing path
python3 dut_handle_demo.py

```

---

## Pitfalls to watch
- Watch for inventing hierarchy names that are not in the netlist
- A common trap is forgetting `.value`; the handle is not the bit by itself
- Another miss is treating a successful resolve as correct stimulus
- The browser tree is literacy

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, load the starter and try one missing-path challenge
- On the real track, restate path walk and `.value` in your own words, then run the demo
- When you are ready

