from common.external import external_flow


def run(ctx):
    external_flow(ctx, "low_power", "openroad")
