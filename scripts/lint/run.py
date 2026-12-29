from common.utils import execute


def run(ctx):
    d = ctx.directory("lint")

    execute(
        ["verilator", "--lint-only", "-Wall",
         "--top-module", ctx.top, *ctx.rtl],
        d, "verilator.log"
    )
