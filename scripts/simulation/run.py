from common.utils import execute


def run(ctx, stage="simulation", sources=None):
    d = ctx.directory(stage)

    rtl = ctx.rtl if sources is None else sources

    execute(
        ["iverilog", "-g2012", "-Wall",
         "-s", ctx.tb_top,
         "-o", "simulation.vvp",
         *rtl, *ctx.tb],
        d, "compile.log"
    )

    log = execute(
        ["vvp", "simulation.vvp"],
        d, "simulation.log"
    )

    output = log.read_text(errors="replace")

    marker = ctx.cfg.get("simulation_pass_marker", "TEST PASSED")

    if marker not in output:
        raise RuntimeError("Testbench pass marker missing")

    print(output.strip())
