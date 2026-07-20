---
marp: true
title: Agent and sequence flow
paginate: true
---

# Agent and sequence flow

An agent is the reusable protocol unit in UVM, and in pyuvm, the box that groups the pieces talking to one interface

---

## Sequencer, driver, monitor, active vs passive
- The sequencer is where sequences meet hardware, it hands sequence items to the driver
- The driver is the active path
- The monitor is the observe path: it samples the same interface and publishes transactions
- An active agent builds sequencer plus driver plus monitor
- A passive agent keeps the monitor only
- One agent usually means one protocol interface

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

# sed -n '1,18p' — print the agent-anatomy sketch header
sed -n '1,18p' agent_anatomy.py

# python3 agent_anatomy.py — print active agent + seq flow line
python3 agent_anatomy.py

```

---

## Pitfalls to watch
- A common trap is stuffing two unrelated protocols into one agent, split agents instead
- Passive does not mean “no monitor”; it means no driver path, so observation still happens
- Another miss is forgetting the interface handle on the agent path before build ends
- The browser sketches are shared literacy

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, toggle active versus passive and explain what disappears
- On the real track, sketch one active agent with labeled sequencer, driver
- When you are ready

