---
marp: true
title: UVM phases
paginate: true
---

# UVM phases

UVM does not run your whole testbench in one open-ended coroutine

---

## Build, connect, run, check, report
- Build constructs the component tree
- Connect wires TLM ports and virtual interfaces, usually bottom-up after everything exists
- Run is where time advances
- When all objections drop, run ends and cleanup phases continue
- Check is where scoreboards and self-checks decide pass versus fail
- Report prints summaries and error counts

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

# sed -n '1,20p' — print the phase-spine sketch header
sed -n '1,20p' phase_timeline.py

# python3 phase_timeline.py — print build through report with run highlighted
python3 phase_timeline.py

```

---

## Pitfalls to watch
- Watch for driving the DUT in build, build is for construction and configuration, not time
- A common trap is forgetting objections in run
- Another miss is assuming connect and build walk the same direction
- The browser timeline is a shared sketch

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, load the starter, walk the core five phases, and finish a few challenges
- On the real track
- When you are ready

