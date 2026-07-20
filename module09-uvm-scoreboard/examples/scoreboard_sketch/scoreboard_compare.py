# UVM / pyuvm scoreboard literacy (not a live sim run)
#
#   predict  → expect queue
#   observe  → actual queue (monitor analysis)
#   compare  → pop fronts; PASS if equal, FAIL if differ
#   orphans  → leftovers at end of test (usually bugs)
#
# Multi-agent (paired): UART + SPI monitors fan into one shared scoreboard

def compare(expect, actual):
    if not expect and not actual:
        return "empty"
    if not expect:
        return "orphan actual"
    if not actual:
        return "orphan expect"
    e, a = expect[0], actual[0]
    return "PASS" if e == a else "FAIL"


def main() -> None:
    expect = ["0xA5"]
    actual = ["0xA5"]
    print("scoreboard")
    print("-" * 48)
    print(f"expect: {expect}")
    print(f"actual: {actual}")
    print(f"compare → {compare(expect, actual)}")
    print("-" * 48)
    print("multi-agent: UART+SPI analysis → shared sb")
    print("starter: match 0xA5")
    print("DONE")


if __name__ == "__main__":
    main()
