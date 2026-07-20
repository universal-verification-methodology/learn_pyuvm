# UVM / pyuvm phase spine (literacy — not a live sim run)
#
# Shared with SV UVM: same schedule, Python method names in pyuvm.
#
#   build_phase   — construct tree (top-down)
#   connect_phase — wire TLM / vif (bottom-up)
#   run_phase     — time advances; objections keep run alive
#   check_phase   — scoreboards / self-checks
#   report_phase  — summaries / error counts
#
# Objections: raise in run → work → drop; when all drop, run ends.

PHASES = [
    ("build_phase", "construct component tree (top-down)"),
    ("connect_phase", "wire ports / vif (bottom-up)"),
    ("run_phase", "stimulus + awaits; objections gate end"),
    ("check_phase", "pass vs fail decisions"),
    ("report_phase", "print summaries"),
]


def main() -> None:
    print("UVM / pyuvm phase spine")
    print("-" * 52)
    for name, blurb in PHASES:
        mark = "  ← HERE (objection raised)" if name == "run_phase" else ""
        print(f"{name:16}  {blurb}{mark}")
    print("-" * 52)
    print("starter: run_phase + objection=1")
    print("DONE")


if __name__ == "__main__":
    main()
