# cocotb / pyuvm ↔ SV UVM role map (literacy — not a live sim run)
#
# Plain cocotb  = async Python TB (triggers, dut handles, asserts)
# pyuvm         = UVM-like components in Python on top of cocotb
# SV UVM        = Accellera class library in SystemVerilog
#
# Rough map:
#   @cocotb.test / MODULE     ↔  uvm_test + +UVM_TESTNAME
#   await RisingEdge/Timer    ↔  @posedge / #delay
#   dut.signal                ↔  virtual interface
#   Python assigns / pyuvm drv↔  uvm_driver + vif
#   pyuvm agent               ↔  uvm_agent
#   assert / scoreboard       ↔  uvm scoreboard

PAIRS = [
    ("dut.signal", "vif / hierarchical"),
    ("@cocotb.test / pyuvm test", "uvm_test + +UVM_TESTNAME"),
    ("RisingEdge / Timer", "@posedge / #delay / wait"),
    ("Python pin assigns / pyuvm driver", "uvm_driver + vif"),
    ("pyuvm agent", "uvm_agent"),
    ("assert / pyuvm scoreboard", "uvm scoreboard"),
]


def main() -> None:
    print("cocotb/pyuvm  ↔  SV UVM")
    print("-" * 48)
    for py, uvm in PAIRS:
        print(f"{py}")
        print(f"  ↔  {uvm}")
    print("-" * 48)
    print("starter focus: dut.signal ↔ vif")
    print("mapped: dut")
    print("DONE")


if __name__ == "__main__":
    main()
