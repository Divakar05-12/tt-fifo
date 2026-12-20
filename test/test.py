
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


async def clock_cycle(dut):
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")


@cocotb.test()
async def test_fifo(dut):

    dut._log.info("Starting FIFO verification")

    # Start clock
    cocotb.start_soon(
        Clock(dut.clk, 10, unit="ns").start()
    )

    # Initialize
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # Active-low reset
    dut.rst_n.value = 0
    await clock_cycle(dut)

    dut.rst_n.value = 1
    await clock_cycle(dut)

    # Check empty condition
    assert int(dut.uio_out.value) & 2
    dut._log.info("PASS: FIFO reset and empty check")

    # Write four data values
    data_values = [10, 20, 30, 40]

    for data in data_values:
        dut.ui_in.value = data
        dut.uio_in.value = 1
        await clock_cycle(dut)

    dut.uio_in.value = 0

    # Check full condition
    assert int(dut.uio_out.value) & 1
    dut._log.info("PASS: FIFO full check")

    # Read and verify FIFO ordering
    for expected in data_values:

        actual = int(dut.uo_out.value)

        assert actual == expected, (
            f"Expected {expected}, got {actual}"
        )

        dut.uio_in.value = 2
        await clock_cycle(dut)

    dut.uio_in.value = 0

    # Check empty after reading all entries
    assert int(dut.uio_out.value) & 2

    dut._log.info("PASS: FIFO data ordering")
    dut._log.info("PASS: FIFO empty check")

    # Check that an empty FIFO does not accept a read
    dut.uio_in.value = 2
    await clock_cycle(dut)

    assert int(dut.uio_out.value) & 2

    dut.uio_in.value = 0

    dut._log.info("PASS: Underflow protection")
    dut._log.info("FIFO verification completed successfully")
