from simulation.run import run as simulate


def run(ctx):
    if not ctx.generic.is_file():
        raise RuntimeError("Generic synthesized netlist missing")

    print("  Generic zero-delay gate-level simulation")

    simulate(
        ctx,
        stage="gls",
        sources=[str(ctx.generic)]
    )
