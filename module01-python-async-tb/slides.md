---
marp: true
title: Python async TB
paginate: true
---

# Python async TB

A cocotb test is not a plain function that runs straight through

---

## Decorator, async def, await
- Three pieces work together
- The cocotb test decorator registers the coroutine as a runnable test entry
- Async def marks a coroutine that is allowed to suspend
- Await yields until a trigger resumes you, often a timer or a clock edge
- A plain def cannot await; if you try, you do not have a cocotb-style test coroutine
- With no await at all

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

# sed -n '1,20p' — print the first twenty lines of the sketch
sed -n '1,20p' sketch_timeline.py

# python3 sketch_timeline.py — run the enter/suspend/resume/DONE demo
python3 sketch_timeline.py

```

---

## Pitfalls to watch
- Watch for a plain def with await, cocotb needs async def
- A common trap is forgetting the test decorator
- Another miss is treating “no await” as “waiting on time”
- The browser sketch is literacy; real fidelity is cocotb plus your simulator driving a DUT

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, load the starter and finish a few challenges
- On the real track
- When you are ready

