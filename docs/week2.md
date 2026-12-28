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

**Synthesis:** *(write in your own words)* The Verilog in `src/project.v` is converted
into a netlist of SKY130 standard cells such as flip-flops, muxes and logic gates.

**Floorplan:** *(write in your own words)* The tile area, rows for the cells, power
straps and pin positions are defined.

**Placement:** *(write in your own words)* Cells are positioned in the rows so connected
cells are close together and nothing overlaps.

**Clock-tree synthesis:** *(write in your own words)* Clock buffers are added so the
clock reaches all 41 flip-flops at nearly the same time. Delay cells (for example
`hold27`) were also inserted to fix hold-time violations.

**Routing:** *(write in your own words)* The cell pins are connected with metal wires on
several layers and vias.

**DRC:** *(write in your own words)* Checks the finished layout against the foundry
manufacturing rules (minimum width and spacing).

**LVS:** *(write in your own words)* Compares the netlist extracted from the layout with
the synthesised netlist to prove both describe the same circuit.
