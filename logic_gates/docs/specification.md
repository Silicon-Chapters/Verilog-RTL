# Logic Gates — Design Specification

## Objective

Implement seven basic combinational logic operations.

## Interface

| Signal | Direction | Width | Description |
|---|---|---|---|
| a | Input | 1 | First operand |
| b | Input | 1 | Second operand |
| y_and | Output | 1 | AND |
| y_or | Output | 1 | OR |
| y_not | Output | 1 | Inversion of a |
| y_nand | Output | 1 | NAND |
| y_nor | Output | 1 | NOR |
| y_xor | Output | 1 | XOR |
| y_xnor | Output | 1 | XNOR |

## Truth table

| a | b | AND | OR | NOT | NAND | NOR | XOR | XNOR |
|---|---|-----|----|-----|------|-----|-----|------|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |

## Microarchitecture

Pure combinational logic.
No internal state, clocks or resets.

## Verification

Exhaustively check all four binary input combinations.
Compare all seven outputs against the truth table.
Reject unexpected X or Z values.

## Timing

Illustrative virtual-clock constraints are provided.
These are educational timing budgets, not silicon signoff targets.

## Non-applicable checks

Clock-domain crossing, reset-domain crossing and scan
insertion do not apply to this stateless example.

## Future extensions

Additional designs should provide their own specification,
configuration, constraints and verification collateral.
