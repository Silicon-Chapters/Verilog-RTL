from common.utils import execute, NotConfigured


def run(ctx):
    d = ctx.directory("lec")

    if not ctx.generic.is_file():
        raise RuntimeError("Generic netlist missing")

    if ctx.cfg.get("design_type") != "combinational":
        raise NotConfigured(
            "Sequential equivalence requires a separate strategy"
        )

    reads = "\n".join(
        f'read_verilog -sv "{p}"' for p in ctx.rtl
    )

    script = f"""
{reads}
prep -top {ctx.top} -flatten
rename {ctx.top} gold
design -stash reference

read_verilog "{ctx.generic}"
prep -top {ctx.top} -flatten
rename {ctx.top} gate
design -stash implementation

design -copy-from reference gold
design -copy-from implementation gate

equiv_make gold gate equiv
hierarchy -top equiv

equiv_simple
equiv_status -assert
"""

    (d / "lec.ys").write_text(script)

    execute(
        ["yosys", "-s", "lec.ys"],
        d, "equivalence.log"
    )

    print("  RTL versus generic synthesized netlist equivalent")
