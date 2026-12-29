`timescale 1ns/1ps
`default_nettype none

// ============================================================
// Module      : basic_logic_gates
// Description : These seven gates are the entire vocabulary of
//               digital logic - everything larger is built from
//               them. 
//               The goal here is not complexity, it is to make 
//               the primitive-to-behavior mapping so automatic
//               that we stop thinking about it and can spend 
//               our attention on the harder designs ahead.
// Author      : Anjaneya Medidi
// ============================================================

module basic_logic_gates (
    input wire a,
    input wire b,
    output wire y_and,
    output wire y_or,
    output wire y_not_a,
    output wire y_nor,
    output wire y_nand,
    output wire y_xor,
    output wire y_xnor
);

    and u_and (y_and, a, b);
    or u_or (y_or, a, b);
    not u_not (y_not_a, a);
    nor u_nor (y_nor, a, b);
    nand u_nand (y_nand, a, b);
    xor u_xor (y_xor, a, b);
    xnor u_xnor (y_xnor, a, b);

endmodule

`default_nettype wire
