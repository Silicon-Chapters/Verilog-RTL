from common.utils import execute


def run(ctx):
    d = ctx.directory("regression")

    tests = ctx.cfg.get("regression_tests", ["default"])

    if not tests:
        raise ValueError("No regression tests configured")

    execute(
        ["iverilog", "-g2012", "-Wall",
         "-s", ctx.tb_top,
         "-o", "regression.vvp",
         *ctx.rtl, *ctx.tb],
        d, "compile.log"
    )

    failures = []

    for index, test in enumerate(tests):
        testdir = d / f"test_{index}"
        testdir.mkdir(exist_ok=True)

        try:
            command = ["vvp", str(d / "regression.vvp")]

            if test != "default":
                command.append(f"+TESTNAME={test}")

            log = execute(command, testdir, "simulation.log")

            marker = ctx.cfg.get(
                "simulation_pass_marker", "TEST PASSED"
            )

            if marker not in log.read_text(errors="replace"):
                raise RuntimeError("Pass marker missing")

            print("  PASS:", test)

        except Exception as error:
            failures.append(str(test))
            print("  FAIL:", test, error)

    summary = (
        f"Total: {len(tests)}\n"
        f"Passed: {len(tests)-len(failures)}\n"
        f"Failed: {len(failures)}\n"
    )

    (d / "summary.txt").write_text(summary)
    print(summary)

    if failures:
        raise RuntimeError("Regression failures: " + ", ".join(failures))
