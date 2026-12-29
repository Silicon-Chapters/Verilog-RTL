<div align="center">

# BASIC LOGIC GATES

### Digital Design · RTL Design Specification

**Verilog HDL | Combinational Logic | Functional Verification**

---

**Author:** Anjaneya Medidi

**Document ID:** RTL-SPEC-BASIC-LOGIC-GATES

**Revision:** 1.0

**Status:** Ready for RTL Development

</div>

---

## Document Control

| Attribute | Details |
|---|---|
| Design name | Basic Logic Gates |
| RTL module | `basic_logic_gates` |
| Testbench module | `basic_logic_gates_tb` |
| Language | Verilog HDL |
| Architecture | Combinational |
| Design complexity | Beginner |
| Technology | Technology-independent RTL |
| Reference technology | Nangate45 |
| Clock domains | 0 |
| Reset domains | 0 |
| Reference | VLSI Mentor — Verilog Lab 1 |
| Repository location | `practice/basic_logic_gates/` |

> [!NOTE]
> This is an independent engineering specification based on the
> publicly available objectives of VLSI Mentor's Basic Logic Gates
> lab. Additional timing, verification and quality requirements
> have been introduced for engineering practice.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Design Objectives](#2-design-objectives)
3. [Design Scope](#3-design-scope)
4. [Functional Requirements](#4-functional-requirements)
5. [Block Diagram](#5-block-diagram)
6. [Interface Specification](#6-interface-specification)
7. [Microarchitecture](#7-microarchitecture)
8. [Functional Behaviour](#8-functional-behaviour)
9. [Truth Tables](#9-truth-tables)
10. [Four-State Logic](#10-four-state-logic)
11. [RTL Coding Guidelines](#11-rtl-coding-guidelines)
12. [Clock and Reset Architecture](#12-clock-and-reset-architecture)
13. [Timing Specification](#13-timing-specification)
14. [Verification Plan](#14-verification-plan)
15. [Test Scenarios](#15-test-scenarios)
16. [Coverage Requirements](#16-coverage-requirements)
17. [Expected Waveforms](#17-expected-waveforms)
18. [Design Quality Checks](#18-design-quality-checks)
19. [Synthesis Requirements](#19-synthesis-requirements)
20. [Power Analysis](#20-power-analysis)
21. [DFT and Testability](#21-dft-and-testability)
22. [Directory Structure](#22-directory-structure)
23. [Execution Commands](#23-execution-commands)
24. [Acceptance Criteria](#24-acceptance-criteria)
25. [Additional Challenges](#25-additional-challenges)
26. [Design Review Questions](#26-design-review-questions)
27. [Revision History](#27-revision-history)

---

# 1. Overview

Logic gates are the fundamental building blocks of digital
electronic systems.

Complex digital systems such as processors, memory controllers,
communication interfaces and arithmetic units are ultimately
constructed using interconnected logic functions and storage
elements.

This design implements seven fundamental Boolean operations
using two independent single-bit inputs.

All outputs shall be available concurrently and shall depend
only on the current input values.

The design does not contain any internal state.

---

# 2. Design Objectives

The objectives of this design exercise are to:

- Understand combinational digital logic.
- Understand Boolean expressions.
- Understand Verilog module declarations.
- Understand input and output port declarations.
- Understand continuous assignments.
- Understand concurrent hardware execution.
- Understand bitwise operators.
- Understand four-state simulation.
- Develop synthesizable RTL.
- Develop a self-checking testbench.
- Perform exhaustive binary functional verification.
- Understand lint and synthesis reports.
- Understand combinational timing analysis.
- Understand logical equivalence checking.
- Understand the relationship between RTL and hardware.

---

# 3. Design Scope

## 3.1 In Scope

| Feature | Required |
|---|---|
| AND gate | Yes |
| OR gate | Yes |
| NOT gate | Yes |
| NAND gate | Yes |
| NOR gate | Yes |
| XOR gate | Yes |
| XNOR gate | Yes |
| Concurrent outputs | Yes |
| Four-state simulation analysis | Yes |
| Self-checking testbench | Yes |
| Exhaustive binary verification | Yes |
| Synthesizable RTL | Yes |

## 3.2 Out of Scope

- Sequential logic.
- Clock generation.
- Reset generation.
- State machines.
- Memories.
- Pipeline stages.
- Clock gating.
- Multiple power domains.
- Protocol interfaces.
- Scan insertion.
- Technology-specific RTL instantiation.

---

# 4. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Accept two single-bit inputs | Critical |
| FR-002 | Generate AND output | Critical |
| FR-003 | Generate OR output | Critical |
| FR-004 | Generate complement of input A | Critical |
| FR-005 | Generate NAND output | Critical |
| FR-006 | Generate NOR output | Critical |
| FR-007 | Generate XOR output | Critical |
| FR-008 | Generate XNOR output | Critical |
| FR-009 | Generate all outputs concurrently | Critical |
| FR-010 | Operate independently of previous inputs | Critical |
| FR-011 | Do not infer storage elements | Critical |
| FR-012 | Support synthesis | Critical |
| FR-013 | Avoid multiple signal drivers | Critical |
| FR-014 | Avoid combinational feedback loops | Critical |
| FR-015 | Avoid implicit net declarations | Major |
| FR-016 | Maintain technology independence | Major |
| FR-017 | Preserve expected four-state simulation behaviour | Major |

---

# 5. Block Diagram

![Basic Logic Gates Block Diagram](diagrams/block_diagram.svg)

The module receives two single-bit input signals.

Seven independent output ports represent the results of the
seven Boolean operations.

The interface contains:

- Two input ports.
- Seven output ports.
- Nine single-bit ports in total.
- No clock port.
- No reset port.

---

# 6. Interface Specification

## 6.1 Input Ports

| Signal | Direction | Width | Signedness | Description |
|---|---|---:|---|---|
| `a` | Input | 1 | Unsigned | First Boolean operand |
| `b` | Input | 1 | Unsigned | Second Boolean operand |

## 6.2 Output Ports

| Signal | Direction | Width | Description |
|---|---|---:|---|
| `y_and` | Output | 1 | AND result |
| `y_or` | Output | 1 | OR result |
| `y_not` | Output | 1 | Complement of A |
| `y_nand` | Output | 1 | NAND result |
| `y_nor` | Output | 1 | NOR result |
| `y_xor` | Output | 1 | XOR result |
| `y_xnor` | Output | 1 | XNOR result |

## 6.3 Interface Assumptions

- Both input signals are independent.
- Both input signals may change at any time.
- No handshake mechanism is required.
- No input ordering is required.
- No valid or ready signals are required.
- Outputs are evaluated after combinational settling.
- Binary functional operation assumes driven 0 or 1 inputs.

## 6.4 Parameters

No configurable parameters are required for the initial design.

All inputs and outputs have a fixed width of one bit.

---

# 7. Microarchitecture

![Basic Logic Gates Microarchitecture](diagrams/microarchitecture.svg)

## 7.1 Architectural Description

The design consists of seven concurrent combinational
functions.

Input A participates in all seven operations.

Input B participates in six operations.

The NOT operation uses only input A and must remain independent
of changes to input B.

## 7.2 Architectural Characteristics

| Attribute | Requirement |
|---|---:|
| Inputs | 2 |
| Outputs | 7 |
| Boolean functions | 7 |
| Clock domains | 0 |
| Reset domains | 0 |
| Registers | 0 |
| Flip-flops | 0 |
| Latches | 0 |
| Memories | 0 |
| FSMs | 0 |
| Pipeline stages | 0 |
| Clock-cycle latency | 0 |

## 7.3 Data Dependencies

| Output | Depends on A | Depends on B |
|---|:---:|:---:|
| AND | Yes | Yes |
| OR | Yes | Yes |
| NOT | Yes | No |
| NAND | Yes | Yes |
| NOR | Yes | Yes |
| XOR | Yes | Yes |
| XNOR | Yes | Yes |

## 7.4 Physical Implementation

The diagram represents functional architecture.

The synthesis tool may optimize, restructure or share
combinational logic.

Seven Boolean functions do not necessarily correspond to
exactly seven physical standard cells.

---

# 8. Functional Behaviour

## 8.1 AND

The output shall be HIGH only when both inputs are HIGH.

**Boolean expression:** Y = A · B

## 8.2 OR

The output shall be HIGH when at least one input is HIGH.

**Boolean expression:** Y = A + B

## 8.3 NOT

The output shall be the logical complement of input A.

Input B shall not influence the output.

**Boolean expression:** Y = ¬A

## 8.4 NAND

The output shall be LOW only when both inputs are HIGH.

**Boolean expression:** Y = ¬(A · B)

## 8.5 NOR

The output shall be HIGH only when both inputs are LOW.

**Boolean expression:** Y = ¬(A + B)

## 8.6 XOR

The output shall be HIGH when the binary inputs differ.

**Boolean expression:** Y = A ⊕ B

## 8.7 XNOR

The output shall be HIGH when the binary inputs are equal.

**Boolean expression:** Y = ¬(A ⊕ B)

---

# 9. Truth Tables

## 9.1 Consolidated Truth Table

| A | B | AND | OR | NOT A | NAND | NOR | XOR | XNOR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |

## 9.2 Expected Output Vectors

The following output ordering shall be used when comparing
packed output vectors.

```text
Bit 6 : y_and
Bit 5 : y_or
Bit 4 : y_not
Bit 3 : y_nand
Bit 2 : y_nor
Bit 1 : y_xor
Bit 0 : y_xnor
```

| Input vector | Expected output vector |
|---|---|
| `00` | `0011101` |
| `01` | `0111010` |
| `10` | `0101010` |
| `11` | `1100001` |

## 9.3 Functional Relationships

For known binary inputs:

- NAND shall be the complement of AND.
- NOR shall be the complement of OR.
- XNOR shall be the complement of XOR.
- NOT shall be independent of B.
- AND shall equal OR when both inputs are identical.
- XOR shall be LOW when both inputs are identical.

---

# 10. Four-State Logic

Verilog supports four logic states.

| State | Meaning |
|---|---|
| `0` | Logic LOW |
| `1` | Logic HIGH |
| `X` | Unknown |
| `Z` | High impedance |

## 10.1 Controlling Values

A controlling value determines the output of a gate regardless
of the other input.

| Function | Controlling input | Result |
|---|---|---|
| AND | 0 | 0 |
| OR | 1 | 1 |
| NAND | 0 | 1 |
| NOR | 1 | 0 |
| XOR | None | Unknown input produces X |
| XNOR | None | Unknown input produces X |

## 10.2 Extended Truth Table

Expected behaviour for standard four-state bitwise
operations:

| A | B | AND | OR | NOT A | NAND | NOR | XOR | XNOR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 0 |
| 0 | X | 0 | X | 1 | 1 | X | X | X |
| 0 | Z | 0 | X | 1 | 1 | X | X | X |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| 1 | X | X | 1 | 0 | X | 0 | X | X |
| 1 | Z | X | 1 | 0 | X | 0 | X | X |
| X | 0 | 0 | X | X | 1 | X | X | X |
| X | 1 | X | 1 | X | X | 0 | X | X |
| X | X | X | X | X | X | X | X | X |
| X | Z | X | X | X | X | X | X | X |
| Z | 0 | 0 | X | X | 1 | X | X | X |
| Z | 1 | X | 1 | X | X | 0 | X | X |
| Z | X | X | X | X | X | X | X | X |
| Z | Z | X | X | X | X | X | X | X |

> [!IMPORTANT]
> X and Z are simulation states. Their interpretation must
> not be confused with additional binary voltage levels in
> synthesized hardware.

---

# 11. RTL Coding Guidelines

## 11.1 Mandatory Requirements

- Use synthesizable Verilog HDL.
- Use ANSI-style port declarations.
- Explicitly declare all signals.
- Use meaningful signal names.
- Use continuous assignments for the initial implementation.
- Use bitwise operations.
- Use four-space indentation.
- Prevent accidental implicit nets.
- Use one driver per output.
- Keep the implementation technology-independent.

## 11.2 Prohibited Constructs

The DUT shall not contain:

- Artificial delays.
- Clock generation.
- Initial stimulus.
- Simulation system tasks.
- File-handling operations.
- Combinational feedback.
- Unnecessary storage elements.
- Technology-specific cell instances.
- Testbench-only functionality.

## 11.3 Naming Conventions

| Item | Convention |
|---|---|
| Module | lowercase snake_case |
| Signals | lowercase snake_case |
| Parameters | UPPER_SNAKE_CASE |
| Testbench | `<module>_tb` |
| RTL file | `<module>.v` |
| Testbench file | `<module>_tb.v` |
| Constraint file | `<module>.sdc` |

---

# 12. Clock and Reset Architecture

## 12.1 Clock

Not applicable.

The design is purely combinational and contains no clocked
storage elements.

## 12.2 Reset

Not applicable.

The design contains no stored information requiring
initialization.

## 12.3 Clock Domain Crossing

Not applicable at this block level.

## 12.4 Reset Domain Crossing

Not applicable at this block level.

## 12.5 Integration Considerations

If this block is integrated between sequential elements in
different clock domains, the surrounding system must handle
the crossing safely.

A combinational module does not provide synchronization.

---

# 13. Timing Specification

## 13.1 Timing Methodology

Static timing analysis shall be performed using a virtual
clock to define an external timing environment.

The virtual clock is a timing reference and does not
introduce a physical clock port.

## 13.2 Illustrative Constraints

| Parameter | Value |
|---|---:|
| Virtual clock name | `virtual_clk` |
| Clock period | 10 ns |
| Equivalent frequency | 100 MHz |
| Maximum input delay | 1 ns |
| Minimum input delay | 0 ns |
| Maximum output delay | 1 ns |
| Minimum output delay | 0 ns |
| Input transition | 0.05 ns |
| Output load | 0.01 library capacitance units |

The time values assume a library using nanoseconds.

## 13.3 Timing Budget

| Component | Budget |
|---|---:|
| Available clock period | 10 ns |
| External input delay | 1 ns |
| External output delay | 1 ns |
| Nominal internal maximum delay | 8 ns |

Additional uncertainty and margins, if introduced, must be
accounted for separately.

## 13.4 Timing Acceptance Criteria

- All intended input-to-output paths shall be constrained.
- Maximum-delay checks shall have non-negative slack.
- Minimum-delay checks shall have non-negative slack.
- Timing reports shall contain valid paths.
- Library and linking errors shall be resolved.

> [!NOTE]
> These timing values are educational assumptions, not
> measured hardware performance or production signoff targets.

---

# 14. Verification Plan

## 14.1 Verification Objective

Demonstrate that every output matches its specified Boolean
function for every binary input combination.

Additionally, investigate four-state simulation behaviour.

## 14.2 Verification Architecture

```mermaid
flowchart TD
    S[Stimulus Generator] --> D[Design Under Test]
    S --> R[Independent Golden Reference]
    D --> C[Output Comparator]
    R --> C
    C --> E[Error Counter]
    E --> P[Final Test Result]
    D --> W[Waveform Database]
```

## 14.3 Testbench Responsibilities

The testbench shall:

1. Instantiate the DUT.
2. Declare input and output connections.
3. Generate all binary input combinations.
4. Allow outputs to settle before sampling.
5. Maintain independent expected results.
6. Compare all seven outputs.
7. Detect unexpected unknown values.
8. Print mismatch information.
9. Maintain an error counter.
10. Generate VCD waveforms.
11. Produce a final result.
12. Terminate automatically.

## 14.4 Golden Reference

The golden reference shall be derived from the approved
truth table.

Avoid reproducing the DUT implementation verbatim inside the
testbench.

The primary purpose of an independent reference is to reduce
the possibility of duplicating the same implementation mistake.

## 14.5 Failure Reporting

A failure message should identify:

- Simulation time.
- Test scenario.
- Input A.
- Input B.
- Expected result.
- Actual result.
- Failing output or vector.

Example format:

```text
[FAIL] Time=<time> Input=<AB> Expected=<vector> Actual=<vector>
```

## 14.6 Completion Criteria

Successful simulation shall print:

```text
TEST PASSED
```

Failed simulation shall terminate with a nonzero exit status.

The success marker shall not be printed before all required
comparisons have completed.

---

# 15. Test Scenarios

## 15.1 Mandatory Binary Tests

| Test ID | A | B | Objective | Priority |
|---|:-:|:-:|---|---|
| TC-001 | 0 | 0 | Both inputs LOW | Critical |
| TC-002 | 0 | 1 | Only B HIGH | Critical |
| TC-003 | 1 | 0 | Only A HIGH | Critical |
| TC-004 | 1 | 1 | Both inputs HIGH | Critical |

## 15.2 Extended Four-State Tests

| Test ID | A | B | Objective | Priority |
|---|:-:|:-:|---|---|
| TC-005 | 0 | X | AND controlling value | Major |
| TC-006 | 0 | Z | High-impedance B | Major |
| TC-007 | 1 | X | OR controlling value | Major |
| TC-008 | 1 | Z | High-impedance B | Major |
| TC-009 | X | 0 | Unknown A | Major |
| TC-010 | X | 1 | Unknown A | Major |
| TC-011 | X | X | Both inputs unknown | Major |
| TC-012 | X | Z | Mixed unknown inputs | Major |
| TC-013 | Z | 0 | High-impedance A | Major |
| TC-014 | Z | 1 | High-impedance A | Major |
| TC-015 | Z | X | Mixed unknown inputs | Major |
| TC-016 | Z | Z | Both inputs floating | Major |

## 15.3 Additional Behavioural Tests

| Test ID | Objective | Priority |
|---|---|---|
| TC-017 | Toggle A while holding B at zero | Major |
| TC-018 | Toggle A while holding B at one | Major |
| TC-019 | Toggle B while holding A at zero | Major |
| TC-020 | Toggle B while holding A at one | Major |
| TC-021 | Verify NOT independence from B | Major |
| TC-022 | Repeat identical input combinations | Minor |
| TC-023 | Apply binary combinations in reverse order | Minor |
| TC-024 | Apply randomized binary input combinations | Minor |

---

# 16. Coverage Requirements

## 16.1 Binary Functional Coverage

| Metric | Target |
|---|---:|
| Binary input combinations | 4 |
| Outputs checked per combination | 7 |
| Minimum binary comparisons | 28 |
| Binary input combination coverage | 100% |
| Functional mismatches | 0 |
| Unexpected X outputs | 0 |
| Unexpected Z outputs | 0 |

## 16.2 Extended Functional Coverage

| Metric | Target |
|---|---:|
| Four-state input combinations | 16 |
| Outputs checked per combination | 7 |
| Total four-state comparisons | 112 |
| Expected-value mismatches | 0 |

## 16.3 Toggle Coverage

For binary operation, each output shall be observed at both
logic levels.

For complete transition coverage, verify both:

- 0 to 1 transition.
- 1 to 0 transition.

The basic four-vector sequence alone may not exercise both
transition directions on every output.

## 16.4 Coverage Interpretation

Exhaustive binary input coverage is not equivalent to:

- Complete code coverage.
- Complete toggle coverage.
- Manufacturing fault coverage.
- Timing coverage.
- Physical implementation signoff.

These metrics must be evaluated independently.

---

# 17. Expected Waveforms

## 17.1 Proposed Stimulus Timeline

| Time interval | A | B | Expected output |
|---|:-:|:-:|---|
| 0–10 ns | 0 | 0 | `0011101` |
| 10–20 ns | 0 | 1 | `0111010` |
| 20–30 ns | 1 | 0 | `0101010` |
| 30–40 ns | 1 | 1 | `1100001` |

## 17.2 Signals to Observe

- `a`
- `b`
- `y_and`
- `y_or`
- `y_not`
- `y_nand`
- `y_nor`
- `y_xor`
- `y_xnor`

## 17.3 Waveform Review Checklist

- [ ] All four binary combinations are visible.
- [ ] AND is HIGH only for 11.
- [ ] OR is LOW only for 00.
- [ ] NOT changes only when A changes.
- [ ] NAND complements AND.
- [ ] NOR complements OR.
- [ ] XOR is HIGH for unequal inputs.
- [ ] XNOR is HIGH for equal inputs.
- [ ] No unexpected unknown values are present after settling.

> The 10 ns interval is a testbench stimulus interval.
> It does not represent the physical propagation delay
> of a logic gate.

---

# 18. Design Quality Checks

## 18.1 QC Matrix

| Check | Priority | Applicability |
|---|---|---|
| RTL compilation | Critical | Required |
| Functional simulation | Critical | Required |
| Lint | Critical | Required |
| Synthesis | Critical | Required |
| Latch inference | Critical | Required |
| Register inference | Critical | Required |
| Combinational loop check | Critical | Required |
| Multiple driver check | Critical | Required |
| STA | Major | Required |
| LEC | Major | Required |
| GLS | Major | Required |
| Regression | Major | Required |
| Four-state simulation | Major | Required |
| Formal property verification | Minor | Optional |
| Power estimation | Minor | Recommended |
| CDC | — | Not applicable |
| RDC | — | Not applicable |
| Scan insertion | — | Not applicable |
| Combinational ATPG | Low | Optional |
| UPF | — | Out of scope |
| Physical design | Low | Optional |

## 18.2 Priority Definitions

| Priority | Meaning |
|---|---|
| Critical | Fundamental design correctness |
| Major | Engineering quality and implementation confidence |
| Minor | Additional analysis and understanding |
| Low | Optional advanced exploration |

## 18.3 Lint Acceptance Criteria

- No syntax errors.
- No undeclared signals.
- No unintended width mismatches.
- No undriven outputs.
- No multiple drivers.
- No combinational loops.
- No unintended latches.
- All remaining warnings reviewed.

---

# 19. Synthesis Requirements

Synthesis shall be performed using Yosys.

Technology mapping shall use the selected Nangate45
standard-cell library when available.

## 19.1 Expected Hardware

| Resource | Expected result |
|---|---|
| Flip-flops | 0 |
| Latches | 0 |
| Memories | 0 |
| Combinational logic | Present |
| Clock network | Not required |
| Reset network | Not required |

## 19.2 Reports to Review

- Hierarchy report.
- RTL elaboration messages.
- Optimization messages.
- Generic netlist.
- Technology-mapped netlist.
- Cell statistics.
- Estimated cell area.
- Unmapped cells.
- Structural warnings.

## 19.3 Logical Equivalence Checking

The original RTL shall be compared against the generic
synthesized netlist using the current reusable LEC flow.

All required equivalence points shall be proven.

Technology-mapped netlist equivalence requires additional
library-aware verification and is not implied by generic LEC.

## 19.4 Gate-Level Simulation

The functional testbench shall be reused against the generic
zero-delay synthesized netlist.

The current flow does not perform SDF-annotated timing
simulation.

Four-state behaviour may differ after synthesis optimization.
Binary functional correctness remains the primary synthesized
netlist acceptance criterion.

---

# 20. Power Analysis

## 20.1 Objective

Understand estimated power consumption of a small
combinational circuit.

## 20.2 Power Components

| Component | Description |
|---|---|
| Internal power | Energy consumed internally by cells |
| Switching power | Energy associated with charging and discharging loads |
| Leakage power | Static power consumed by cells |
| Total power | Combined estimated power |

## 20.3 Methodology

The initial power estimate shall use OpenSTA and the
technology-mapped netlist.

The current reusable flow uses vectorless power estimation.

Activity-based power estimation may be explored separately
using suitable switching activity information.

No absolute power target is specified for this exercise.

---

# 21. DFT and Testability

## 21.1 Scan Insertion

Scan insertion is not applicable because the design contains
no sequential storage elements.

## 21.2 Controllability

All primary inputs are directly controllable.

## 21.3 Observability

All seven functional outputs are directly observable.

## 21.4 Optional Fault Testing

Combinational stuck-at fault testing may be explored using:

- Stuck-at-0 faults.
- Stuck-at-1 faults.
- Fault activation.
- Fault propagation.
- Fault detection.
- Fault coverage calculation.

The fault-site list and fault model must be explicitly
defined before reporting fault coverage.

Functional truth-table coverage does not automatically prove
coverage of every possible physical fault.

---

# 22. Directory Structure

```text
basic_logic_gates/
├── rtl/
│   └── basic_logic_gates.v
├── tb/
│   └── basic_logic_gates_tb.v
├── constraints/
│   └── basic_logic_gates.sdc
├── config/
│   └── design.yaml
├── filelists/
│   ├── rtl.f
│   └── tb.f
├── docs/
│   ├── specification.md
│   └── diagrams/
│       ├── block_diagram.dot
│       ├── block_diagram.svg
│       ├── microarchitecture.dot
│       └── microarchitecture.svg
└── README.md
```

## 22.1 File Responsibilities

| File | Purpose |
|---|---|
| `rtl/basic_logic_gates.v` | Synthesizable RTL implementation |
| `tb/basic_logic_gates_tb.v` | Self-checking functional testbench |
| `constraints/basic_logic_gates.sdc` | Static timing constraints |
| `config/design.yaml` | Design configuration and QC selection |
| `filelists/rtl.f` | RTL source list |
| `filelists/tb.f` | Verification source list |
| `docs/specification.md` | Engineering specification |
| `docs/diagrams/*.dot` | Editable Graphviz diagram sources |
| `docs/diagrams/*.svg` | Rendered vector diagrams |
| `README.md` | Design overview and usage |

---

# 23. Execution Commands

## 23.1 Repository Root

```bash
cd /workspaces/Verilog-RTL
```

## 23.2 Available Checks

```bash
python3 scripts/run.py practice/basic_logic_gates --list
```

## 23.3 Lint

```bash
python3 scripts/run.py practice/basic_logic_gates --lint
```

## 23.4 Functional Simulation

```bash
python3 scripts/run.py practice/basic_logic_gates --sim
```

## 23.5 Regression

```bash
python3 scripts/run.py practice/basic_logic_gates --regress
```

## 23.6 Synthesis

```bash
python3 scripts/run.py practice/basic_logic_gates --synth
```

## 23.7 Static Timing Analysis

```bash
python3 scripts/run.py practice/basic_logic_gates --sta
```

## 23.8 Logical Equivalence Checking

```bash
python3 scripts/run.py practice/basic_logic_gates --lec
```

## 23.9 Gate-Level Simulation

```bash
python3 scripts/run.py practice/basic_logic_gates --gls
```

## 23.10 Power Estimation

```bash
python3 scripts/run.py practice/basic_logic_gates --power
```

## 23.11 Complete Configured Flow

```bash
python3 scripts/run.py practice/basic_logic_gates --all
```

## 23.12 Output Location

```text
/workspaces/.vlsi-scratch/runs/practice/basic_logic_gates/
```

Each execution creates a timestamped directory.

Typical generated artifacts include:

| Artifact | Location within run |
|---|---|
| Lint log | `lint/verilator.log` |
| Compilation log | `simulation/compile.log` |
| Simulation log | `simulation/simulation.log` |
| Waveform | `simulation/basic_logic_gates.vcd` |
| Regression summary | `regression/summary.txt` |
| Synthesis log | `synthesis/synthesis.log` |
| Generic netlist | `synthesis/generic.v` |
| Mapped netlist | `synthesis/mapped.v` |
| Timing report | `sta/timing.rpt` |
| Equivalence report | `lec/equivalence.log` |
| GLS log | `gls/simulation.log` |
| Power report | `power/power.rpt` |
| Overall summary | `summary.txt` |
| Machine-readable results | `summary.json` |

## 23.13 Regenerate Documentation Diagrams

Run from the design directory.

```bash
dot -Tsvg docs/diagrams/block_diagram.dot \
    -o docs/diagrams/block_diagram.svg

dot -Tsvg docs/diagrams/microarchitecture.dot \
    -o docs/diagrams/microarchitecture.svg
```

---

# 24. Acceptance Criteria

## 24.1 RTL Development

- [ ] RTL implementation completed.
- [ ] Module name matches configuration.
- [ ] All input ports declared correctly.
- [ ] All output ports declared correctly.
- [ ] All seven Boolean functions implemented.
- [ ] No unintended storage elements.
- [ ] No artificial delays.
- [ ] Coding guidelines followed.

## 24.2 Functional Verification

- [ ] Testbench implemented.
- [ ] Golden reference implemented.
- [ ] All binary input combinations verified.
- [ ] All 28 minimum binary comparisons completed.
- [ ] All four-state combinations investigated.
- [ ] All functional mismatches resolved.
- [ ] Waveforms generated and reviewed.
- [ ] Testbench failure mechanism validated.

## 24.3 Design Quality

- [ ] Compilation successful.
- [ ] Lint reviewed.
- [ ] Synthesis successful.
- [ ] No unintended latches.
- [ ] No unintended flip-flops.
- [ ] No combinational loops.
- [ ] Timing constraints reviewed.
- [ ] Timing requirements satisfied.
- [ ] Generic logical equivalence proven.
- [ ] Generic gate-level simulation successful.
- [ ] Power estimate reviewed if enabled.

## 24.4 Documentation

- [ ] Interface specification reviewed.
- [ ] Functional specification reviewed.
- [ ] Architecture diagrams reviewed.
- [ ] Verification results documented.
- [ ] Known limitations documented.
- [ ] Design README updated.
- [ ] Repository catalog refreshed.

---

# 25. Additional Challenges

These are independent supplementary exercises.

## Challenge A — Alternative Modeling Styles

Implement the same functionality using:

1. Gate-level primitives.
2. Dataflow modeling.
3. Behavioral modeling.

Compare functionality, readability and synthesis results.

## Challenge B — Parameterized Logic

Extend the design to support configurable bus widths.

Suggested widths:

- 1 bit.
- 4 bits.
- 8 bits.
- 16 bits.
- 32 bits.

Investigate the difference between bitwise and logical
operations on multi-bit vectors.

## Challenge C — Fault Injection

Introduce one deliberate implementation defect at a time.

Examples:

- Incorrect input connection.
- Incorrect inversion.
- Swapped outputs.
- Output tied to a constant.

Verify that the self-checking testbench detects the defect.

Restore the correct design after each experiment.

---

# 26. Design Review Questions

<details>
<summary><strong>Digital Design</strong></summary>

1. What is combinational logic?
2. What is the difference between combinational and sequential logic?
3. Why does this design not require a clock?
4. Why does this design not require a reset?
5. What is a controlling value?
6. Why are NAND and NOR called universal gates?
7. What is propagation delay?
8. Can combinational logic produce glitches?

</details>

<details>
<summary><strong>Verilog RTL</strong></summary>

1. What hardware does a continuous assignment represent?
2. What is the difference between wire and reg?
3. What is the difference between bitwise and logical operators?
4. What is the difference between reduction and bitwise operators?
5. What happens when a net has multiple drivers?
6. What is an implicit net?
7. What is the purpose of default_nettype?
8. How can a latch be inferred unintentionally?
9. Why is a delay unsuitable for portable synthesizable RTL?

</details>

<details>
<summary><strong>Verification</strong></summary>

1. What is a self-checking testbench?
2. Why should expected results be independently derived?
3. What is the difference between == and ===?
4. What is the difference between != and !==?
5. Why does zero AND X produce zero?
6. Why does one OR X produce one?
7. What is the difference between X and Z?
8. How many binary input combinations exist?
9. How many four-state input combinations exist?
10. Does functional coverage guarantee fault coverage?

</details>

<details>
<summary><strong>Synthesis and Implementation</strong></summary>

1. What is technology mapping?
2. What is a standard cell?
3. Why might synthesis change the gate count?
4. What is a Liberty file?
5. What is a generic netlist?
6. What is a mapped netlist?
7. What is logical equivalence checking?
8. What is gate-level simulation?
9. What is the difference between RTL simulation and GLS?
10. Can the synthesized design differ in four-state behaviour?

</details>

<details>
<summary><strong>Timing, Power and DFT</strong></summary>

1. How can STA be performed without a physical clock?
2. What is a virtual clock?
3. What are input and output delays?
4. What is timing slack?
5. What is the difference between maximum and minimum delay?
6. What contributes to combinational power consumption?
7. What is leakage power?
8. Why is scan insertion unnecessary for this design?
9. Can combinational circuits have manufacturing faults?
10. What is the difference between stuck-at and functional testing?

</details>

---

# 27. Revision History

| Revision | Author | Description |
|---|---|---|
| 1.0 | Anjaneya Medidi | Initial design and verification specification |

---

## References

- [VLSI Mentor — Verilog HDL Labs](https://www.vlsimentor.com/verilog/labs)
- Reference lab: Module 1 — Logic Foundations, Lab 1 — Basic Logic Gates.
- Repository-level RTL development and execution documentation.

---

<div align="center">

**END OF DESIGN SPECIFICATION**

*Design it. Question it. Verify it.*

</div>
