# cocotb DUT handle literacy (not a live simulator run)
#
# Real cocotb looks like:
#
#   await RisingEdge(dut.clk)
#   dut.uart.txd.value = 0    # poke
#   bit = int(dut.uart.txd.value)  # peek
#   # dut.uart.ghost  → AttributeError if path missing
#
# Hierarchy: dut.<inst>.<signal> mirrors the design tree.
# .value is the pin/register payload — assign to poke, read to peek.


class Signal:
    def __init__(self, value: object) -> None:
        self.value = value


class Hierarchy:
    """Tiny attribute-walk stand-in for dut.uart.txd."""

    def __init__(self, tree: dict) -> None:
        self._tree = tree

    def __getattr__(self, name: str):
        if name.startswith("_"):
            raise AttributeError(name)
        if name not in self._tree:
            raise AttributeError(name)
        child = self._tree[name]
        if isinstance(child, dict):
            return Hierarchy(child)
        return Signal(child)


def main() -> None:
    dut = Hierarchy(
        {
            "clk": 0,
            "uart": {"txd": 1, "rxd": 1},
            "core": {"regs": {"r0": 0}},
        }
    )
    print("resolve dut.uart.txd")
    handle = dut.uart.txd
    print(f"peek .value → {handle.value}")
    handle.value = 0
    print(f"poke .value = 0 → now {handle.value}")
    try:
        _ = dut.uart.ghost
    except AttributeError:
        print("dut.uart.ghost → AttributeError (missing path)")
    print("DONE")


if __name__ == "__main__":
    main()
