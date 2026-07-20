---
marp: true
title: cocotb triggers
paginate: true
---

# cocotb triggers

Await is how Python waits on simulation events

---

## Edge, timer, first, combine
- Rising edge waits for the next zero-to-one on a pin, usually the clock
- Timer waits a duration; it does not need an edge
- First takes several triggers and resumes when the earliest completes, cancelling the rest
- Combine waits until every listed trigger has finished
- Pyuvm tests still await these under the hood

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

# sed -n '1,22p' — print the trigger sketch header
sed -n '1,22p' trigger_timeline.py

# python3 trigger_timeline.py — run RisingEdge / Timer / First demos
python3 trigger_timeline.py

```

---

## Pitfalls to watch
- Watch for treating timer like an edge, it ignores clock rises
- A common trap is mixing first with combine
- The sketch shows that failure mode on purpose
- The browser timeline is literacy

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, load the starter and try first versus combine once
- On the real track, restate the four trigger kinds in your own words and run the sketch
- When you are ready

