`timescale 1ns/1ps
`default_nettype none

/*
* Testbench Strategy:
    * 1) Exhaustive testing: Two one-bit inputs have only four combinations (00,
    * 01, 10, 11), so we can test every possible case - no sampling, no gaps.
    * 2) Expected-result calculation: For each vector the testbench recomputes
    * the expected value of every output in software, then compares. The
    * design under test never gets to define its own correct answer.
    * 3) Self-checking vs waveform-only: Eyeballing a waveform does not scale
    * and is error-prone. Automated comparisons give a definitive pass/fail
    * you can trust and re-run.
    * 4) Error counting: The bench counts tests, checks and errors, then
    * prints ALL TESTS PASSED only when errors is exactly zero.
    * 5) Avoid sampling race: The bench applies inputs, waits one time step
    * (#1) for the combinational logic to settle, and only then samples the
    * outputs. Checking on the same instant you drive inputs is a classic race
    * that reads stale values.
*/

module basic_logic_gates_tb;

// Exhaustive, self-checking testbench for basic_logic_gates.
// - drives all four input combinations (00, 01, 10, 11)
// - computes the expected value of every output
// - compares with case-equality (===) so x/z can never pass silently
// - counts tests/checks/errors and prints one final verdict
// - dumps a VCD waveform

    // Stimulus is driven procedurally -> reg.
    // DUT outputs are observed -> wire.
    reg a, b;
    wire y_and, y_or, y_not_a, y_nand, y_nor, y_xor, y_xnor;

    // Book-keeping.
    integer tests = 0;
    integer checks = 0;
    integer errors = 0;
    integer xz_checks = 0;

    // Device under test.
    basic_logic_gates u_dut (
        .a(a), .b(b),
        .y_and(y_and), .y_or(y_or),
        .y_not_a(y_not_a),
        .y_nand(y_nand), .y_nor(y_nor),
        .y_xor(y_xor), .y_xnor(y_xnor)
    );

    // Recomputed expected values.
    reg exp_and, exp_or, exp_not_a, exp_nand, exp_nor, exp_xor, exp_xnor;

    // One self-checking comparison. Case-equality (===) treats x/z as real
    // mismatches.
    task check;
        input [8*8-1:0] name; // up to 8-character signal name
        input actual;
        input expected;
        begin
            checks = checks + 1;
            if (actual === expected) begin
                $display("PASS %-8s = %b", name, actual);
            end
            else begin
                errors = errors + 1;
                $display("FAIL %-8s = %b (expected %b)", name, actual, expected);
            end
        end
    endtask

    // Apply one vector, compute expected, let logic settle, then check
    // outputs.
    task apply_and_check;
        input aa, bb;
        begin
            a = aa;
            b = bb;
            #1; // shift before sampling (avoids race on checks)
            tests = tests + 1;
            exp_and = (aa & bb);
            exp_or = (aa | bb);
            exp_not_a = ~(aa);
            exp_nand = ~(aa & bb);
            exp_nor = ~(aa | bb);
            exp_xor = (aa ^ bb);
            exp_xnor = ~(aa ^ bb);
            $display("[T%0d] a = %b, b = %b", tests, a, b);
            check("y_and", y_and, exp_and);
            check("y_or", y_or, exp_or);
            check("y_not_a", y_not_a, exp_not_a);
            check("y_nand", y_nand, exp_nand);
            check("y_nor", y_nor, exp_nor);
            check("y_xor", y_xor, exp_xor);
            check("y_xnor", y_xnor, exp_xnor);
        end
    endtask

    // Same comparison as check, counted separately, for x/z inputs. The
    // expected values are given explicitly because they come from the gate
    // truth tables, not from arithmetic.
    task xz_check;
        input [8*8-1:0] name;
        input actual;
        input expected;
        begin
            xz_checks = xz_checks + 1;
            if (actual === expected) begin
                $display("PASS %-8s = %b", name, actual);
            end
            else begin
                errors = errors + 1;
                $display("FAIL %-8s = %b (expected %b)", name, actual, expected);
            end
        end
    endtask

    // The caller drives a and b and waits #1 first, so this task only reads
    // them.
    task xz_expect;
        input e_and, e_or, e_not_a, e_nand, e_nor, e_xor, e_xnor;
        begin
            $display("[XZ] a = %b, b = %b", a, b);
            xz_check("y_and", y_and, e_and);
            xz_check("y_or", y_or, e_or);
            xz_check("y_not_a", y_not_a, e_not_a);
            xz_check("y_nand", y_nand, e_nand);
            xz_check("y_nor", y_nor, e_nor);
            xz_check("y_xor", y_xor, e_xor);
            xz_check("y_xnor", y_xnor, e_xnor);
        end
    endtask

    initial begin
        $dumpfile("basic_logic_gates.vcd");
        $dumpvars(0, basic_logic_gates_tb);

        // Four normal binary tests
        // Truth-table verification
        $display("========== TRUTH-TABLE VERIFICATION START ==========");
        apply_and_check(1'b0, 1'b0);
        apply_and_check(1'b0, 1'b1);
        apply_and_check(1'b1, 1'b0);
        apply_and_check(1'b1, 1'b1);
        $display("========== TRUTH-TABLE VERIFICATION END ==========\n");

        // Four state checks
        $display("========== FOUR STATE CHECKS START ==========");
        a = 1'bx;
        b = 1'b1;
        #1;
        xz_expect(1'bx, 1'b1, 1'bx, 1'bx, 1'b0, 1'bx, 1'bx);

        a = 1'bz;
        b = 1'b0;
        #1;
        xz_expect(1'b0, 1'bx, 1'bx, 1'b1, 1'bx, 1'bx, 1'bx);
        $display("========== FOUR STATE CHECKS END ==========\n");

        // Summary
        $display("========== BOOK-KEEPER'S SUMMARY START ==========");
        $display("Tests run     : %0d", tests);
        $display("Checks run    : %0d", checks);
        $display("X/Z checks    : %0d", xz_checks);
        $display("Errors found  : %0d", errors);
        $display("========== BOOK-KEEPER'S SUMMARY END ==========\n");

        if (errors == 0)
        begin
            $display("=======================================================");
            $display("STATUS OF THE TEST: PASS");
            $display("=======================================================");
        end
        else begin
            $display("=======================================================");
            $display("STATUS OF THE TEST: FAIL");
            $display("=======================================================");
        end

        $finish;
    end

endmodule

`default_nettype wire
