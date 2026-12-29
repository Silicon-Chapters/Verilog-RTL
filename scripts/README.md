# Shared RTL execution infrastructure

All reusable flow implementations belong here.

## Supported execution stages

- simulation
- regression
- lint
- synthesis
- sta
- lec
- formal
- gls
- power
- cdc
- rdc
- dft
- atpg
- low_power
- physical_design

## External flow integration

CDC, RDC, DFT, ATPG, low-power and physical-design stages
require configured flow scripts and completion markers.

Example configuration:

    flows:
      cdc:
        script: config/cdc_check.py
        pass_marker: CDC_CHECK_COMPLETE

Python adapters receive:

    --design-dir <design directory>
    --output-dir <stage output directory>

OpenROAD adapters execute the configured Tcl file from
the corresponding external scratch directory.

External scripts must validate results and return a
nonzero exit status on failure. A completion marker alone
is not proof of design correctness.

## Limitations

LEC currently compares combinational RTL against the
generic synthesized netlist.

GLS currently performs generic zero-delay simulation.
It does not include mapped cell models or SDF annotation.

Power analysis is vectorless.

These scripts are for engineering practice and preliminary
checks, not commercial signoff.
