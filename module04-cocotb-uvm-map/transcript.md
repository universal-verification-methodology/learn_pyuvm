# Module 04 — cocotb to UVM roles

**Module id:** module04-cocotb-uvm-map  
**Lab:** cocotb-uvm-map  
**Tracks:** A · B

## Slide 1 — cocotb to UVM roles

You can write a plain cocotb coroutine, or grow into pyuvm components that mirror SystemVerilog UVM. This module is the role bridge: same jobs—test entry, waiting on time, DUT access, driving, agents, and checking—different language and packaging. Hear the mapping once, and later pyuvm and Accellera slides will feel like cousins, not a new language.

## Slide 2 — Same jobs, three stacks

Plain cocotb is an async Python testbench: decorator, awaits, DUT handles, and asserts. pyuvm reshapes UVM-style components in Python on top of cocotb—agents, drivers, scoreboards. SystemVerilog UVM is the Accellera library your sibling course teaches. Map them roughly: the test entry is decorator or MODULE versus UVM test name; awaits map to edge and delay controls; dut signal maps to a virtual interface; pin assigns or a pyuvm driver map to a UVM driver; a pyuvm agent maps to a uvm agent; asserts climb toward a scoreboard.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the cocotb versus UVM map. You will see paired role cards and a Mark mapped control. Load the starter—DUT handle already mapped to the virtual interface idea—then select other pairs and mark them until the bridge feels complete. Work a few challenges and use Check when ready. Orient here; do not tour every control.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb track, open this module’s role-map sketch. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—the comment header is the six-pair map in plain text. Finally, run the script with Python three; it prints each Python side next to its SystemVerilog UVM cousin and highlights the starter focus: DUT signal to virtual interface.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,20p' — print the role-map sketch header
sed -n '1,20p' role_map.py

# python3 role_map.py — print the six cocotb/pyuvm to SV UVM pairs
python3 role_map.py
```

## Slide 5 — Pitfalls to watch

Watch for treating the map as a one-to-one API cheat sheet—it is roles, not drop-in syntax. A common trap is assuming plain cocotb already has agents; that structure arrives with pyuvm or careful discipline. Another miss is forgetting that waiting and DUT access still look like cocotb even inside pyuvm. The browser pairs are literacy; fidelity is running real cocotb or pyuvm against a DUT, and SystemVerilog UVM when you need the Accellera stack.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, load the starter and mark a few more pairs. On the real track, restate three roles and their SystemVerilog cousins in your own words, then run the sketch. When you are ready, take the short quiz, then continue to shared UVM phase sketches in the next module.
