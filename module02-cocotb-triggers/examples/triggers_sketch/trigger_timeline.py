# cocotb triggers literacy — await kinds (not a live simulator run)
#
# Real cocotb looks like:
#
#   from cocotb.triggers import RisingEdge, Timer, First, Combine
#
#   await RisingEdge(dut.clk)          # next 0→1
#   await Timer(25, units="ns")        # delay (no edge)
#   await First(RisingEdge(dut.clk), Timer(40, units="ns"))
#   await Combine(RisingEdge(dut.clk), Timer(25, units="ns"))
#
# RisingEdge → pin edge event
# Timer      → time delay
# First      → earliest wins
# Combine    → wait for all

import asyncio


async def rising_edge_demo() -> None:
    """Stand-in for await RisingEdge(clk) firing at t≈10."""
    print("await RisingEdge(clk) — suspend")
    await asyncio.sleep(0.04)
    print("resume @ t=10 (clk rose)")


async def timer_demo() -> None:
    """Stand-in for await Timer(25, units='ns')."""
    print("await Timer(25) — suspend")
    await asyncio.sleep(0.05)
    print("resume @ t=25 (timer)")


async def first_demo() -> None:
    """Stand-in for First(edge, Timer) where the edge wins."""
    print("await First(RisingEdge, Timer(40)) — suspend")
    edge = asyncio.create_task(asyncio.sleep(0.03, result="RisingEdge"))
    timer = asyncio.create_task(asyncio.sleep(0.08, result="Timer"))
    done, pending = await asyncio.wait(
        {edge, timer}, return_when=asyncio.FIRST_COMPLETED
    )
    for t in pending:
        t.cancel()
    winner = next(iter(done)).result()
    print(f"resume — {winner} wins (earliest)")


async def main() -> None:
    print("enter trigger demos")
    await rising_edge_demo()
    await timer_demo()
    await first_demo()
    print("DONE")


if __name__ == "__main__":
    asyncio.run(main())
