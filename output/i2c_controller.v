module i2c_controller(
    input  wire clk,
    input  wire rst_n,
    input  wire start,
    input  wire stop,
    input  wire [7:0] data_in,
    output reg  scl,
    output reg  sda,
    output reg  busy,
    output reg  done
);

    // States
    parameter IDLE     = 2'b00;
    parameter STARTING = 2'b01;
    parameter TRANSFER = 2'b10;
    parameter STOPPING = 2'b11;

    reg [1:0] state;
    reg [2:0] bit_cnt;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state   <= IDLE;
            scl     <= 1;
            sda     <= 1;
            busy    <= 0;
            done    <= 0;
            bit_cnt <= 0;
        end else begin
            case (state)
                IDLE: begin
                    done <= 0;
                    if (start) begin
                        state <= STARTING;
                        busy  <= 1;
                        sda   <= 0; // start condition: sda low while scl high
                    end
                end

                STARTING: begin
                    scl   <= 0;
                    state <= TRANSFER;
                    bit_cnt <= 7;
                end

                TRANSFER: begin
                    scl <= ~scl;
                    if (scl == 0) begin
                        sda <= data_in[bit_cnt];
                        if (bit_cnt == 0)
                            state <= STOPPING;
                        else
                            bit_cnt <= bit_cnt - 1;
                    end
                end

                STOPPING: begin
                    sda   <= 0;
                    scl   <= 1;
                    sda   <= 1; // stop condition
                    state <= IDLE;
                    busy  <= 0;
                    done  <= 1;
                end
            endcase
        end
    end
endmodule
