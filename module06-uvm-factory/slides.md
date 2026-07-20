---
marp: true
title: UVM factory
paginate: true
---

# UVM factory

UVM builds most testbench objects through a factory, not with bare constructors everywhere

---

## Create, type override, instance override
- Creation asks for a type by name
- A type override says whenever anyone requests base driver
- An instance override targets one hierarchy path
- If both apply at the same path, instance wins
- Sequences and agents follow the same idea
- The hierarchy source still says base driver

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

# sed -n '1,18p' — print the factory-override sketch header
sed -n '1,18p' factory_override.py

# python3 factory_override.py — create with type override to error_driver
python3 factory_override.py

```

---

## Pitfalls to watch
- Watch for bypassing the factory with a bare constructor on UVM components
- A common trap is setting overrides after the object is already constructed
- Another miss is confusing type and instance overrides
- The browser sketch is shared literacy

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser, run create on the starter and explain the constructed type without looking
- On the real track
- When you are ready

