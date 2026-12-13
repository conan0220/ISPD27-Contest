"""Create and inspect portable, ordered in-process solution bundles."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import sys

ROOT = Path(__file__).resolve().parents[2] / "solutions"
RUNTIME = Path(__file__).with_name("stage_runtime")
EQUIVALENTS = ROOT.parents[1] / "evaluator/third_party/displacement/asap7_equivalent_cell_list.csv"
RESERVED = {"best", "scripts", "SKILL", "solution_template"}


def valid_name(value):
    if value in RESERVED or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", value):
        raise ValueError(f"Invalid or reserved solution name: {value}")
    return value


def solution_path(name):
    path = ROOT / valid_name(name)
    if path.is_symlink() or not path.is_dir() or not (path / "run.sh").is_file():
        raise ValueError(f"No such solution: {name}")
    return path


def source_stages(name):
    path = solution_path(name)
    # A developer can opt an existing solution into composition with stage.tcl.
    if (path / "stage.tcl").is_file():
        return [(name, path / "stage.tcl")]
    manifest = path / "pipeline.json"
    if not manifest.is_file():
        raise ValueError(f"{name} is standalone-only; it has no stage.tcl or pipeline.json")
    data = json.loads(manifest.read_text())
    if data.get("version") != 1 or not data.get("stages"):
        raise ValueError(f"Unsupported or empty pipeline: {name}")
    items = []
    for record in data["stages"]:
        relative = record["file"]
        if not re.fullmatch(r"stages/[0-9]+\.tcl", relative):
            raise ValueError(f"Invalid stage file in {name}: {relative}")
        items.append((valid_name(record["name"]), path / relative))
    return items


def create(name, sources):
    dest = ROOT / valid_name(name)
    if dest.exists() or dest.is_symlink():
        raise ValueError(f"Already exists: {name}")
    stages = [stage for source in sources for stage in source_stages(source)]
    with tempfile.TemporaryDirectory(prefix=".create_solution.", dir=ROOT) as scratch:
        work = Path(scratch) / name
        work.mkdir()
        shutil.copytree(RUNTIME, work / "runtime")
        shutil.copyfile(EQUIVALENTS, work / "runtime" / EQUIVALENTS.name)
        shutil.copy2(work / "runtime/run.sh", work / "run.sh")
        (work / "runtime/run.sh").unlink()
        (work / "stages").mkdir()
        records = []
        for i, (label, origin) in enumerate(stages or [(name, None)], 1):
            rel = f"stages/{i:03}.tcl"
            content = origin.read_bytes() if origin else (
                "# Implement your optimization here; the design is already loaded.\n"
                "# See contestant_tools/STAGE_API.md for shared stage functions.\n"
            ).encode()
            (work / rel).write_bytes(content)
            records.append({"name": label, "file": rel})
        (work / "pipeline.json").write_text(json.dumps({"version": 1, "stages": records}, indent=2) + "\n")
        (work / "solution.md").write_text(
            f"# {name}\n\n"
            "## 定義問題情境\n\n"
            "<!-- 說明用哪些可量測的電路特徵判斷瓶頸，可附上小電路示意圖。 -->\n\n"
            "## 設計對應解法\n\n"
            "<!-- 說明各情境對應的候選操作與主要流程。 -->\n\n"
            "**Stage 順序**："
            + " → ".join(record["name"] for record in records)
            + "\n\n## 解法的接受條件\n\n"
            "<!-- 依情境說明優化目標、接受門檻及硬性限制；評測結果留在 report.md。 -->\n",
            encoding="utf-8",
        )
        # GNU mv -nT never replaces a destination created by a competing invocation.
        subprocess.run(["mv", "-nT", "--", str(work), str(dest)], check=True)
        if work.exists():
            raise ValueError(f"Already exists: {name}")
    print(f"Created: {dest}")
    print(f"Edit: {dest / 'stages'}")
    print(f"Document: {dest / 'solution.md'}")


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    create_cmd = commands.add_parser("create")
    create_cmd.add_argument("-s", required=True)
    create_cmd.add_argument("--stages", nargs="+", default=[])
    commands.add_parser("list")
    commands.add_parser("show").add_argument("name")
    args = parser.parse_args()
    if args.command == "create":
        create(args.s, args.stages)
    elif args.command == "list":
        for path in sorted(ROOT.iterdir()):
            if path.name not in RESERVED and path.is_dir() and not path.is_symlink() and (path / "run.sh").is_file():
                print(path.name)
    else:
        path = solution_path(args.name)
        print(path.name)
        if (path / "stage.tcl").is_file() or (path / "pipeline.json").is_file():
            for i, (label, file) in enumerate(source_stages(args.name), 1):
                version = hashlib.sha256(file.read_bytes()).hexdigest()[:12]
                print(f"{i:2}. {label}  {version}  {file.relative_to(ROOT)}")
        else:
            print("Standalone only (run.sh)")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(2)
