# Module 08 — ConfigDB & objections

**Module id:** module08-uvm-configdb  
**Lab:** uvm-configdb (primary) · uvm-objections (paired)  
**Tracks:** A · B

## Slide 1 — ConfigDB and objections

After the factory builds your tree, components still need configuration—virtual interfaces, active versus passive, timeouts. ConfigDB is the shared bulletin board: set a field at a hierarchy path, get it later by walking up. Objections are the other half of this module: they keep run phase alive until every raiser drops. Both ideas appear in pyuvm the same way they do in SystemVerilog UVM. We will use the ConfigDB lab as the main picture, then print a tiny set-get sketch.

## Slide 2 — Set, get, and keeping run open

Set stores a value under a context path plus field name—typical example is a virtual interface on env dot agent. Get asks from a component path; the lookup walks that component, then its parent, then upward. If several sets match, the longest—most specific—path wins. Wrong field name means miss. Sibling agents do not see each other’s sets. Separately, in run phase you raise an objection while work continues and drop when finished—total count greater than zero keeps the simulation open; forgetting to drop hangs the run. ConfigDB wires handles; objections gate time.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the ConfigDB key-path lab. You will see set entries, a get path and field, and the walk-up trace. Load the starter—vif set on env dot agent, get from the driver underneath. Run get and read which entry matched. Try wrong-field or more-specific-wins presets when curious. Optionally open the objections sketch afterward: raise keeps run open, drop until zero ends it. Work a few challenges, then Check. Orient here; this is lookup and run-gate literacy, not a full compile.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb and pyuvm track, open this module’s config sketch. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—comments cover ConfigDB set-get rules and the objection line. Finally, run the script with Python three; it prints a starter hit: the driver gets the UART virtual interface from the agent path.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,18p' — print the ConfigDB / objections sketch header
sed -n '1,18p' config_objections.py

# python3 config_objections.py — get vif from env.agent.drv → HIT
python3 config_objections.py
```

## Slide 5 — Pitfalls to watch

Configure early—if you set after the getter already ran in build, the lookup misses. Field strings are case-sensitive: vif and VIF are different keys. Sibling agents do not see each other’s sets sideways. On objections, every raise needs a matching drop—that is the classic hung run. The browser models are shared literacy; real fidelity is pyuvm or Accellera ConfigDB and objection calls in a live test.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, run get on the ConfigDB starter and explain the winning path; peek at objections if you want the raise-drop picture. On the real track, sketch one set-get for a vif and one balanced raise-drop, then run the demo. When you are ready, take the short quiz, then continue to scoreboard and multi-agent in the next module.
