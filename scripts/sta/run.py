from common.utils import execute, NotConfigured
import re


def run(ctx):
    d = ctx.directory("sta")

    if not ctx.netlist.is_file():
        raise RuntimeError("Synthesis netlist missing")

    if not ctx.sdc.is_file():
        raise NotConfigured("SDC file is missing")

    lib = ctx.liberty()

    script = f"""
read_liberty {{{lib}}}
read_verilog {{{ctx.netlist}}}
link_design {ctx.top}
read_sdc {{{ctx.sdc}}}

check_setup

puts "===== SETUP TIMING ====="
report_checks -path_delay max -digits 4

puts "===== HOLD TIMING ====="
report_checks -path_delay min -digits 4

puts "===== WORST SLACK ====="
report_worst_slack -max
report_worst_slack -min

puts "===== TOTAL NEGATIVE SLACK ====="
report_tns

puts "STA_FLOW_COMPLETE"
exit
"""

    (d / "sta.tcl").write_text(script)

    log = execute(
        ["sta", "-no_init", "-exit", "sta.tcl"],
        d, "timing.rpt"
    )

    text = log.read_text(errors="replace")

    if "STA_FLOW_COMPLETE" not in text:
        raise RuntimeError("STA did not complete")

    if re.search(r"(?im)^\s*error:", text):
        raise RuntimeError("OpenSTA reported errors")

    if "No paths found" in text:
        raise RuntimeError("No timing paths found")

    if "Startpoint:" not in text:
        raise RuntimeError("No timing paths reported")

    if "VIOLATED" in text:
        raise RuntimeError("Timing violations detected")

    print("  Timing report:", log)
