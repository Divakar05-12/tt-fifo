
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


async def clock_cycle(dut):
    """Wait for one clock cycle and allow RTL updates."""
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")


@cocotb.test()
async def test_fifo(dut):

    dut._log.info("Starting 8-bit FIFO verification")

    # ------------------------------------------------
    # 1. Start clock
    # ------------------------------------------------

    cocotb.start_soon(
        Clock(dut.clk, 10, unit="ns").start()
    )

    # ------------------------------------------------
    # 2. Initialize inputs
    # ------------------------------------------------

    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # ------------------------------------------------
    # 3. Apply active-low reset
    # ------------------------------------------------

    dut.rst_n.value = 0
    await clock_cycle(dut)

    dut.rst_n.value = 1
    await clock_cycle(dut)

    # Check FIFO empty after reset
    status = int(dut.uio_out.value)

    assert (status & 0x08) != 0, "FIFO should be EMPTY"

    dut._log.info("PASS: Reset and empty condition")

    # ------------------------------------------------
    # 4. Write four data values
    # ------------------------------------------------

    data_values = [10, 20, 30, 40]

    for data in data_values:

        dut.ui_in.value = data
        dut.uio_in.value = 0b01  # Write enable

        await clock_cycle(dut)

    dut.uio_in.value = 0

    dut._log.info("PASS: Four data values written")

    # ------------------------------------------------
    # 5. Check FIFO full condition
    # ------------------------------------------------

    status = int(dut.uio_out.value)

    assert (status & 0x04) != 0, "FIFO should be FULL"

    dut._log.info("PASS: FIFO full condition")

    # ------------------------------------------------
    # 6. Check overflow protection
    # ------------------------------------------------

    dut.ui_in.value = 99
    dut.uio_in.value = 0b01

    await clock_cycle(dut)

    dut.uio_in.value = 0

    status = int(dut.uio_out.value)

    assert (status & 0x04) != 0, "FIFO full flag lost"

    dut._log.info("PASS: Overflow protection")

    # ------------------------------------------------
    # 7. Read and verify FIFO data
    # ------------------------------------------------

    for expected_data in data_values:

        actual_data = int(dut.uo_out.value)

        assert actual_data == expected_data, (
            f"Data mismatch: Expected {expected_data}, "
            f"Received {actual_data}"
        )

        dut.uio_in.value = 0b10  # Read enable

        await clock_cycle(dut)

    dut.uio_in.value = 0

    dut._log.info("PASS: FIFO data ordering")

    # ------------------------------------------------
    # 8. Check FIFO empty after reading all data
    # ------------------------------------------------

    status = int(dut.uio_out.value)

    assert (status & 0x08) != 0, "FIFO should be EMPTY"

    dut._log.info("PASS: FIFO empty condition")

    # ------------------------------------------------
    # 9. Check underflow protection
    # ------------------------------------------------

    dut.uio_in.value = 0b10

    await clock_cycle(dut)

    dut.uio_in.value = 0

    status = int(dut.uio_out.value)

    assert (status & 0x08) != 0, (
        "FIFO should remain EMPTY after invalid read"
    )

    dut._log.info("PASS: Underflow protection")

    # ------------------------------------------------
    # 10. Verification completed
    # ------------------------------------------------

    dut._log.info("--------------------------------")
    dut._log.info("ALL FIFO TESTS PASSED SUCCESSFULLY")
    dut._log.info("--------------------------------")
