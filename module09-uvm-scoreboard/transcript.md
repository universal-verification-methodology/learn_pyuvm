# Module 09 — Scoreboard & multi-agent

**Module id:** module09-uvm-scoreboard  
**Lab:** uvm-scoreboard (primary) · uvm-multi-agent (paired)  
**Tracks:** A · B

## Slide 1 — Scoreboard and multi-agent

A scoreboard checks that what you predicted matches what the DUT actually did. Predicted transactions land in expect; observed traffic from monitors lands in actual; compare decides pass or fail. When several agents share one environment, their analysis ports often fan into one shared scoreboard—that is the multi-agent picture. Both ideas appear in pyuvm the same way they do in SystemVerilog UVM. We will use the scoreboard lab for the picture, then print a tiny expect-actual sketch.

## Slide 2 — Predict, observe, compare, fan-in

The predict path builds what should happen—a reference model or checker pushes into expect. The observe path is the monitor analysis port—real bus activity becomes actual. Compare pops the fronts and checks equality. Orphans are leftovers: expect with no actual, or actual with no expect—usually bugs at end of test. In a multi-agent env, UART and SPI monitors can both publish into the same scoreboard so one compare path sees the whole story.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the scoreboard expect-actual lab. Load the starter—both queues hold hex A five—and click Compare for pass. Try mismatch and orphan presets so you feel fail versus leftover. Then open the multi-agent sketch: UART plus SPI into a shared scoreboard, and notice the fan-in links. Work a few challenges on each, then Check. Orient here; this is compare literacy, not a full compile.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb and pyuvm track, open this module’s scoreboard sketch. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—comments cover expect, actual, compare, and the multi-agent fan-in line. Finally, run the script with Python three; it prints a starter match of hex A five and PASS.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,18p' — print the scoreboard sketch header
sed -n '1,18p' scoreboard_compare.py

# python3 scoreboard_compare.py — compare expect/actual 0xA5 → PASS
python3 scoreboard_compare.py
```

## Slide 5 — Pitfalls to watch

Empty queues that “pass” compare are a trap—orphans deserve attention, and leftovers at test end usually mean a missed transaction. In-order compare is not universal; some protocols need out-of-order matching. When several agents share one scoreboard, connect every analysis port or traffic never reaches expect and actual. The browser labs are shared literacy; real fidelity is pyuvm or Accellera write-expect and write-actual in a live run.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, run starter compare pass, then peek at multi-agent fan-in. On the real track, restate expect versus actual and orphans in your own words, then run the demo. When you are ready, take the short quiz, then continue to the offline pyuvm example in the next module.
