from common.utils import execute


def run(ctx):
    d = ctx.directory("synthesis")
    lib = ctx.liberty()

    reads = "\n".join(
        f'read_verilog -sv "{p}"' for p in ctx.rtl
    )

    script = f"""
{reads}

hierarchy -check -top {ctx.top}

proc
opt
check -assert

synth -top {ctx.top} -noabc

check -assert

write_verilog -noattr generic.v
write_json generic.json

dfflibmap -liberty "{lib}"
abc -liberty "{lib}"

clean

stat -liberty "{lib}"

write_verilog -noattr -noexpr -nodec mapped.v
write_json mapped.json
"""

    (d / "synthesis.ys").write_text(script)

    execute(
        ["yosys", "-s", "synthesis.ys"],
        d, "synthesis.log"
    )

    for name in ("generic.v", "mapped.v", "mapped.json"):
        p = d / name

        if not p.is_file() or not p.stat().st_size:
            raise RuntimeError(f"Missing output: {p}")

    print("  Mapped netlist:", ctx.netlist)
    print("  Liberty:", lib)
