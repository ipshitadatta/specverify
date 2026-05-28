import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, Timer
import json

# Coverage tracker
coverage = {
    "idle_visited":     False,
    "start_triggered":  False,
    "transfer_started": False,
    "done_asserted":    False,
    "reset_tested":     False,
}

async def reset_dut(dut):
    dut.rst_n.value  = 0
    dut.start.value  = 0
    dut.stop.value   = 0
    dut.data_in.value = 0
    await Timer(20, units="ns")
    dut.rst_n.value  = 1
    coverage["reset_tested"] = True

@cocotb.test()
async def test_idle(dut):
    """Test reset and idle state."""
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    await reset_dut(dut)
    await RisingEdge(dut.clk)
    assert dut.busy.value == 0, "Should be idle after reset"
    coverage["idle_visited"] = True
    cocotb.log.info("COVERAGE: idle_visited = True")

@cocotb.test()
async def test_start(dut):
    """Test start condition."""
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    await reset_dut(dut)
    dut.data_in.value = 0b10101010
    dut.start.value   = 1
    await RisingEdge(dut.clk)
    dut.start.value   = 0
    await RisingEdge(dut.clk)
    assert dut.busy.value == 1, "Should be busy after start"
    coverage["start_triggered"] = True
    cocotb.log.info("COVERAGE: start_triggered = True")

@cocotb.test()
async def test_transfer(dut):
    """Test full data transfer."""
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    await reset_dut(dut)
    dut.data_in.value = 0b11001100
    dut.start.value   = 1
    await RisingEdge(dut.clk)
    dut.start.value   = 0
    coverage["transfer_started"] = True
    cocotb.log.info("COVERAGE: transfer_started = True")

    # Wait for done
    for _ in range(50):
        await RisingEdge(dut.clk)
        if dut.done.value == 1:
            coverage["done_asserted"] = True
            cocotb.log.info("COVERAGE: done_asserted = True")
            break

def save_coverage():
    with open("coverage_report.json", "w") as f:
        json.dump(coverage, f, indent=2)
    hit  = sum(coverage.values())
    total = len(coverage)
    print(f"\n=== COVERAGE REPORT ===")
    print(f"Bins hit: {hit}/{total} ({100*hit//total}%)")
    for k, v in coverage.items():
        print(f"  {'yes' if v else 'no'} {k}")
    print("=======================\n")

# Save at end
import atexit
atexit.register(save_coverage)
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, Timer
import json

# Coverage tracker
coverage = {
    "idle_visited":     False,
    "start_triggered":  False,
    "transfer_started": False,
    "done_asserted":    False,
    "reset_tested":     False,
}

async def reset_dut(dut):
    dut.rst_n.value  = 0
    dut.start.value  = 0
    dut.stop.value   = 0
    dut.data_in.value = 0
    await Timer(20, units="ns")
    dut.rst_n.value  = 1
    coverage["reset_tested"] = True

@cocotb.test()
async def test_idle(dut):
    """Test reset and idle state."""
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    await reset_dut(dut)
    await RisingEdge(dut.clk)
    assert dut.busy.value == 0, "Should be idle after reset"
    coverage["idle_visited"] = True
    cocotb.log.info("COVERAGE: idle_visited = True")

@cocotb.test()
async def test_start(dut):
    """Test start condition."""
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    await reset_dut(dut)
    dut.data_in.value = 0b10101010
    dut.start.value   = 1
    await RisingEdge(dut.clk)
    dut.start.value   = 0
    await RisingEdge(dut.clk)
    assert dut.busy.value == 1, "Should be busy after start"
    coverage["start_triggered"] = True
    cocotb.log.info("COVERAGE: start_triggered = True")

@cocotb.test()
async def test_transfer(dut):
    """Test full data transfer."""
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())
    await reset_dut(dut)
    dut.data_in.value = 0b11001100
    dut.start.value   = 1
    await RisingEdge(dut.clk)
    dut.start.value   = 0
    coverage["transfer_started"] = True
    cocotb.log.info("COVERAGE: transfer_started = True")

    # Wait for done
    for _ in range(50):
        await RisingEdge(dut.clk)
        if dut.done.value == 1:
            coverage["done_asserted"] = True
            cocotb.log.info("COVERAGE: done_asserted = True")
            break

def save_coverage():
    with open("coverage_report.json", "w") as f:
        json.dump(coverage, f, indent=2)
    hit  = sum(coverage.values())
    total = len(coverage)
    print(f"\n=== COVERAGE REPORT ===")
    print(f"Bins hit: {hit}/{total} ({100*hit//total}%)")
    for k, v in coverage.items():
        print(f"  {'yes' if v else 'no'} {k}")
    print("=======================\n")

# Save at end
import atexit
atexit.register(save_coverage)
