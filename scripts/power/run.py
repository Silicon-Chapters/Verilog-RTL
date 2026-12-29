from common.utils import execute, NotConfigured
import re


def run(ctx):
    d = ctx.directory("power")

    if not ctx.netlist.is_file():
        raise RuntimeError("Mapped netlist missing")

    if not ctx.sdc.is_file():
        raise NotConfigured("Missing timing constraints")

    lib = ctx.liberty()

    script = f"""
read_liberty {{{lib}}}
read_verilog {{{ctx.netlist}}}
link_design {ctx.top}

read_sdc {{{ctx.sdc}}}

puts "===== VECTORLESS POWER ESTIMATE ====="

report_power

puts "POWER_FLOW_COMPLETE"
exit
"""

    (d / "power.tcl").write_text(script)

    log = execute(
        ["sta", "-no_init", "-exit", "power.tcl"],
        d, "power.rpt"
    )

    text = log.read_text(errors="replace")

    if "POWER_FLOW_COMPLETE" not in text:
        raise RuntimeError("Power analysis did not complete")

    if re.search(r"(?im)^\s*error:", text):
        raise RuntimeError("Power analysis reported errors")

    if "Total" not in text:
        raise RuntimeError("Power summary missing")

    print("  Vectorless power estimate:", log)
    print("  Activity-based signoff has not been performed")
