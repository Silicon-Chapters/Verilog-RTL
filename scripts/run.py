#!/usr/bin/env python3

import sys
sys.dont_write_bytecode = True

import argparse
import importlib
import json
import time
from common.utils import Context, NotConfigured

STAGES = [
    "lint",
    "simulation",
    "regression",
    "cdc",
    "rdc",
    "synthesis",
    "sta",
    "lec",
    "formal",
    "gls",
    "dft",
    "atpg",
    "low_power",
    "power",
    "physical_design"
]

DEPENDENCIES = {
    "sta": ["synthesis"],
    "lec": ["synthesis"],
    "gls": ["synthesis"],
    "power": ["synthesis"],
    "dft": ["synthesis"],
    "atpg": ["dft"],
    "physical_design": ["synthesis"]
}

ALIASES = {
    "simulation": "--sim",
    "regression": "--regress",
    "synthesis": "--synth",
    "low_power": "--upf",
    "physical_design": "--pnr"
}


def main():
    parser = argparse.ArgumentParser(
        description="Reusable RTL execution framework"
    )

    parser.add_argument("design")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--list", action="store_true")

    for stage in STAGES:
        flags = ["--" + stage.replace("_", "-")]

        if stage in ALIASES:
            flags.append(ALIASES[stage])

        parser.add_argument(
            *flags,
            dest=stage,
            action="store_true"
        )

    args = parser.parse_args()

    if args.list:
        for stage in STAGES:
            print(stage)
        return 0

    requested = {
        stage for stage in STAGES
        if getattr(args, stage)
    }

    if args.all:
        requested = set(STAGES)

    if not requested:
        parser.error("Select --all or an individual check")

    ctx = Context(args.design)

    enabled = ctx.cfg.get("checks", {})

    selected = set(requested)

    def add_dependencies(stage):
        for dep in DEPENDENCIES.get(stage, []):
            if dep not in selected:
                selected.add(dep)
                add_dependencies(dep)

    for stage in requested:
        if enabled.get(stage, False):
            add_dependencies(stage)

    print("=" * 60)
    print("DESIGN     :", ctx.design)
    print("TOP        :", ctx.top)
    print("OUTPUT     :", ctx.out)
    print("=" * 60)

    results = {}
    started = time.monotonic()

    for stage in STAGES:
        if stage not in selected:
            continue

        print(f"\n===== {stage.upper()} =====")

        status = "UNKNOWN"
        message = ""
        start = time.monotonic()

        if not enabled.get(stage, False):
            status = "SKIPPED"
            message = "Disabled in design configuration"

        else:
            failed_dependencies = [
                dep for dep in DEPENDENCIES.get(stage, [])
                if results.get(dep, {}).get("status") != "PASS"
            ]

            if failed_dependencies:
                status = "BLOCKED"
                message = "Dependency unavailable: " + ", ".join(
                    failed_dependencies
                )

            else:
                try:
                    module = importlib.import_module(
                        f"{stage}.run"
                    )

                    module.run(ctx)
                    status = "PASS"

                except NotConfigured as error:
                    status = "NOT CONFIGURED"
                    message = str(error)

                except Exception as error:
                    status = "FAIL"
                    message = str(error)

        elapsed = round(time.monotonic() - start, 3)

        results[stage] = {
            "status": status,
            "message": message,
            "seconds": elapsed
        }

        print(f"  STATUS: {status}")

        if message:
            print("  REASON:", message)

    duration = round(time.monotonic() - started, 3)

    report = {
        "design": ctx.design,
        "top": ctx.top,
        "output": str(ctx.out),
        "duration_seconds": duration,
        "results": results
    }

    (ctx.out / "summary.json").write_text(
        json.dumps(report, indent=4) + "\n"
    )

    lines = [
        "=" * 65,
        "             RTL QUALITY CHECK SUMMARY",
        "=" * 65,
        f"Design: {ctx.design}",
        "",
        f"{'CHECK':<25}{'STATUS':<22}{'SECONDS':>10}",
        "-" * 65
    ]

    for stage, result in results.items():
        lines.append(
            f"{stage:<25}"
            f"{result['status']:<22}"
            f"{result['seconds']:>10.3f}"
        )

    lines.append("-" * 65)

    for status in [
        "PASS", "FAIL", "SKIPPED",
        "BLOCKED", "NOT CONFIGURED"
    ]:
        count = sum(
            r["status"] == status
            for r in results.values()
        )
        lines.append(f"{status:<25}: {count}")

    lines.append(f"Runtime: {duration} seconds")
    lines.append(f"Reports: {ctx.out}")
    lines.append("=" * 65)

    summary = "\n".join(lines)

    (ctx.out / "summary.txt").write_text(summary + "\n")

    print("\n" + summary)

    incomplete = any(
        r["status"] in ("FAIL", "BLOCKED", "NOT CONFIGURED")
        for r in results.values()
    )

    no_checks_ran = not any(
        r["status"] == "PASS"
        for r in results.values()
    )

    return 1 if incomplete or no_checks_ran else 0


if __name__ == "__main__":
    sys.exit(main())
