
`default_nettype none

module tt_um_divakar05_12_fifo (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,

    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,

    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    // FIFO memory: 4 locations, 8 bits each
    reg [7:0] mem [0:3];

    // Read and write pointers
    reg [1:0] wr_ptr;
    reg [1:0] rd_ptr;

    // FIFO occupancy counter
    reg [2:0] count;

    // Control inputs
    wire wr_en = uio_in[0];
    wire rd_en = uio_in[1];

    // FIFO status
    wire full  = (count == 3'd4);
    wire empty = (count == 3'd0);

    // Read and write conditions
    wire write_ok = ena && wr_en && (!full || (rd_en && !empty));
    wire read_ok  = ena && rd_en && !empty;

    // FIFO sequential operation
    always @(posedge clk) begin
        if (!rst_n) begin
            wr_ptr <= 2'd0;
            rd_ptr <= 2'd0;
            count  <= 3'd0;
        end
        else begin

            // Write operation
            if (write_ok) begin
                mem[wr_ptr] <= ui_in;
                wr_ptr <= wr_ptr + 2'd1;
            end

            // Read operation
            if (read_ok) begin
                rd_ptr <= rd_ptr + 2'd1;
            end

            // Update FIFO count
            case ({write_ok, read_ok})
                2'b10: count <= count + 1'b1;
                2'b01: count <= count - 1'b1;
                default: count <= count;
            endcase
        end
    end

    // FIFO DATA OUTPUT
    assign uo_out = empty ? 8'b00000000 : mem[rd_ptr];

    // Status outputs
    assign uio_out = {
        2'b00,
        count[1:0],
        empty,
        full,
        2'b00
    };

    // uio[2:5] are outputs
    assign uio_oe = 8'b00111100;

endmodule

`default_nettype wire
