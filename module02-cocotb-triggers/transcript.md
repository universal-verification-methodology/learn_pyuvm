# Module 02 — cocotb triggers

**Module id:** module02-cocotb-triggers  
**Lab:** cocotb-triggers  
**Tracks:** A · B

## Slide 1 — cocotb triggers

Await is how Python waits on simulation events. This module names the common triggers: rising edge, timer, first, and combine. Once those four feel natural, you can read almost any cocotb or pyuvm run-phase body without guessing what the coroutine is waiting for. Think of them as the vocabulary every later await will reuse.

## Slide 2 — Edge, timer, first, combine

Rising edge waits for the next zero-to-one on a pin—usually the clock. Timer waits a duration; it does not need an edge. First takes several triggers and resumes when the earliest completes, cancelling the rest. Combine waits until every listed trigger has finished—so it completes at the latest of them. pyuvm tests still await these under the hood; the shape does not change when you move from a plain cocotb test into a UVM-style run phase.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the cocotb triggers sketch. You will see a challenge panel, a timeline, and controls for which await kind to run. Load the starter—rising edge firing at time ten—and watch the await resume when the clock rises. Try a timer-only preset, then first where the edge wins, then combine so you feel “all must finish.” Work a few challenges and use Check when ready. Orient here; do not tour every control.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb track, open this module’s triggers sketch example. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—the comment header shows the real cocotb import lines for rising edge, timer, first, and combine. Finally, run the timeline script with Python three; it prints suspend and resume stand-ins so you hear the same story without a simulator yet.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,22p' — print the trigger sketch header
sed -n '1,22p' trigger_timeline.py

# python3 trigger_timeline.py — run RisingEdge / Timer / First demos
python3 trigger_timeline.py
```

## Slide 5 — Pitfalls to watch

Watch for treating timer like an edge—it ignores clock rises. A common trap is mixing first with combine: first is earliest wins; combine is wait for all. Another miss is a rising-edge await with no rising edge in sight—it will hang or fail in a real run, and the sketch shows that failure mode on purpose. The browser timeline is literacy; real fidelity is awaiting these triggers against a live DUT clock.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, load the starter and try first versus combine once. On the real track, restate the four trigger kinds in your own words and run the sketch. When you are ready, take the short quiz, then continue to the cocotb DUT handle in the next module.
