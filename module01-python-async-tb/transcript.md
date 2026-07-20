# Module 01 — Python async TB

**Module id:** module01-python-async-tb  
**Lab:** python-async-tb  
**Tracks:** A · B

## Slide 1 — Python async TB

A cocotb test is not a plain function that runs straight through. It is an async coroutine: it enters, suspends at await, and resumes when a trigger fires. This module teaches that shape—decorator, async def, and await—so later modules can talk about edges, DUT handles, and pyuvm roles without re-explaining the timeline.

## Slide 2 — Decorator, async def, await

Three pieces work together. The cocotb test decorator registers the coroutine as a runnable test entry. Async def marks a coroutine that is allowed to suspend. Await yields until a trigger resumes you—often a timer or a clock edge—and that is how simulation time advances from Python. A plain def cannot await; if you try, you do not have a cocotb-style test coroutine. With no await at all, an async test can still finish immediately—legal, but it never waits on time.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the Python async testbench sketch. You will see a challenge panel, a source sketch, and a timeline for enter, suspend, resume, and done. Load the starter—decorated async test with one timer await—and watch Run finish with done. Try the plain-def preset so you see the fail path, then step or demo another preset. Work a few challenges and use Check when your answer matches. The lab teaches the layout; you do not need a full UI tour here.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb track, open this module’s async sketch example. First, print the working directory so you know where you are. Then list the files. Peek at the top of the sketch—comments show the real cocotb shape with the decorator, async def, and await Timer. Finally, run the timeline script with Python three; it prints enter, suspend, resume, and done using a short sleep as a literacy stand-in for a simulator timer.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,20p' — print the first twenty lines of the sketch
sed -n '1,20p' sketch_timeline.py

# python3 sketch_timeline.py — run the enter/suspend/resume/DONE demo
python3 sketch_timeline.py
```

## Slide 5 — Pitfalls to watch

Watch for a plain def with await—cocotb needs async def. A common trap is forgetting the test decorator: a valid coroutine that is never registered will not run as a cocotb test. Another miss is treating “no await” as “waiting on time”—zero awaits means the body finishes without suspending. The browser sketch is literacy; real fidelity is cocotb plus your simulator driving a DUT.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, load the starter and finish a few challenges. On the real track, restate async def and await in your own words, then run the sketch timeline once. When you are ready, take the short quiz, then continue to cocotb triggers in the next module.
