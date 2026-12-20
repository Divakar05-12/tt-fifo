
# Week 1 - 8-bit Synchronous FIFO Design

## What I Built

Designed and implemented a 4-depth, 8-bit
synchronous FIFO (First-In First-Out) memory
using Verilog HDL.

The FIFO stores four 8-bit data values and
uses read and write pointers to manage
memory operations.

Implemented synchronous active-low reset,
read enable, write enable, full detection
and empty detection.

## Pin Configuration

### Input Pins

| Pin | Function |
|---|---|
| ui_in[7:0] | 8-bit data input |
| uio_in[0] | Write enable |
| uio_in[1] | Read enable |
| clk | Clock |
| rst_n | Active-low reset |
| ena | Design enable |

### Output Pins

| Pin | Function |
|---|---|
| uo_out[7:0] | 8-bit data output |
| uio_out[2] | FIFO full flag |
| uio_out[3] | FIFO empty flag |
| uio_out[4] | FIFO count bit 0 |
| uio_out[5] | FIFO count bit 1 |

## How to Run

The project uses the Tiny Tapeout Verilog
template and GitHub Actions workflow.

The RTL design is simulated using Cocotb
and implemented using the SKY130 RTL-to-GDS
flow.

## Verification and Testing

Created a Cocotb testbench to verify the
following operations:

1. Synchronous active-low reset.
2. FIFO empty condition after reset.
3. Writing four 8-bit data values.
4. FIFO full condition after four writes.
5. Overflow protection.
6. Correct FIFO read sequence.
7. FIFO empty condition after reading all data.
8. Underflow protection.

### Expected Test Results

| Test | Expected Result |
|---|---|
| Reset | PASS |
| Empty detection | PASS |
| Write operation | PASS |
| Full detection | PASS |
| Overflow protection | PASS |
| FIFO data ordering | PASS |
| Underflow protection | PASS |

## Tools Used

- Verilog HDL
- Cocotb
- GitHub
- GitHub Actions
- Tiny Tapeout
- SKY130 PDK

## What I Learned

- FIFO architecture and memory organization.
- Read and write pointer operations.
- Circular pointer implementation.
- Full and empty condition detection.
- Synchronous reset implementation.
- RTL verification using Cocotb.
- RTL-to-GDS design flow.
