# UVM / pyuvm factory literacy (not a live sim run)
#
# Shared idea with SV UVM: create via factory so overrides can swap types.
#
#   create(requested)           → constructed type (maybe overridden)
#   type override               → everywhere: base → alternate
#   instance override           → one hierarchy path; wins over type
#
# Starter story: create(base_driver) → error_driver via type override

REQUESTED = "base_driver"
TYPE_OVERRIDES = {"base_driver": "error_driver"}
INST_OVERRIDES = {}  # path → (from, to)


def create(requested: str, path: str = "env.agent.drv") -> str:
    if path in INST_OVERRIDES:
        frm, to = INST_OVERRIDES[path]
        if frm == requested:
            return to
    return TYPE_OVERRIDES.get(requested, requested)


def main() -> None:
    print("UVM / pyuvm factory")
    print("-" * 48)
    print(f"requested:   {REQUESTED}")
    print(f"type override: {REQUESTED} → {TYPE_OVERRIDES[REQUESTED]}")
    constructed = create(REQUESTED)
    print(f"create(...) → constructed: {constructed}")
    print("-" * 48)
    print("starter: type override driver")
    print("DONE")


if __name__ == "__main__":
    main()
