from common.utils import execute, NotConfigured


def run(ctx):
    d = ctx.directory("formal")

    config = ctx.cfg.get("formal_config")

    if not config:
        raise NotConfigured(
            "Provide formal_config and design-specific properties"
        )

    sby = ctx.resolve(config)

    if not sby.is_file():
        raise NotConfigured(f"Missing formal configuration: {sby}")

    execute(
        ["sby", "-d", str(d / "proof"), str(sby)],
        d, "formal.log"
    )

    print("  Formal proof completed")
