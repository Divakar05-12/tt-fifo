
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


async def clock_cycle(dut):
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")


@cocotb.test()
async def test_fifo(dut):

    dut._log.info("Starting 8-bit FIFO verification")

    # 1. Initialize inputs BEFORE starting the clock
    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # 2. Start clock
    cocotb.start_soon(
        Clock(dut.clk, 10, unit="ns").start()
    )

    # 3. Apply synchronous active-low reset for two clock cycles
    await clock_cycle(dut)
    await clock_cycle(dut)

    # Release reset
    dut.rst_n.value = 1
    await clock_cycle(dut)

    # Check status signals are known
    status_value = dut.uio_out.value

    assert status_value.is_resolvable, (
        f"Unknown status output after reset: {status_value}"
    )

    status = int(status_value)

    assert (status & 0x08) != 0, "FIFO should be EMPTY"

    dut._log.info("PASS: Reset and empty condition")

    # 4. Write four data values
    data_values = [10, 20, 30, 40]

    for data in data_values:
        dut.ui_in.value = data
        dut.uio_in.value = 0b01
        await clock_cycle(dut)

    dut.uio_in.value = 0

    dut._log.info("PASS: Four data values written")

    # 5. Check full condition
    status_value = dut.uio_out.value

    assert status_value.is_resolvable, (
        f"Unknown status output: {status_value}"
    )

    status = int(status_value)

    assert (status & 0x04) != 0, "FIFO should be FULL"

    dut._log.info("PASS: FIFO full condition")

    # 6. Check overflow protection
    dut.ui_in.value = 99
    dut.uio_in.value = 0b01

    await clock_cycle(dut)

    dut.uio_in.value = 0

    status = int(dut.uio_out.value)

    assert (status & 0x04) != 0, "FIFO full flag lost"

    dut._log.info("PASS: Overflow protection")

    # 7. Read and verify FIFO data
    for expected_data in data_values:

        actual_data_value = dut.uo_out.value

        assert actual_data_value.is_resolvable, (
            f"Unknown FIFO data output: {actual_data_value}"
        )

        actual_data = int(actual_data_value)

        assert actual_data == expected_data, (
            f"Expected {expected_data}, received {actual_data}"
        )

        dut.uio_in.value = 0b10
        await clock_cycle(dut)

    dut.uio_in.value = 0

    dut._log.info("PASS: FIFO data ordering")

    # 8. Check empty condition
    status = int(dut.uio_out.value)

    assert (status & 0x08) != 0, "FIFO should be EMPTY"

    dut._log.info("PASS: FIFO empty condition")

    # 9. Check underflow protection
    dut.uio_in.value = 0b10

    await clock_cycle(dut)

    dut.uio_in.value = 0

    status = int(dut.uio_out.value)

    assert (status & 0x08) != 0, (
        "FIFO should remain EMPTY after invalid read"
    )

    dut._log.info("PASS: Underflow protection")

    dut._log.info("--------------------------------")
    dut._log.info("ALL FIFO TESTS PASSED SUCCESSFULLY")
    dut._log.info("--------------------------------")
