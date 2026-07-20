---
marp: true
title: Scoreboard and multi-agent
paginate: true
---

# Scoreboard and multi-agent

A scoreboard checks that what you predicted matches what the DUT actually did

---

## Predict, observe, compare, fan-in
- The predict path builds what should happen
- The observe path is the monitor analysis port, real bus activity becomes actual
- Compare pops the fronts and checks equality
- Orphans are leftovers
- In a multi-agent env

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

# sed -n '1,18p' — print the scoreboard sketch header
sed -n '1,18p' scoreboard_compare.py

# python3 scoreboard_compare.py — compare expect/actual 0xA5 → PASS
python3 scoreboard_compare.py

```

---

## Pitfalls to watch
- Empty queues that “pass” compare are a trap, orphans deserve attention
- In-order compare is not universal; some protocols need out-of-order matching
- When several agents share one scoreboard
- The browser labs are shared literacy

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, run starter compare pass, then peek at multi-agent fan-in
- On the real track
- When you are ready

