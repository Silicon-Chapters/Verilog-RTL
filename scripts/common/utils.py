from pathlib import Path
from datetime import datetime
import subprocess
import shutil
import yaml
import os
import re

ROOT = Path(__file__).resolve().parents[2]
TOOLS = Path("/workspaces/.vlsi-tools")
SCRATCH = Path("/workspaces/.vlsi-scratch/runs")


class NotConfigured(Exception):
    pass


class Context:

    def __init__(self, design):

        relative = Path(design)

        # Support execution from inside a design directory
        if relative == Path("."):
            current = Path.cwd().resolve()

            if not current.is_relative_to(ROOT):
                raise ValueError("Outside repository")

            relative = current.relative_to(ROOT)

        # Validate repository-relative paths
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Invalid design path")

        if not relative.parts:
            raise ValueError("Specify a design directory")

        if relative.parts[0] == "scripts":
            raise ValueError("Scripts directory is not a design")

        current = ROOT

        for part in relative.parts:

            if not re.fullmatch(r"[A-Za-z0-9_]+", part):
                raise ValueError(f"Invalid directory name: {part}")

            current = current / part

            if current.is_symlink():
                raise ValueError(f"Symlink not permitted: {current}")

        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", relative.name):
            raise ValueError("Invalid design module name")

        self.base = current.resolve()

        if not self.base.is_relative_to(ROOT):
            raise ValueError("Design outside repository")

        if not self.base.is_dir():
            raise FileNotFoundError(f"Design not found: {self.base}")

        self.design = relative.as_posix()
        self.design_name = relative.name

        design = self.design

        cfg = self.base / "config/design.yaml"

        if not cfg.is_file():
            raise FileNotFoundError(cfg)

        self.cfg = yaml.safe_load(cfg.read_text())

        self.top = self.cfg["top"]
        self.tb_top = self.cfg["tb_top"]

        for name in (self.top, self.tb_top):
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
                raise ValueError("Invalid module name")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

        self.out = SCRATCH / design / timestamp
        self.out.mkdir(parents=True, exist_ok=False)

        self.rtl = self.filelist("rtl_filelist")
        self.tb = self.filelist("tb_filelist")

        self.sdc = self.resolve(self.cfg["constraints"])

        self.netlist = self.out / "synthesis" / "mapped.v"
        self.generic = self.out / "synthesis" / "generic.v"

    def resolve(self, name):
        p = (self.base / name).resolve()
        if not p.is_relative_to(self.base):
            raise ValueError(f"Path outside design: {p}")
        return p

    def filelist(self, key):
        f = self.resolve(self.cfg[key])
        result = []

        for line in f.read_text().splitlines():
            line = line.strip()

            if not line or line.startswith(("#", "//")):
                continue

            p = self.resolve(line)

            if not p.is_file():
                raise FileNotFoundError(p)

            result.append(str(p))

        if not result:
            raise ValueError(f"Empty filelist: {f}")

        return result

    def directory(self, stage):
        d = self.out / stage
        d.mkdir(parents=True, exist_ok=True)
        return d

    def liberty(self):
        configured = self.cfg.get("liberty") or os.getenv("VLSI_LIBERTY")

        if configured:
            p = Path(configured).expanduser().resolve()
            if p.is_file():
                return p
            raise NotConfigured(f"Liberty not found: {p}")

        if self.cfg.get("technology") != "nangate45":
            raise NotConfigured("Specify liberty in design.yaml")

        name = "NangateOpenCellLibrary_typical.lib"

        for root in (TOOLS, Path("/workspaces/.vlsi-scratch")):
            if root.exists():
                for p in root.rglob(name):
                    if p.is_file():
                        return p.resolve()

        raise NotConfigured("Nangate45 Liberty not found")


def execute(command, directory, logfile):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)

    if not shutil.which(command[0]):
        raise NotConfigured(f"Missing executable: {command[0]}")

    log = directory / logfile

    print("  Executing:", " ".join(map(str, command)))

    with log.open("w") as stream:
        result = subprocess.run(
            list(map(str, command)),
            cwd=directory,
            stdout=stream,
            stderr=subprocess.STDOUT
        )

    if result.returncode != 0:
        tail = log.read_text(errors="replace").splitlines()[-15:]
        print("\n".join(tail))
        raise RuntimeError(f"Exit {result.returncode}: {log}")

    return log
