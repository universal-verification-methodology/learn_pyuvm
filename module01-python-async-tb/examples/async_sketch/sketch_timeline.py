# Python async TB literacy — cocotb shape (not a live simulator run)
#
# Real cocotb looks like:
#
#   import cocotb
#   from cocotb.triggers import Timer
#
#   @cocotb.test()
#   async def test(dut):
#       await Timer(10, units="ns")  # suspend → resume
#       # … poke / peek dut …
#
# async def  → coroutine (can await)
# await      → yield until a trigger fires (sim time can advance)
# @cocotb.test() → register entry for the cocotb runner
#
# Plain def + await → not a cocotb test coroutine.

import asyncio


async def test_timeline() -> None:
    """Stand-in for @cocotb.test async def + await Timer(...)."""
    print("enter test")
    print("await Timer(10) — suspend")
    await asyncio.sleep(0.05)  # literacy stand-in for await Timer(10, units="ns")
    print("resume after Timer")
    print("DONE")


if __name__ == "__main__":
    asyncio.run(test_timeline())
