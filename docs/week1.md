
# Week 1 - 8-bit Synchronous FIFO Design

## What I Built

Designed a 4-depth, 8-bit synchronous FIFO
using Verilog for the Tiny Tapeout SKY130 flow.

Implemented memory storage, read and write
pointers, FIFO status detection and reset logic.

## Pin Configuration

| Pin | Function |
|---|---|
| ui_in[7:0] | Data input |
| uo_out[7:0] | Data output |
| uio_in[0] | Write enable |
| uio_in[1] | Read enable |
| uio_out[0] | Full flag |
| uio_out[1] | Empty flag |
| uio_out[3:2] | Occupancy count |
| clk | Clock |
| rst_n | Active-low reset |

## Verification

Created a Cocotb testbench to verify:

1. Synchronous reset operation.
2. FIFO empty condition.
3. Four consecutive write operations.
4. FIFO full condition.
5. Correct FIFO data ordering.
6. Empty condition after reading all data.
7. Underflow protection.

## Tools Used

- Verilog HDL
- Cocotb
- Icarus Verilog
- GitHub Actions
- Tiny Tapeout
- SKY130 PDK

## Learning Outcomes

Learned FIFO architecture, circular pointers,
memory control, status flags and RTL verification.
