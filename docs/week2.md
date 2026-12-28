# Week 2: Synthesis, Place and Route of the 8-bit FIFO

## Results from the gds run

| Item | Value |
|------|-------|
| gds run | https://github.com/Divakar05-12/tt-fifo/actions/runs/50654680905 |
| Jobs passed | gds, precheck, gl_test, viewer |
| Tile size | 1x1 |
| Utilisation | 12.956 % |
| Wire length | 4774 um |
| Total cells (excluding fill and tap) | 216 |
| Fill cells (decap, fill) | 3764 |
| Tap cells | 225 |

### Cell usage by category

| Category | Cells | Count |
|----------|-------|-------|
| Fill | decap, fill | 3764 |
| Tap | tapvpwrvgnd | 225 |
| Misc | dlygate4sd3, conb | 51 |
| Flip flops | dfxtp | 41 |
| Multiplexer | mux4, mux2 | 40 |
| Combo logic | or4b, and4b, and3b, o311a, a21oi, o21a, a31o, a21o, or3b | 22 |
| Buffer | buf, clkbuf | 20 |
| AND | and3, and2 | 13 |
| Clock | clkdlybuf4s25 | 13 |
| Inverter | inv | 5 |
| NOR | nor2 | 5 |
| NAND | nand2, nand2b | 4 |
| OR | or3, or2 | 2 |

The 41 flip-flops hold the FIFO memory bits, pointers and flags. The 40 multiplexers
select which stored word appears on the output. Only about 13 % of the tile is used,
so the design is small compared to the available area.

## Warnings and explanation

| Warning | Explanation |
|---------|-------------|
| UNUSEDSIGNAL: bits of `uio_in[7:2]` are not used (Verilator linter, `src/project.v` line 8) | The FIFO only uses `uio_in[0]` as write enable and `uio_in[1]` as read enable. The other bidirectional pins are required by the Tiny Tapeout pin template but are not needed by this design, so the warning is harmless. |

## Layout screenshots

![Full layout of the tile](layout-full.png)

Full tile. The FIFO logic is the dense cluster in the upper half. The rest is filler
and tap cells.

![Standard cells and power rails](layout-zoom.png)

Zoomed view. The orange rows are standard cells, the thin horizontal blue lines are the
cell power rails (VPWR/VGND on met1), and the thick vertical stripes are the main power
straps on the top metal layers.

![FIFO logic only](layout-fifo.png)

Filler, decap and tap cells hidden, so only the cells that implement the FIFO are
visible, together with their routing.

## Flow explanation

**Synthesis:** My FIFO is written in Verilog, which describes what the circuit should do. Synthesis turns that code into real logic gates and flip-flops from the SKY130 library. In my design it produced 216 cells, including 41 flip-flops that store the data.

**Floorplan:** This step decides the size and shape of the chip area and divides it into rows where cells can sit. It also lays out the power lines (VPWR and VGND) and decides where the input and output pins go.

**Placement:** The tool places every cell into the rows. Cells that connect to each other are put close together so the wires are short. Cells must not overlap. My logic ended up in the upper part of the tile, and only 12.956 % of the area was used.

**Clock-tree synthesis:** The clock signal has to reach all the flip-flops at almost the same time. This step adds clock buffers that spread the clock evenly. The tool also added delay cells such as `hold27` to fix hold-time problems, where data changes too quickly after the clock edge.

**Routing:** After placement the cells are still not connected. Routing draws metal wires and vias on different layers to join the cell pins as in the netlist. My design used about 4774 um of wire in total.

**DRC (Design Rule Check):** The factory can only make shapes that follow certain rules, such as a minimum wire width and a minimum gap between wires. DRC checks the whole layout against these rules. My design passed the checks.

**LVS (Layout vs Schematic):** LVS reads the finished layout, rebuilds the circuit from it, and compares it with the original netlist from synthesis. If they match, the layout is the same circuit I designed.
