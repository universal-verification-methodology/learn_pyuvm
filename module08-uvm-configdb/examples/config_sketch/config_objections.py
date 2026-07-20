# UVM / pyuvm ConfigDB + objections (literacy — not a live sim run)
#
# ConfigDB: set(path, field, value) · get walks up until match
#   Longer (more specific) path wins · field string must match
#   Sibling agents do not see each other's sets
#
# Objections (paired sketch): raise in run → work → drop
#   total > 0 keeps run open · all holders must drop

DB = [("env.agent", "vif", "uart_vif")]


def get(get_path: str, field: str):
    parts = get_path.split(".") if get_path else []
    candidates = []
    for i in range(len(parts), -1, -1):
        ctx = ".".join(parts[:i])
        for path, f, val in DB:
            if path == ctx and f == field:
                candidates.append((path, val, len(path)))
    if not candidates:
        return None
    candidates.sort(key=lambda x: x[2], reverse=True)
    return candidates[0][0], candidates[0][1]


def main() -> None:
    print("ConfigDB")
    print("-" * 48)
    print("set: env.agent / vif = uart_vif")
    hit = get("env.agent.drv", "vif")
    print(f"get env.agent.drv / vif → HIT {hit[1]} @{hit[0]}")
    print("-" * 48)
    print("objections (paired): raise → work → drop; total>0 keeps run")
    print("starter: vif @ env.agent")
    print("DONE")


if __name__ == "__main__":
    main()
