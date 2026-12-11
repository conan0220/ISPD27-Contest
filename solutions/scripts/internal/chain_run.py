"""Internal resumed-run validation, staging and reporting. Never issues contest scores."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import shutil
import sys

CASES = ("aes", "aes/scan", "jpeg", "jpeg/scan", "nyuzi", "coralnpu")
TIMING = ("setup_wns_ns", "setup_tns_ns", "hold_wns_ns", "hold_tns_ns",
          "setup_violating_endpoints", "hold_violating_endpoints",
          "dynamic_power_w", "leakage_power_w",
          "slew_violation_sum_ps", "cap_violation_sum_ff", "fanout_violation_sum")
PHYSICAL = ("average_displacement_um", "max_global_routing_overflow",
            "global_routing_overflow", "area_um2")


def flat(case):
    return case.replace("/", "_")


def obj(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path):
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
        return h.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value):
    require(type(value) in (int, float) and math.isfinite(value) and value >= 0,
            "Invalid tool/evaluator runtime")
    return value


def design_paths(case_dir, case):
    stem = flat(case)
    return {k: case_dir / "tool" / (stem + ext)
            for k, ext in (("INPUT_DEF", ".def"), ("INPUT_VERILOG", ".v"))}


def selected_cases(root):
    manifest = root / "run.json"
    if manifest.is_file():
        cases = obj(manifest)["cases"]
        require(isinstance(cases, list) and cases and set(cases) <= set(CASES)
                and len(set(cases)) == len(cases), "Invalid source run case list")
        return cases
    # Older runs have no manifest; the report lists even cases which failed.
    report = (root / "report.md").read_text(encoding="utf-8")
    return [c for c in CASES if any(
        line.startswith((f"| [{flat(c).replace('_', '-')}](#", f"| {flat(c).replace('_', '-')} |"))
        for line in report.splitlines())]


def validated(case_dir, case):
    ev = case_dir / "evaluation"
    require(case_dir.is_dir() and not case_dir.is_symlink(),
            f"{case}: missing retained case directory; run without --no-keep-out-dir")
    record, legal, cfg = (obj(ev / f) for f in
                          ("runtime_validation.json", "legality.json", "run_config.json"))
    require(cfg["BENCHMARK"] == case and legal["design"] == case,
            f"{case}: benchmark does not match the source artifacts")
    require(record["passed"] is True and legal["runtime_measured"] is True
            and legal["complete_contest_legality"] is True
            and legal["design_legality_passed"] is True,
            f"{case}: source did not pass legality/runtime validation")
    for file in ("summary.csv", "run_config.json", "runtime_validation.json", "evaluation_runtime.json"):
        require(sha(ev / file) == legal["files_sha256"][file], f"{case}: changed {file}")
    for key, path in design_paths(case_dir, case).items():
        require(path.is_file() and not path.is_symlink(), f"{case}: missing {path.name}")
        require(sha(path) == record["input_sha256"][key], f"{case}: changed {path.name}")
    return record, ev / "summary.csv"


def preflight(root, requested):
    cases = selected_cases(root)
    require(cases, "No cases found in source run")
    require(set(requested) <= set(cases), "Requested case not in source run")
    cases = requested or cases
    for case in cases:
        record, _ = validated(root / flat(case), case)
        source_time(root, case, record)
    print("\n".join(cases))


def prepare(root, case, official, staged, data):
    record, summary = validated(root / flat(case), case)
    shutil.copytree(official, staged, ignore=shutil.ignore_patterns(
        "input.def", "input.def.gz", "input.v", "input.v.gz"))
    for (key, path), filename in zip(design_paths(root / flat(case), case).items(),
                                     ("input.def", "input.v")):
        dst = staged / filename
        shutil.copyfile(path, dst)
        require(sha(dst) == record["input_sha256"][key], f"{case}: source changed during staging")
    target = data / (flat(case) + "_parent.csv")
    shutil.copyfile(summary, target)
    require(sha(target) == obj(summary.parent / "legality.json")["files_sha256"]["summary.csv"],
            f"{case}: source summary changed during staging")
    write(staged / ".continuation-input.json", {"tool_s": source_time(root, case, record),
                                                "sha256": record["input_sha256"]})


def source_time(root, case, record):
    tool = number(record["tool_s"])
    manifest_path = root / "run.json"
    if manifest_path.is_file() and obj(manifest_path)["mode"] == "continuation":
        parent = obj(root / "data" / (flat(case) + "_continuation.json"))
        require(parent["case"] == case and parent["output_sha256"] == record["input_sha256"]
                and parent["additional_tool_s"] == tool,
                f"{case}: predecessor cumulative runtime does not match retained artifacts")
        require(math.isclose(number(parent["cumulative_tool_s"]),
                             math.fsum((number(parent["source_tool_s"]), tool))),
                f"{case}: invalid predecessor cumulative runtime")
        tool = parent["cumulative_tool_s"]
    return tool

def collect(case, out, staged, data):
    record, summary = validated(out, case)
    source = obj(staged / ".continuation-input.json")
    tool = number(record["tool_s"])
    evaluation = number(obj(summary.parent / "evaluation_runtime.json")["evaluation_wall_seconds"])
    shutil.copyfile(summary, data / (flat(case) + "_summary.csv"))
    shutil.copyfile(summary.parent / "legality.json", data / (flat(case) + "_legality.json"))
    write(data / (flat(case) + "_continuation.json"), {
        "case": case, "status": "internal_experiment", "source_tool_s": source["tool_s"],
        "additional_tool_s": tool, "cumulative_tool_s": math.fsum((source["tool_s"], tool)),
        "evaluation_s": evaluation, "source_sha256": source["sha256"],
        "output_sha256": record["input_sha256"],
    })


def rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        records = list(csv.DictReader(stream))
    result = {r["corner"]: r for r in records}
    require(records and len(result) == len(records), f"Invalid scenario rows in {path.name}")
    return result


def fmt(row, k):
    return f"{float(row[k]):.7g}" if row is not None else "—"


def report(run, refs):
    info = obj(run / "run.json")
    source = info["source"]
    data = run / "data"
    lines = ["# 接續優化報表", "", f"來源：`{source['solution']}/{source['run']}`　→　執行：`{info['solution']}`", "",
             "**內部實驗，不納入 best。** 不將評測耗時算進 solver runtime，也不產生正式總分。", "",
             "| Case | 狀態 | A 工具時間（s） | 新增 B（s） | 累計（s） | 本次評測（s） |",
             "|---|---|---:|---:|---:|---:|"]
    comparisons = []
    for case in info["cases"]:
        key = flat(case)
        path = data / (key + "_continuation.json")
        if path.is_file():
            result = obj(path)
            fields = ("source_tool_s", "additional_tool_s", "cumulative_tool_s", "evaluation_s")
            lines.append(f"| {case} | PASS | " + " | ".join(f"{result[k]:.3f}" for k in fields) + " |")
            comparisons.append(case)
        else:
            lines.append(f"| {case} | FAIL／未取得結果 | — | — | — | — |")
    for case in comparisons:
        key = flat(case)
        before = rows(data / (key + "_parent.csv"))
        after = rows(data / (key + "_summary.csv"))
        require(before.keys() == after.keys(), f"{case}: source/candidate scenarios differ")
        references = [rows(path) if path.is_file() else {} for path in
                      (refs / case / "baseline.csv", refs / case / "resizer.csv")]
        lines += ["", f"## {case}", "",
                  "B − A 為原始數值差，不是分數。WNS/TNS 越接近 0 越好；功耗及違規量越低越好。", "",
                  "| Scenario | Metric | A | B | B − A | 官方 baseline | 官方 Resizer |",
                  "|---|---|---:|---:|---:|---:|---:|"]
        first = next(iter(after))
        for scene in after:
            for metric in TIMING + (PHYSICAL if scene == first else ()):
                delta = float(after[scene][metric]) - float(before[scene][metric])
                label = "全案" if metric in PHYSICAL else scene
                lines.append(f"| {label} | {metric} | {fmt(before[scene], metric)} | "
                             f"{fmt(after[scene], metric)} | {delta:+.7g} | "
                             + " | ".join(fmt(ref.get(scene), metric) for ref in references) + " |")
    (run / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="command", required=True)
    p = cmd.add_parser("preflight")
    p.add_argument("source", type=Path)
    p.add_argument("cases", nargs="*")
    p = cmd.add_parser("manifest")
    p.add_argument("run", type=Path)
    p.add_argument("solution")
    p.add_argument("source_solution")
    p.add_argument("source_run")
    p.add_argument("cases", nargs="+")
    p = cmd.add_parser("prepare")
    p.add_argument("source", type=Path)
    p.add_argument("case", choices=CASES)
    for field in ("official", "staged", "data"):
        p.add_argument(field, type=Path)
    p = cmd.add_parser("collect")
    p.add_argument("case", choices=CASES)
    for field in ("out", "staged", "data"):
        p.add_argument(field, type=Path)
    p = cmd.add_parser("report")
    p.add_argument("run", type=Path)
    p.add_argument("refs", type=Path)
    a = parser.parse_args()
    try:
        if a.command == "preflight":
            preflight(a.source, a.cases)
        elif a.command == "manifest":
            write(a.run / "run.json", {"mode": "continuation" if a.source_run else "standalone",
                                      "solution": a.solution, "run": a.run.name, "cases": a.cases,
                                      "source": ({"solution": a.source_solution, "run": a.source_run}
                                                 if a.source_run else None)})
        elif a.command == "prepare":
            prepare(a.source, a.case, a.official, a.staged, a.data)
        elif a.command == "collect":
            collect(a.case, a.out, a.staged, a.data)
        elif a.command == "report":
            report(a.run, a.refs)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.exit(2, f"Continuation {a.command}: {exc}\n")


if __name__ == "__main__":
    main()
