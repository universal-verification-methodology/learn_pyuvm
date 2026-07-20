# UVM / pyuvm agent anatomy (literacy — not a live sim run)
#
# Agent = protocol unit around one interface
#   ├── sequencer   (if active)  — sequences → seq_items → driver
#   ├── driver      (if active)  — items → vif → DUT
#   └── monitor     (always)     — vif → analysis port
#
# Active  = sequencer + driver + monitor
# Passive = monitor only (observe, do not drive)
#
# Seq flow (sibling sketch): sequence → sequencer → driver → vif → DUT

def main() -> None:
    print("UVM / pyuvm agent")
    print("-" * 48)
    print("mode: ACTIVE")
    print("  sequencer  — hand items to driver")
    print("  driver     ← HERE (drive path)")
    print("  monitor    — sample vif, publish")
    print("-" * 48)
    print("seq flow: sequence → sequencer → driver → vif → DUT")
    print("starter: active agent, driver selected")
    print("DONE")


if __name__ == "__main__":
    main()
