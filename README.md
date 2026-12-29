<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="scripts/docs/cover.png">
  <img src="scripts/docs/cover.gif" alt="Anjaneya Medidi — What if … Sometimes I follow a question with a pen. Sometimes I write Verilog. A pen draws a constellation above an open sketchbook." width="100%">
</picture>

# Verilog-RTL

I like mysteries. My favourite part is the moment a tiny detail changes the whole story. In a waveform, that detail might be a signal going high one clock too early.

This is where I keep the designs I write and the tests I use to question them. Each block has its own specification, RTL and testbench. One set of scripts runs the checks across all of them.

[Designs](#design-catalog) · [Start here](#first-run) · [New design](#create-a-design) · [Files](#inside-a-design) · [Commands](#check-reference) · [Reports](#read-a-run) · [Debug](#troubleshooting)

## TCSH quick reference

With your aliases loaded, run `newdesign` once for a new block. Then enter its folder (for example, `cd practice/fifo` from the repository root). The dot in the commands below means **the current design directory**.

| Activity | Command |
| --- | --- |
| Create design | `newdesign practice/fifo --sv --sequential` |
| Edit RTL | `gvim rtl/*.v` |
| Lint | `lint .` |
| Simulation | `sim .` |
| Waveform | `wave .` |
| RTL schematic | `rtlview .` |
| Synthesis | `synth .` |
| Generic schematic | `synthview .` |
| Mapped schematic | `mapview .` |
| Timing analysis | `sta_run .` |
| Equivalence | `lec .` |
| Gate-level simulation | `gls .` |
| Power estimation | `power .` |
| Complete configured QC | `qc .` |

For the SystemVerilog FIFO above, use `gvim rtl/*.sv`. Run `sim .` before opening a waveform and `synth .` before viewing generic or mapped schematics. If Ristretto is unavailable, use `rtlview . --vscode` to open the SVG in VS Code.

## Design catalog

<!-- catalog:start -->

**2 design folders** · Enabled counts are configuration, not pass rates.

| Design | Top module | Language | Type | Enabled | Open |
|:--|:--|:--|:--|--:|:--|
| [`examples_logic_gates`](./examples_logic_gates/) | `logic_gates` | Verilog | combinational | 8/15 | [RTL](./examples_logic_gates/rtl) · [TB](./examples_logic_gates/tb) · [Spec](./examples_logic_gates/docs/specification.md) · [Config](./examples_logic_gates/config/design.yaml) |
| [`practice/basic_logic_gates`](./practice/basic_logic_gates/) | `basic_logic_gates` | Verilog | combinational | 15/15 | [RTL](./practice/basic_logic_gates/rtl) · [TB](./practice/basic_logic_gates/tb) · [Spec](./practice/basic_logic_gates/docs/specification.md) · [Config](./practice/basic_logic_gates/config/design.yaml) |

<!-- catalog:end -->

**How this page stays current.** From the repository root, run:

```bash
python3 scripts/update_readme.py
python3 scripts/update_readme.py --local
```

The first command discovers nested `config/design.yaml` files, including unfinished templates. It refreshes only the marked table. Keep personal edits outside those markers. The second prints the newest available summary per design to the terminal without changing the page. A newer lint-only run can supersede an older full run. No summary means no recorded result, not failure.

GitHub displays the last committed README. Refresh after adding, moving or reconfiguring designs, review the diff and include it with your changes. No background job pushes to your branch. The catalog ignores hidden folders, linked directories and the root scripts directory. Keep private designs outside this tree if they should not appear in the index.

## First run

**Already in the configured Codespace?** Start with the reference design. These examples use Bash. Run from the repository root even when the design lives several levels deeper.

```bash
cd /workspaces/Verilog-RTL
python3 scripts/run.py logic_gates --lint --sim
```

Look for four input comparisons, `TEST PASSED`, and a summary with two passing stages. The runner prints a fresh output directory. If the example is elsewhere, substitute its exact catalog path. The generated `practice/basic_logic_gates` skeleton is not automatically a copy of the working example.

| I want to… | From the repository root |
|:--|:--|
| Inspect supported options | `python3 scripts/run.py --help` |
| List stage names without running tools | `python3 scripts/run.py logic_gates --list` |
| Test a small edit | `python3 scripts/run.py logic_gates --sim` |
| Inspect synthesis and timing | `python3 scripts/run.py logic_gates --synth --sta` |
| Compare the RTL and generic implementation | `python3 scripts/run.py logic_gates --lec --gls` |
| Request the complete menu | `python3 scripts/run.py logic_gates --all` |

> **Scope:** This is a development flow. A green summary applies only to the checks that ran, their inputs and their assumptions. It does not establish silicon signoff, exhaustive verification or readiness for fabrication.

### Where everything lives

| Location in this Codespace | What belongs there |
|:--|:--|
| `/workspaces/Verilog-RTL/` | Git working tree. Keep editable sources and reusable scripts here. |
| `scripts/` | Shared generator, runner, stage modules and documentation assets. Never copy it into each design. |
| `logic_gates/` | Worked example with a self-checking testbench. |
| `practice/basic_logic_gates/` | Example of a nested design. The parent groups designs; it is not a module. |
| `/workspaces/.vlsi-tools/` | Tool installations, environment helpers and technology data. Not included in a Git clone. |
| `/workspaces/.vlsi-scratch/runs/` | Timestamped runs. Separate from Git; save important evidence elsewhere before deleting a Codespace. |
| `/workspaces/.vlsi-scratch/desktop/` | Optional virtual display logs. Not needed for command-line checks. |

### Environment check

A new clone does not install the EDA tools. The runner expects Python 3.9+ with PyYAML, Bash for these examples and tools on PATH. A supported subset of SystemVerilog is sufficient for many small blocks; a .sv extension does not guarantee full language or UVM support.

```bash
cd /workspaces/Verilog-RTL
python3 -c 'import sys,yaml; print(sys.executable, yaml.__version__)'
for tool in iverilog vvp verilator yosys sta sby openroad; do
  command -v "$tool" || echo "Missing: $tool"
done
df -h /workspaces
```

If the installed environment is inactive, use the existing setup in a fresh shell:

```bash
test ! -f /workspaces/.vlsi-tools/env.sh || source /workspaces/.vlsi-tools/env.sh
test ! -f /workspaces/.vlsi-tools/python/vlsi_env/bin/activate || source /workspaces/.vlsi-tools/python/vlsi_env/bin/activate
```

If PyYAML alone is missing, activate the intended virtual environment before running `python3 -m pip install PyYAML`. Check which executable is active again. No GUI, Mac-side compiler or waveform viewer is required for simulation.

## Create a design

```bash
python3 scripts/create_design.py practice/fifo --sv --sequential
```

This creates the parent if missing, then a directory named `fifo` with module `fifo` and testbench `fifo_tb`. It does **not** implement a FIFO. Choose one option from each row or accept the defaults.

| Choice | Default | Alternative |
|:--|:--|:--|
| Language | `--verilog` → .v | `--sv` → .sv; procedural testbench signals use logic |
| Architecture | `--combinational` → no clock or reset ports | `--sequential` → clk and active-low rst_n placeholders, clock stimulus and an example clock constraint |

Use two hyphens. These switches belong to **create_design.py**, not run.py. A multiplexer normally starts with the default; a synchronous FIFO needs a clock. A dual-clock FIFO requires manually adding both clocks, reset handling and a crossing strategy.

<details>
<summary><strong>More examples and naming rules</strong></summary>

```bash
python3 scripts/create_design.py mux
python3 scripts/create_design.py practice/counter --sequential
python3 scripts/create_design.py protocols/amba/axi/axi_slave --sv --sequential
```

Choose a relative path. Use letters, digits and underscores; the last component cannot start with a digit. Avoid HDL keywords. No absolute paths, parent traversal, symlink components or designs inside scripts/. An existing destination is refused, even if empty. Edit it directly; do not rerun the generator over your work.

The runner needs the nested-path version of `scripts/common/utils.py`. If creation works but execution rejects the slash, check that file before changing the design name.

</details>

## Inside a design

For `practice/fifo --sv --sequential`, the generator creates **eight source files**. Paths below are relative to `practice/fifo/`.

| File | What it contains | What to write first |
|:--|:--|:--|
| `docs/specification.md` | Requirements, diagram, microarchitecture, ports, parameters, clocks, timing, corner cases, verification and revisions | Define depth, data width, read latency and what happens when full or empty. |
| `rtl/fifo.sv` | DUT module declaration and space for parameters, internal signals and logic | Add data and control ports, storage, pointers and flag logic. |
| `tb/fifo_tb.sv` | DUT instance, clock/reset stimulus, VCD dump and deliberate failure | Drive transactions, maintain an independent expected queue and compare reads. |
| `filelists/rtl.f` | Sources used for lint, synthesis and functional simulation | Put dependencies first. Include every RTL source once. |
| `filelists/tb.f` | Testbench-only sources | Add models and checkers before the testbench top. Do not repeat DUT sources. |
| `constraints/fifo.sdc` | Timing assumptions, initially a sample clock | Replace example numbers with interface budgets. Include clock uncertainty, loads and reset treatment as appropriate. |
| `config/design.yaml` | Top names, filelists, technology, constraints and check selection | Match actual module names and enable only supported checks. |
| `README.md` | Local design overview and execution examples | Record supported modes, assumptions, known issues and implementation status. |

**Filelist rules.** One design-relative source path per line, regardless of the filelist's own location. Empty lines and whole lines starting with `#` or `//` are ignored. No inline comments, globs, shell variables, nested `-f`, `+incdir+` or `+define+` parsing. Both lists must exist and contain real files even for lint alone: the context reads both before dispatch.

```text
rtl/fifo_storage.sv
rtl/fifo_control.sv
rtl/fifo.sv
```

Only add these extra names after creating the corresponding files. The generator initially lists only the top source in each filelist.

### From skeleton to first passing test

1. Write one observable requirement. For a FIFO: after reset, empty is asserted and full is clear.
2. Implement the ports and reset behaviour. Connect every DUT port in the testbench.
3. Drive inputs away from the sampling edge. Check outputs after the specified latency and after registered updates settle.
4. Replace the placeholder fatal only when real comparisons exist. A mismatch, unknown output or timeout should end the test with a nonzero status.
5. Add write/read ordering, pointer wrap, boundary and simultaneous-operation cases. Keep the expected model independent of the RTL implementation.
6. Run lint and simulation first. Review constraints before trusting timing. Refresh the catalog after configuration changes.

```verilog
// End of a self-checking test, after all comparisons:
if (errors != 0)
    $fatal(1, "Mismatches: %0d", errors);
$display("TEST PASSED");
$finish;
```

The runner searches the entire log for the configured substring. Never print it at startup or in failure messages. The runner has no built-in timeout; add a watchdog for tests that can wait indefinitely.

### Worked example · logic_gates

Seven outputs are packed in this order, most significant first: **AND, OR, NOT(a), NAND, NOR, XOR, XNOR**. The testbench drives each binary pair, waits 10 ns and uses case inequality to reject X and Z. The wait is a test interval, not a measured physical gate delay.

| a | b | Expected vector | Useful observation |
|:-:|:-:|:--|:--|
| 0 | 0 | `0011101` | Both inputs match, so XNOR is high. |
| 0 | 1 | `0111010` | XOR is high; NOT(a) stays high. |
| 1 | 0 | `0101010` | Only NOT(a) changes from the preceding row. |
| 1 | 1 | `1100001` | AND is high and NAND is low. |

If the middle two cases produce identical vectors, inspect the inverter first. If every comparison fails, check the concatenation order before changing seven assignments.

## Configuration

The design path selects a folder. The YAML selects the modules and flows. For example, the folder can be `practice/fifo`, but the HDL top is `fifo`, not `practice/fifo`. The following is a combinational reference, not a recommended FIFO configuration.

```yaml
design: logic_gates
top: logic_gates
tb_top: logic_gates_tb
language: Verilog
design_type: combinational
rtl_filelist: filelists/rtl.f
tb_filelist: filelists/tb.f
technology: nangate45
constraints: constraints/logic_gates.sdc
simulation_pass_marker: TEST PASSED
clocks: []
resets: []
checks:
  lint: true
  simulation: true
  regression: true
  cdc: false
  rdc: false
  synthesis: true
  sta: true
  lec: true
  formal: false
  gls: true
  dft: false
  atpg: false
  low_power: false
  power: true
  physical_design: false
flows: {}
```

- **Names:** top and tb_top are actual module names. Design and language describe the design; the filelists determine sources. The supplied runner uses Icarus in 2012 mode and Yosys with its SV reader.
- **Checks:** use unquoted YAML booleans. A missing key is disabled. Explicitly asking for a disabled stage does not override the YAML. A disabled prerequisite blocks dependent work.
- **Clocks and resets:** metadata only. These arrays do not create timing constraints or detect crossings. The sequential template supplies one clock and reset and disables combinational LEC.
- **Library:** an explicit absolute `liberty:` path wins, followed by `VLSI_LIBERTY`. Otherwise Nangate45 searches the tools and scratch trees for the typical library. Pin the intended copy if several exist. Other technologies need an explicit library. Library selection alone does not configure a physical platform.

```bash
find /workspaces/.vlsi-tools -name NangateOpenCellLibrary_typical.lib -print
# Optional: set this only after substituting an actual path from above.
# export VLSI_LIBERTY='/absolute/path/to/NangateOpenCellLibrary_typical.lib'
```

### What the timing numbers mean

The example uses a 10-unit virtual clock for a block with no physical clock pin. With 1 unit reserved at the input and 1 at the output, the nominal maximum internal budget is 8 before additional margins. Minimum delays are a separate check. The example also sets input transition to 0.05 and output load to 0.01. Interpret all values in the selected library's units. A clock period of 10 ns corresponds to 100 MHz; it is not a measured maximum frequency.

For a sequential design, check that the clock targets the correct port, data delays exclude clocks where appropriate, and intended endpoints are covered. Review setup, hold and unconstrained paths. Do not add false paths just to make a report green.

## Check reference

Use `python3 scripts/run.py <design-path> <flags>`. Combine flags with spaces. The runner executes in its own order, not command-line order. Every invocation gets a new run directory. Within one invocation, dependencies are selected once.

| Flag · alias | Stage / engine | Evidence and limits |
|:--|:--|:--|
| `--lint` | lint · Verilator | RTL-only lint with -Wall. Inspect widths, implicit behaviour, undriven signals and warnings. Not a CDC check. |
| `--simulation` · `--sim` | simulation · Icarus + vvp | Compile RTL and TB, run and require the pass marker. Tests only the stimulus supplied. |
| `--regression` · `--regress` | regression · Icarus + vvp | Compile once per regression invocation, run each selected test in its own folder. |
| `--cdc` | cdc · Python adapter | Clock-domain crossing review. Requires an external checker and domain assumptions. |
| `--rdc` | rdc · Python adapter | Reset-domain crossing review. Requires reset relationships and checker logic. |
| `--synthesis` · `--synth` | synthesis · Yosys/ABC | Elaborate, optimise, check structure, emit generic logic, then map against Liberty. Inspect unmapped cells and inferred storage. |
| `--sta` | sta · OpenSTA | Static timing on mapped netlist and SDC. Reports max/min paths, worst slack and TNS. Review warnings and coverage manually. |
| `--lec` | lec · Yosys | Formal equivalence of flattened combinational RTL and **generic** netlist. Does not prove the technology-mapped netlist. |
| `--formal` | formal · SymbiYosys | Requires an SBY job and properties. Its mode decides whether the result is bounded checking, proof or cover. |
| `--gls` | gls · Icarus + vvp | Replay the TB on generic zero-delay logic. No mapped cell timing or SDF annotation. |
| `--dft` | dft · OpenROAD adapter | Design for test. Needs compatible scan cells, scan metadata and Tcl for replacement, stitching and validation. |
| `--atpg` | atpg · Python adapter | Test pattern generation. Define fault model, sites, controllability, observability and fault simulation. Scan insertion alone is not ATPG. |
| `--low-power` · `--upf` | low_power · OpenROAD adapter | Supply power intent and Tcl. Reading a UPF file alone does not verify isolation or retention. |
| `--power` | power · OpenSTA | Vectorless estimate from mapped logic, library and constraints. No measured activity or automatic VCD annotation. |
| `--physical-design` · `--pnr` | physical_design · OpenROAD adapter | Needs platform data, LEFs, floorplan and implementation Tcl. A successful invocation is not DRC/LVS signoff. |

**Automatic prerequisites**

| Request | Also runs, if enabled |
|:--|:--|
| STA, LEC, GLS, power, DFT or physical design | Synthesis |
| ATPG | Synthesis, then DFT |
| Lint, simulation, regression, CDC, RDC, formal or low power | No automatic prerequisites |

Synthesis creates both representations. **STA and power** use mapped logic. **LEC and GLS** use generic logic. Even generic checks currently require the whole synthesis stage to finish, including Liberty mapping. Combining simulation and regression compiles separately for each stage.

<details>
<summary><strong>Script map · where to change behaviour</strong></summary>

| Script | Responsibility |
|:--|:--|
| `scripts/create_design.py` | Validate the relative path, create directories and write starter templates. Edits affect future designs only. |
| `scripts/run.py` | CLI flags, aliases, stage order, dependencies, result status, runtime and summaries. |
| `scripts/common/utils.py` | Resolve paths, load YAML and source lists, allocate run folders, locate Liberty and capture subprocess logs. |
| `scripts/common/external.py` | Dispatch configured Python or OpenROAD jobs and check their completion markers. |
| `scripts/<stage>/run.py` | Stage implementation. Replace the placeholder with the exact YAML key, such as `scripts/sta/run.py`. Entry point is run(ctx). |
| `scripts/*/__init__.py` | Mark Python packages; no manual execution needed. |
| `scripts/update_readme.py` | Build this catalog or print local results. Does not launch EDA tools. |
| `scripts/docs/` | Personal animated cover and static alternative. |
| `scripts/README.md` | Implementation notes for shared flows. |

To extend the menu, implement the module, add its key to STAGES and its prerequisites to DEPENDENCIES, place it after its prerequisites, then update generator defaults, relevant existing YAML files and catalog counts. Test both failure and success paths.

</details>

<details>
<summary><strong>Regression · selecting real tests</strong></summary>

Add this top-level field only after the testbench supports the names:

```yaml
regression_tests: [reset, fill_drain, wraparound]
```

The runner sends `+TESTNAME=reset`, for example. Read it using `$value$plusargs("TESTNAME=%s", testname)` and reject unknown names. If omitted, the default list runs one case without a plusarg. The wrapper does not generate stimulus. A TB ignoring the plusarg can repeat the same test under three different names. Print the selected case and check each log.

</details>

<details>
<summary><strong>External adapters and formal jobs · configuration contract</strong></summary>

Illustration only; these files are not generated:

```yaml
formal_config: config/properties.sby
flows:
  cdc:
    script: config/check_domains.py
    pass_marker: CDC_CHECK_COMPLETE
  dft:
    script: config/scan.tcl
    pass_marker: SCAN_VALIDATED
```

Enable the matching checks separately. Paths are design-relative. Keep reusable algorithms in scripts/ and use small per-design entry points for assumptions and wiring. Review scripts before enabling them: they execute code.

- CDC, RDC and ATPG use the current Python interpreter with `--design-dir` and `--output-dir`.
- DFT, low power and physical design use OpenROAD with `-no_init -exit`. The working directory is the stage output directory. Tcl receives no implicit design variables. Locate collateral relative to the script using `[file dirname [info script]]` and generated inputs relative to the working directory, e.g. `../synthesis/mapped.v`.
- Emit a unique marker only after verifying outputs. Return nonzero on a failed check. An adapter does not interpret an arbitrary third-party report.
- Formal uses `sby -d <stage>/proof <config>`. Verify file references from the stage working directory. Check the selected engine, assumptions, depth and properties before interpreting the result.
- For scan, confirm that the Liberty describes test behaviour and that physical views match. A cell named SDFF does not guarantee automatic replacement. A small demonstration fault list cannot establish coverage for another design.

</details>

## Read a run

The runner prints the exact run path. For a nested FIFO the pattern is `/workspaces/.vlsi-scratch/runs/practice/fifo/YYYYMMDD_HHMMSS_microseconds/`. Repeated commands do not reuse the prior run. Compare results from the **same** timestamp before diagnosing inconsistent behaviour.

| Relative output | What to inspect |
|:--|:--|
| `summary.txt` · `summary.json` | Human table and structured results. JSON includes messages, elapsed seconds, design, top and output location. |
| `lint/verilator.log` | First diagnostic and its source line. A clean run may be silent. |
| `simulation/compile.log` · `simulation/simulation.vvp` | Compilation messages and executable simulation image. |
| `simulation/simulation.log` · `simulation/*.vcd` | Comparisons and waveform if the TB enables dumping. |
| `regression/compile.log` · `regression/regression.vvp` | Shared build. Look under `test_0/`, `test_1/` and so on for per-test simulation logs and waves. |
| `regression/summary.txt` | Totals for this regression, separate from overall stage counts. |
| `synthesis/synthesis.ys` · `synthesis/synthesis.log` | Exact Yosys commands, library path, diagnostics, cell statistics and available area data. |
| `synthesis/generic.v` · `generic.json` | Implementation before technology mapping. Both live in synthesis/. |
| `synthesis/mapped.v` · `mapped.json` | Cell-level implementation after mapping. |
| `sta/sta.tcl` · `sta/timing.rpt` | Inputs, constraints, setup and hold paths, slack and totals. |
| `lec/lec.ys` · `lec/equivalence.log` | Gold and gate preparation, equivalence proof and unresolved points. |
| `formal/formal.log` · `formal/proof/` | Job output and any generated traces. |
| `gls/` | Same file conventions as simulation, using generic logic. |
| `power/power.tcl` · `power/power.rpt` | Vectorless power command and breakdown. |
| `<stage>/<stage>.log` | External adapter log; extra artifacts depend on the configured job. |

### Find the latest completed run

Change only the first line for another design. This selects the latest summary, not necessarily the latest run containing a waveform.

```bash
design=logic_gates
runs="/workspaces/.vlsi-scratch/runs/$design"
summary=$(find "$runs" -mindepth 2 -maxdepth 2 -name summary.json -type f | sort | tail -1)
if [[ -n "$summary" ]]; then
  run=$(dirname "$summary")
  printf 'Run: %s\n' "$run"
  python3 -m json.tool "$summary"
  find "$run" -type f | sort
else
  echo "No completed summary found"
fi
```

| Status | Meaning | Next action |
|:--|:--|:--|
| PASS | The implemented acceptance criteria succeeded. | Review assumptions, warnings and what was exercised. |
| FAIL | A command or validation failed. | Read the first error in that stage's log. |
| SKIPPED | The check is missing or disabled in YAML. | Decide whether it is applicable. It did not pass. |
| BLOCKED | A required earlier stage did not pass. | Fix the prerequisite first. |
| NOT CONFIGURED | A required tool, input or adapter setting is unavailable. | Read the JSON message and supply it. |

The runner returns zero if at least one stage passes and none fail, block or lack configuration. Skips can coexist with a zero exit. A request containing only skipped stages returns nonzero. Configuration loading can fail before any summary is written. A summary does not capture a Git revision or prove the sources are unchanged.

**Example:** if synthesis reports a missing Liberty file, STA, GLS and LEC may all be blocked. Fix library discovery once, then rerun the combined command. Debugging the SDC first will not resolve that dependency.

## Waveforms and editing

After the previous lookup, in the same terminal:

```bash
if [[ -n "${run:-}" && -f "$run/simulation/logic_gates.vcd" ]]; then
  code "$run/simulation/logic_gates.vcd"
fi
```

In VaporView expand the testbench in **Netlist**, add a, b and the outputs with the plus buttons, then fit the time range. An empty plot can mean no signals were selected. Inspect the middle two vectors around 15 and 25 ns to check the inverter. For another design use its actual dump filename. A VCD records transitions, not whether the test passed.

<details>
<summary><strong>Terminal Vim, graphical GVim and Safari</strong></summary>

```bash
cd /workspaces/Verilog-RTL
vim logic_gates/rtl/logic_gates.v
```

Press i to edit, Escape to return to command mode, then type :wq and press Enter to save and close. Terminal Vim needs no graphical desktop.

```bash
export DISPLAY=:99
if xdpyinfo >/dev/null 2>&1; then
  gvim logic_gates/rtl/logic_gates.v
else
  echo "Virtual display unavailable; use vim or start the desktop."
fi
```

Bash uses export, not setenv. DISPLAY selects an existing X server; it does not start one. In the optional desktop setup, Xvfb provides the screen, Openbox manages windows, x11vnc serves the display locally and websockify connects noVNC. Keep the forwarded browser port 6080 private, use VNC authentication and open the forwarded URL ending in /vnc.html. Do not publish the raw VNC port. If the desktop stopped, inspect xvfb.log, vnc.log, novnc.log and gvim.log in the desktop scratch folder.

</details>

## Troubleshooting

| Symptom | First thing to verify |
|:--|:--|
| Terminal shows only a greater-than prompt | Bash is waiting for a closing quote or delimiter. Cancel with Control+C and retry the complete command. |
| Runner cannot open scripts/run.py | Return to /workspaces/Verilog-RTL. The design argument is repository-relative. |
| Missing YAML module | Check the active Python interpreter and PyYAML, not just the shell prompt. |
| YAML parses but checks are skipped | Use exact stage keys under checks, including simulation rather than sim. |
| No top module / unknown module | Match case, check both filelists and ensure newly added sources are listed. |
| Simulation compiles but fails | Read simulation.log. The starter TB deliberately fails until you implement comparisons. |
| No clock paths / unexpected slack | Check link errors, SDC port names, virtual clock delays, units and whether logic was optimised away. |
| No scan equivalent | Confirm test metadata, compatible pin functions and scan-cell views. Do not count zero replacements as success. |
| PASS but no wave | Check the TB dump calls and the selected timestamp. Regression dumps live under individual test directories. |
| No new catalog entry | Save config/design.yaml, rerun the updater from the root, then inspect the README diff. |

## Before sharing a change

- [ ] Specification and RTL agree on ports, reset, latency and boundary behaviour.
- [ ] Testbench checks bad cases and cannot report success before comparisons finish.
- [ ] Each required check ran. Skips and unsupported checks are documented in the design README.
- [ ] Filelists, clocks, constraints and selected library match this implementation.
- [ ] Record the source revision, tool versions and important results if someone must reproduce the run.
- [ ] Refresh the catalog. Review changes before staging; do not add scratch outputs, credentials or unrelated deletions.

```bash
python3 scripts/update_readme.py
git status --short
git diff -- README.md
```

*A note to my future self: when a test fails, write down what you expected, what you saw and the smallest input that shows the difference. That is usually enough to pick the story back up tomorrow.*

