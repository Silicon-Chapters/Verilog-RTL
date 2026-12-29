from common.utils import execute, NotConfigured
import sys


def external_flow(ctx, stage, engine):
    d = ctx.directory(stage)

    flows = ctx.cfg.get("flows", {})
    settings = flows.get(stage, {})

    script = settings.get("script")
    marker = settings.get("pass_marker")

    if not script:
        raise NotConfigured(
            f"Specify flows.{stage}.script in design.yaml"
        )

    if not marker:
        raise NotConfigured(
            f"Specify flows.{stage}.pass_marker in design.yaml"
        )

    source = ctx.resolve(script)

    if not source.is_file():
        raise NotConfigured(f"Missing flow script: {source}")

    if engine == "python":
        command = [
            sys.executable,
            str(source),
            "--design-dir", str(ctx.base),
            "--output-dir", str(d)
        ]

    elif engine == "openroad":
        command = [
            "openroad", "-no_init", "-exit", str(source)
        ]

    else:
        raise ValueError(f"Unknown engine: {engine}")

    log = execute(command, d, f"{stage}.log")
    text = log.read_text(errors="replace")

    if marker not in text:
        raise RuntimeError(f"{stage}: completion marker missing")

    print("  Report:", log)
