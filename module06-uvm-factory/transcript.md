# Module 06 — Factory (shared sketch)

**Module id:** module06-uvm-factory  
**Lab:** uvm-factory  
**Tracks:** A · B

## Slide 1 — UVM factory

UVM builds most testbench objects through a factory—not with bare constructors everywhere. That indirection lets you swap drivers, sequences, or whole agents without rewriting the hierarchy. The same idea shows up in pyuvm: requested type versus constructed type, type override versus instance override. We will use the shared browser lab for the picture, then print a tiny Python sketch of the create path.

## Slide 2 — Create, type override, instance override

Creation asks for a type by name—typical pattern is type-id create with a parent component. A type override says whenever anyone requests base driver, build error driver instead—every path gets the swap. An instance override targets one hierarchy path—only that agent’s driver gets the special type. If both apply at the same path, instance wins. Sequences and agents follow the same idea. The hierarchy source still says base driver; the factory decides what you actually get—in SystemVerilog UVM and in pyuvm alike.

## Slide 3 — Browser lab

![Browser lab starter](assets/lab-starter.png)

In the browser lab track, open the factory override sketch. You will see requested type, instance path, override tables, and the constructed result. Load the starter—base driver with a type override to error driver. Press create and read which type was built and why. Try the instance override preset to see path-specific winning over type. Work a few challenges, then Check. Orient here; this is override literacy, not a full compile.

## Slide 4 — Real shell practice

![Real shell session](assets/real-shell.png)

In the real cocotb and pyuvm track, open this module’s factory sketch. First, print the working directory so you know where you are. Then list everything here, including hidden files, in the long format. Peek at the top of the sketch with sed—the comment header covers create, type override, and instance override in plain language. Finally, run the script with Python three; it prints requested base driver and constructed error driver via the type override.

```bash
# pwd — print working directory (where am I?)
pwd

# ls -la — list all entries, long format (what is here?)
ls -la

# sed -n '1,18p' — print the factory-override sketch header
sed -n '1,18p' factory_override.py

# python3 factory_override.py — create with type override to error_driver
python3 factory_override.py
```

## Slide 5 — Pitfalls to watch

Watch for bypassing the factory with a bare constructor on UVM components—you lose override hooks. A common trap is setting overrides after the object is already constructed—register them before create in build. Another miss is confusing type and instance overrides—instance is narrower and wins at a matching path. The browser sketch is shared literacy; real fidelity is pyuvm or Accellera factory creates in a live run.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser, run create on the starter and explain the constructed type without looking. On the real track, sketch one type override and one instance override for a driver swap, then run the demo. When you are ready, take the short quiz, then continue to agent and sequence flow in the next module.
