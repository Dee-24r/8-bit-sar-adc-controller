module sar_controller(
    input wire clk,
    input wire rst_n,
    input wire start,
    input wire cmp_in,

    output reg[7:0] dac_code,
    output reg done
    );

    localparam [1:0]    IDLE = 2'b00,
                        LOAD = 2'b01,
                        SETTLE = 2'b10,
                        DECIDE = 2'b11;

    reg [1:0] state;
    reg [2:0] bit_index;

    always @(posedge clk) begin
        
        if (!rst_n) begin
            dac_code <= 8'd0;
            bit_index <= 3'd7;
            state <= IDLE;
            done <= 1'b0;
        end

        else begin

            done <= 1'b0;

            case(state)
                IDLE: begin
                    if (start) begin
                        dac_code <= 8'd0;
                        bit_index <= 3'd7;
                        state <= LOAD;
                    end
                end

                LOAD: begin
                    dac_code[bit_index] <= 1'b1;
                    state <= SETTLE;
                end

                SETTLE: begin
                    state <= DECIDE;
                end

                DECIDE: begin
                    if(!cmp_in)
                        dac_code[bit_index] <= 1'b0;
                    

                    if (bit_index == 3'd0) begin
                        done <= 1'b1;
                        state <= IDLE;
                    end

                    else begin
                        bit_index <= bit_index - 3'd1;
                        state <= LOAD;
                    end

                end
            endcase
        end

    end

endmodule