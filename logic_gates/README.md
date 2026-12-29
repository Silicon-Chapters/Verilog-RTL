# Logic Gates

Reference design demonstrating the reusable RTL infrastructure.

## Directory contents

- rtl: synthesizable design
- tb: self-checking testbench
- constraints: timing constraints
- config: design configuration
- filelists: source filelists
- docs: design specification

## Execution

Run from the repository root.

    python3 scripts/run.py logic_gates --all

## Outputs

Generated artifacts are stored outside the repository in:

    /workspaces/.vlsi-scratch/runs/logic_gates/

The example has no clock, reset or state elements.
