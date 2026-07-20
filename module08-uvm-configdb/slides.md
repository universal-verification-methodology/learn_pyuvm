---
marp: true
title: ConfigDB and objections
paginate: true
---

# ConfigDB and objections

After the factory builds your tree

---

## Set, get, and keeping run open
- Set stores a value under a context path plus field name
- Get asks from a component path
- If several sets match, the longest, most specific, path wins
- Wrong field name means miss
- Sibling agents do not see each other’s sets
- Forgetting to drop hangs the run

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

# sed -n '1,18p' — print the ConfigDB / objections sketch header
sed -n '1,18p' config_objections.py

# python3 config_objections.py — get vif from env.agent.drv → HIT
python3 config_objections.py

```

---

## Pitfalls to watch
- Configure early, if you set after the getter already ran in build, the lookup misses
- Field strings are case-sensitive: vif and VIF are different keys
- Sibling agents do not see each other’s sets sideways
- On objections, every raise needs a matching drop, that is the classic hung run
- The browser models are shared literacy

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, run get on the ConfigDB starter and explain the winning path
- On the real track
- When you are ready

