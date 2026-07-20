---
marp: true
title: cocotb to UVM roles
paginate: true
---

# cocotb to UVM roles

You can write a plain cocotb coroutine, or grow into pyuvm components that mirror SystemVerilog UVM

---

## Same jobs, three stacks
- Plain cocotb is an async Python testbench: decorator, awaits, DUT handles, and asserts
- Pyuvm reshapes UVM-style components in Python on top of cocotb
- SystemVerilog UVM is the Accellera library your sibling course teaches
- Map them roughly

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

# sed -n '1,20p' — print the role-map sketch header
sed -n '1,20p' role_map.py

# python3 role_map.py — print the six cocotb/pyuvm to SV UVM pairs
python3 role_map.py

```

---

## Pitfalls to watch
- Watch for treating the map as a one-to-one API cheat sheet
- A common trap is assuming plain cocotb already has agents
- Another miss is forgetting that waiting and DUT access still look like cocotb even inside
- The browser pairs are literacy

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, load the starter and mark a few more pairs
- On the real track
- When you are ready

