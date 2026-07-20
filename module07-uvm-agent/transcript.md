# Module 07 — Agent / seq flow

**Module id:** module07-uvm-agent  
**Lab:** uvm-agent (primary) · uvm-seq-flow (paired)  
**Tracks:** A · B

## Slide 1 — Agent and sequence flow

An agent is the reusable protocol unit in UVM—and in pyuvm—the box that groups the pieces talking to one interface. Sequencer, driver, and monitor live inside that boundary; active versus passive decides whether you drive or only observe. Sequence flow is the stimulus path through that box: sequence to sequencer to driver to the interface. We will use the shared agent lab for the picture, then print a tiny anatomy sketch.

## Slide 2 — Sequencer, driver, monitor, active vs passive

The sequencer is where sequences meet hardware—it hands sequence items to the driver. The driver is the active path: it pulls items and wiggles pins through the virtual interface—or the DUT handle on the Python side. The monitor is the observe path: it samples the same interface and publishes transactions. An active agent builds sequencer plus driver plus monitor. A passive agent keeps the monitor only—useful on a bus you do not own but still need to see. One agent usually means one protocol interface. The paired sequence-flow sketch walks one item from sequencer to the DUT when you want that path in slow motion.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the agent anatomy lab. You will see the agent box, three inner blocks, and an active versus passive toggle. Load the starter—active agent with the driver highlighted on the drive path. Click sequencer and monitor to read what each does. Switch to passive and notice the drive path disappears while monitor remains. Optionally open the sequence-flow sketch afterward and step one item toward the DUT. Work a few challenges, then Check. Orient here; this is bundle literacy, not a full compile.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb and pyuvm track, open this module’s agent sketch. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—comments cover active versus passive build rules and the sequence-flow line. Finally, run the script with Python three; it prints an active agent with the driver marked as the starter focus.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,18p' — print the agent-anatomy sketch header
sed -n '1,18p' agent_anatomy.py

# python3 agent_anatomy.py — print active agent + seq flow line
python3 agent_anatomy.py
```

## Slide 5 — Pitfalls to watch

A common trap is stuffing two unrelated protocols into one agent—split agents instead. Passive does not mean “no monitor”; it means no driver path, so observation still happens. Another miss is forgetting the interface handle on the agent path before build ends—driver and monitor both need it. The browser sketches are shared literacy; real fidelity is a pyuvm or Accellera agent wired in connect phase.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, toggle active versus passive and explain what disappears; peek at sequence flow if you want the item path. On the real track, sketch one active agent with labeled sequencer, driver, and monitor, then run the demo. When you are ready, take the short quiz, then continue to ConfigDB and objections in the next module.
