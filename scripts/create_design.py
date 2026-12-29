#!/usr/bin/env python3

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("x") as f:
        f.write(content.strip() + "\n")

    print(f"  CREATED  {path.relative_to(ROOT)}")


def main():

    parser = argparse.ArgumentParser(
        description="Create a new RTL design workspace"
    )

    parser.add_argument(
        "design",
        help="Design path, e.g. practice/fifo"
    )

    language = parser.add_mutually_exclusive_group()

    language.add_argument(
        "--sv",
        action="store_true",
        help="SystemVerilog"
    )

    language.add_argument(
        "--verilog",
        action="store_true",
        help="Verilog (default)"
    )

    design_type = parser.add_mutually_exclusive_group()

    design_type.add_argument(
        "--sequential",
        action="store_true",
        help="Clocked sequential design"
    )

    design_type.add_argument(
        "--combinational",
        action="store_true",
        help="Combinational design (default)"
    )

    args = parser.parse_args()

    relative = Path(args.design)

    if relative.is_absolute() or ".." in relative.parts:
        parser.error("Use a relative path inside the repository")

    if not relative.parts:
        parser.error("Invalid design path")

    if relative.parts[0] == "scripts":
        parser.error("Cannot create designs inside scripts/")

    for part in relative.parts:
        if not re.fullmatch(r"[A-Za-z0-9_]+", part):
            parser.error(f"Invalid directory name: {part}")

    name = relative.name

    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
        parser.error("Invalid RTL module name")

    base = ROOT / relative

    current = ROOT

    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            parser.error(f"Symlink not permitted: {current}")

    if base.exists():
        parser.error(f"Design already exists: {base}")

    ext = "sv" if args.sv else "v"

    lang = "SystemVerilog" if args.sv else "Verilog"

    dtype = (
        "sequential"
        if args.sequential
        else "combinational"
    )

    signal = "logic" if args.sv else "reg"

    print("=" * 60)
    print("             NEW DESIGN CREATION")
    print("=" * 60)
    print("Design   :", name)
    print("Path     :", relative)
    print("Language :", lang)
    print("Type     :", dtype)
    print("=" * 60)

    base.mkdir(parents=True, exist_ok=False)

    folders = [
        "rtl",
        "tb",
        "constraints",
        "config",
        "filelists",
        "docs"
    ]

    for folder in folders:
        (base / folder).mkdir()

    if args.sequential:

        ports = """    input  wire clk,
    input  wire rst_n"""

        tb_signals = f"""    {signal} clk;
    {signal} rst_n;"""

        connections = """        .clk   (clk),
        .rst_n (rst_n)"""

        stimulus = """    initial clk = 0;
    always #5 clk = ~clk;

    initial begin
        rst_n = 0;
        repeat (2) @(negedge clk);
        rst_n = 1;

        // TODO: Add stimulus and self-checking tests.

        repeat (10) @(posedge clk);
        $fatal(1, "Testbench not implemented");
    end"""

        clock_config = "[clk]"
        reset_config = "[rst_n]"

        sdc = """# Example 100 MHz clock
create_clock -name clk -period 10.0 [get_ports clk]

# TODO: Define input and output delays.
# TODO: Define reset timing requirements.
# TODO: Define clock uncertainty and loads."""

    else:

        ports = "    // TODO: Define input and output ports."

        tb_signals = "    // TODO: Declare testbench signals."

        connections = "        // TODO: Connect DUT ports."

        stimulus = """    initial begin
        // TODO: Add stimulus and self-checking tests.

        #10;
        $fatal(1, "Testbench not implemented");
    end"""

        clock_config = "[]"
        reset_config = "[]"

        sdc = """# Example virtual timing clock
create_clock -name virtual_clk -period 10.0

# TODO: Customize timing budgets.

set_input_delay -clock virtual_clk -max 1.0 [all_inputs]
set_input_delay -clock virtual_clk -min 0.0 [all_inputs]

set_output_delay -clock virtual_clk -max 1.0 [all_outputs]
set_output_delay -clock virtual_clk -min 0.0 [all_outputs]

set_input_transition 0.05 [all_inputs]
set_load 0.01 [all_outputs]"""

    rtl = f"""`timescale 1ns/1ps
`default_nettype none

// ============================================================
// Module      : {name}
// Description :
// ============================================================

module {name} (
{ports}
);

    // ========================================================
    // Parameters
    // ========================================================

    // ========================================================
    // Internal signals
    // ========================================================

    // ========================================================
    // Design implementation
    // ========================================================

    // TODO: Implement RTL.

endmodule

`default_nettype wire
"""

    tb = f"""`timescale 1ns/1ps
`default_nettype none

module {name}_tb;

{tb_signals}

    // DUT instantiation

    {name} dut (
{connections}
    );

    // Waveform generation

    initial begin
        $dumpfile("{name}.vcd");
        $dumpvars(0, {name}_tb);
    end

    // Stimulus and checking

{stimulus}

endmodule

`default_nettype wire
"""

    config = f"""design: {name}
top: {name}
tb_top: {name}_tb

language: {lang}
design_type: {dtype}

rtl_filelist: filelists/rtl.f
tb_filelist: filelists/tb.f

technology: nangate45
constraints: constraints/{name}.sdc

simulation_pass_marker: TEST PASSED

clocks: {clock_config}
resets: {reset_config}

checks:
  lint: true
  simulation: true
  regression: true
  synthesis: true
  sta: true
  lec: {str(not args.sequential).lower()}
  formal: false
  cdc: false
  rdc: false
  gls: true
  dft: false
  atpg: false
  low_power: false
  power: true
  physical_design: false

flows: {{}}
"""

    specification = f"""# {name} — Design Specification

## 1. Objective

## 2. Functional requirements

## 3. Block diagram

## 4. Microarchitecture

## 5. Interface description

| Signal | Direction | Width | Description |
|--------|-----------|-------|-------------|

## 6. Parameters

## 7. Clock and reset architecture

## 8. Functional behavior

## 9. Timing requirements

## 10. Corner cases

## 11. Error handling

## 12. Verification strategy

## 13. Design quality checks

## 14. Limitations

## 15. Revision history
"""

    readme = f"""# {name}

- Language: {lang}
- Design type: {dtype}
- Top module: {name}
- Testbench: {name}_tb

## Execution

Run from repository root.

    python3 scripts/run.py {relative} --lint
    python3 scripts/run.py {relative} --sim
    python3 scripts/run.py {relative} --synth
    python3 scripts/run.py {relative} --all

## Generated artifacts

    /workspaces/.vlsi-scratch/runs/{relative}/

## Status

RTL and testbench implementation pending.
"""

    write(base / "rtl" / f"{name}.{ext}", rtl)

    write(base / "tb" / f"{name}_tb.{ext}", tb)

    write(
        base / "constraints" / f"{name}.sdc",
        sdc
    )

    write(base / "config/design.yaml", config)

    write(
        base / "filelists/rtl.f",
        f"rtl/{name}.{ext}"
    )

    write(
        base / "filelists/tb.f",
        f"tb/{name}_tb.{ext}"
    )

    write(
        base / "docs/specification.md",
        specification
    )

    write(base / "README.md", readme)

    print("=" * 60)
    print("DESIGN STRUCTURE CREATED SUCCESSFULLY")
    print("=" * 60)

    print("\nRTL:")
    print(f"  {relative}/rtl/{name}.{ext}")

    print("\nTestbench:")
    print(f"  {relative}/tb/{name}_tb.{ext}")

    print("\nNext: Implement the RTL and testbench.")


if __name__ == "__main__":
    main()
