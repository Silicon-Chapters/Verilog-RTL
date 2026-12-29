`timescale 1ns/1ps
`default_nettype none

module basic_logic_gates_tb;

    // TODO: Declare testbench signals.

    // DUT instantiation

    basic_logic_gates dut (
        // TODO: Connect DUT ports.
    );

    // Waveform generation

    initial begin
        $dumpfile("basic_logic_gates.vcd");
        $dumpvars(0, basic_logic_gates_tb);
    end

    // Stimulus and checking

    initial begin
        // TODO: Add stimulus and self-checking tests.

        #10;
        $fatal(1, "Testbench not implemented");
    end

endmodule

`default_nettype wire
