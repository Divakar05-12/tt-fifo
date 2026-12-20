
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

    // 4 x 8-bit FIFO memory
    reg [7:0] mem [0:3];

    // Read and write pointers
    reg [1:0] wr_ptr;
    reg [1:0] rd_ptr;

    // Number of stored data words: 0 to 4
    reg [2:0] count;

    // Control inputs
    wire wr_en = uio_in[0];
    wire rd_en = uio_in[1];

    // FIFO status
    wire full  = (count == 3'd4);
    wire empty = (count == 3'd0);

    // Allow simultaneous read/write when FIFO is full
    wire read_ok  = ena && rd_en && !empty;
    wire write_ok = ena && wr_en && (!full || read_ok);

    // FIFO operation
    always @(posedge clk) begin

        if (!rst_n) begin
            wr_ptr <= 2'd0;
            rd_ptr <= 2'd0;
            count  <= 3'd0;
        end

        else begin

            // Write data
            if (write_ok) begin
                mem[wr_ptr] <= ui_in;
                wr_ptr <= wr_ptr + 2'd1;
            end

            // Read data pointer
            if (read_ok) begin
                rd_ptr <= rd_ptr + 2'd1;
            end

            // Occupancy counter
            case ({write_ok, read_ok})

                2'b10:
                    count <= count + 3'd1;

                2'b01:
                    count <= count - 3'd1;

                default:
                    count <= count;

            endcase
        end
    end

    // FIFO data output
    assign uo_out = empty ? 8'h00 : mem[rd_ptr];

    // Status output mapping:
    // uio_out[2]   = FULL
    // uio_out[3]   = EMPTY
    // uio_out[5:4] = COUNT[1:0]

    assign uio_out = {
        2'b00,
        count[1:0],
        empty,
        full,
        2'b00
    };

    // uio[2:5] are output pins
    assign uio_oe = 8'b00111100;

endmodule

`default_nettype wire

