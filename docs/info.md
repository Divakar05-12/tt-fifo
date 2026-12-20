
# 8-bit Synchronous FIFO

## How it works

This project implements a 4-depth, 8-bit synchronous FIFO
(First-In First-Out) memory using Verilog HDL.

The FIFO stores four 8-bit data values.

It uses:
- 8-bit data input and output.
- Read and write enable signals.
- Read and write pointers.
- Synchronous active-low reset.
- Full and empty status flags.

Data is written into the FIFO using the write enable
signal and read using the read enable signal.

The first data written is the first data read.

The FIFO uses circular pointers to access memory
locations continuously.

## How to test

The design is verified using Cocotb testbench.

The testbench checks:

1. FIFO reset operation.
2. Empty condition after reset.
3. Writing four data values.
4. Full condition after four writes.
5. Correct FIFO read sequence.
6. Empty condition after reading all data.
7. Underflow protection.

The simulation is automatically executed using
GitHub Actions.

## External hardware

No external hardware is required.

The design is implemented and tested using the
Tiny Tapeout SKY130 RTL-to-GDS flow.
