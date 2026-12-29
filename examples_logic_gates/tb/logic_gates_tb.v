`timescale 1ns/1ps
`default_nettype none

module logic_gates_tb;

    reg a;
    reg b;

    wire y_and;
    wire y_or;
    wire y_not;
    wire y_nand;
    wire y_nor;
    wire y_xor;
    wire y_xnor;

    wire [6:0] actual;

    integer errors;

    logic_gates dut (
        .a      (a),
        .b      (b),
        .y_and  (y_and),
        .y_or   (y_or),
        .y_not  (y_not),
        .y_nand (y_nand),
        .y_nor  (y_nor),
        .y_xor  (y_xor),
        .y_xnor (y_xnor)
    );

    assign actual = {
        y_and, y_or, y_not, y_nand,
        y_nor, y_xor, y_xnor
    };

    task check;
        input [1:0] stimulus;
        input [6:0] expected;
        begin
            {a,b} = stimulus;
            #10;

            if (actual !== expected) begin
                errors = errors + 1;
                $display("FAIL input=%b expected=%b actual=%b",
                         stimulus, expected, actual);
            end
            else begin
                $display("PASS input=%b output=%b",
                         stimulus, actual);
            end
        end
    endtask

    initial begin
        $dumpfile("logic_gates.vcd");
        $dumpvars(0, logic_gates_tb);

        errors = 0;

        check(2'b00, 7'b0011101);
        check(2'b01, 7'b0111010);
        check(2'b10, 7'b0101010);
        check(2'b11, 7'b1100001);

        if (errors != 0)
            $fatal(1, "TEST FAILED errors=%0d", errors);

        $display("TEST PASSED");
        $finish;
    end

endmodule

`default_nettype wire
