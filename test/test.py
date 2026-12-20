import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer

CLK_PERIOD_NS = 100   # slow clock so gate-level delays (#1 per cell) fully settle
SETTLE_NS = 20        # wait after each edge before sampling or changing inputs


async def clock_cycle(dut):
    """Wait for a rising edge, then let the gate-level netlist settle."""
    await RisingEdge(dut.clk)
    await Timer(SETTLE_NS, unit="ns")


def get_status(dut):
    """Read FIFO status safely."""
    value = dut.uio_out.value

    assert value.is_resolvable, (
        f"Unknown FIFO status: {value}"
    )

    return int(value)


def get_output(dut):
    """Read FIFO data output safely."""
    value = dut.uo_out.value

    assert value.is_resolvable, (
        f"Unknown FIFO output: {value}"
    )

    return int(value)


@cocotb.test()
async def test_fifo(dut):

    dut._log.info("Starting 8-bit FIFO verification")

    # ------------------------------------------------
    # 1. Initialize all inputs
    # ------------------------------------------------

    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    cocotb.start_soon(
        Clock(dut.clk, CLK_PERIOD_NS, unit="ns").start()
    )

    # ------------------------------------------------
    # 2. Apply reset (several cycles so every flop is reset)
    # ------------------------------------------------

    for _ in range(5):
        await clock_cycle(dut)

    dut.rst_n.value = 1

    await clock_cycle(dut)
    await clock_cycle(dut)

    status = get_status(dut)

    assert (status & 0x08) != 0, (
        f"FIFO should be EMPTY after reset. "
        f"Status={status:08b}"
    )

    dut._log.info("PASS: Reset and empty condition")

    # ------------------------------------------------
    # 3. Write four data values
    # ------------------------------------------------

    data_values = [10, 20, 30, 40]

    for index, data in enumerate(data_values):

        # Apply data and write enable well before the next clock edge
        dut.ui_in.value = data
        dut.uio_in.value = 0b01

        # Perform write operation
        await clock_cycle(dut)

        status = get_status(dut)

        count_bits = (status >> 4) & 0b11
        full_flag = (status >> 2) & 1
        empty_flag = (status >> 3) & 1

        dut._log.info(
            f"Write {index + 1}: "
            f"Data={data}, "
            f"Status={status:08b}, "
            f"Count bits={count_bits}, "
            f"Full={full_flag}, "
            f"Empty={empty_flag}"
        )

    # Disable writing
    dut.uio_in.value = 0

    # ------------------------------------------------
    # 4. Check FIFO full condition
    # ------------------------------------------------

    status = get_status(dut)

    assert (status & 0x04) != 0, (
        f"FIFO should be FULL. Status={status:08b}"
    )

    dut._log.info("PASS: FIFO full condition")

    # ------------------------------------------------
    # 5. Test overflow protection
    # ------------------------------------------------

    dut.ui_in.value = 99
    dut.uio_in.value = 0b01

    await clock_cycle(dut)

    dut.uio_in.value = 0

    status = get_status(dut)

    assert (status & 0x04) != 0, (
        f"FIFO full flag lost after overflow attempt. "
        f"Status={status:08b}"
    )

    dut._log.info("PASS: Overflow protection")

    # ------------------------------------------------
    # 6. Read and verify FIFO data
    # ------------------------------------------------

    for expected_data in data_values:

        # Check current output before reading
        actual_data = get_output(dut)

        dut._log.info(
            f"Reading: Expected={expected_data}, "
            f"Actual={actual_data}"
        )

        assert actual_data == expected_data, (
            f"Data mismatch! Expected={expected_data}, "
            f"Received={actual_data}"
        )

        # Enable read
        dut.uio_in.value = 0b10

        await clock_cycle(dut)

    # Disable reading
    dut.uio_in.value = 0

    dut._log.info("PASS: FIFO data ordering")

    # ------------------------------------------------
    # 7. Check FIFO empty condition
    # ------------------------------------------------

    status = get_status(dut)

    assert (status & 0x08) != 0, (
        f"FIFO should be EMPTY after reading all data. "
        f"Status={status:08b}"
    )

    dut._log.info("PASS: FIFO empty condition")

    # ------------------------------------------------
    # 8. Test underflow protection
    # ------------------------------------------------

    dut.uio_in.value = 0b10

    await clock_cycle(dut)

    dut.uio_in.value = 0

    status = get_status(dut)

    assert (status & 0x08) != 0, (
        f"FIFO should remain EMPTY after invalid read. "
        f"Status={status:08b}"
    )

    dut._log.info("PASS: Underflow protection")

    # ------------------------------------------------
    # 9. Final result
    # ------------------------------------------------

    dut._log.info("--------------------------------")
    dut._log.info("ALL FIFO TESTS PASSED SUCCESSFULLY")
    dut._log.info("--------------------------------")
