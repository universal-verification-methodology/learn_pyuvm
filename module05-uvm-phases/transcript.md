# Module 05 — UVM phases (shared sketch)

**Module id:** module05-uvm-phases  
**Lab:** uvm-phases  
**Tracks:** A · B

## Slide 1 — UVM phases

UVM does not run your whole testbench in one open-ended coroutine. It walks a fixed phase schedule so construction, wiring, stimulus, and checking happen in a predictable order. This shared sketch is that timeline—the same spine pyuvm uses in Python and SystemVerilog UVM uses in Accellera. We will use the browser lab for the picture, then print the schedule in a small Python sketch.

## Slide 2 — Build, connect, run, check, report

Build constructs the component tree—test creates env, env creates agents—typically top-down through the factory. Connect wires TLM ports and virtual interfaces, usually bottom-up after everything exists. Run is where time advances: sequences start, drivers wiggle pins, awaits fire, and objections tell UVM the test is not finished yet. When all objections drop, run ends and cleanup phases continue. Check is where scoreboards and self-checks decide pass versus fail. Report prints summaries and error counts. Those five are the spine every UVM engineer memorizes first—including on the pyuvm path.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the UVM phase timeline lab. You will see a horizontal phase rail, a preset picker, and detail for the selected phase. Load the starter—it pauses in run with an objection raised so you see why simulation stays open. Click build and connect to compare top-down versus bottom-up. Step toward check and report for post-run cleanup. Work a few challenges, then Check. Orient here; this is schedule literacy, not a full simulator run.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb and pyuvm track, open this module’s phase sketch. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—the comment header lists the five core phases with Python method names. Finally, run the script with Python three; it prints the spine and marks run as the starter focus with an objection raised.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,20p' — print the phase-spine sketch header
sed -n '1,20p' phase_timeline.py

# python3 phase_timeline.py — print build through report with run highlighted
python3 phase_timeline.py
```

## Slide 5 — Pitfalls to watch

Watch for driving the DUT in build—build is for construction and configuration, not time. A common trap is forgetting objections in run—a test that raises none may end before your sequences finish. Another miss is assuming connect and build walk the same direction—connect is bottom-up wiring after the tree exists. The browser timeline is a shared sketch; real fidelity is pyuvm or SystemVerilog UVM phase callbacks in a live run.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, load the starter, walk the core five phases, and finish a few challenges. On the real track, recite build through report from memory and note where objections belong. When you are ready, take the short quiz, then continue to the factory sketch in the next module.
