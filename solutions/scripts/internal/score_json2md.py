#!/usr/bin/env python3
"""Render provisional evaluator results without changing their scoring rules."""
import argparse
import hashlib
import html
import json
import math
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

from raw_metrics import TITLE, comparison_rows

REFERENCES = Path(__file__).resolve().parents[3] / 'evaluator/reference_results'

CASES = ("aes", "aes_scan", "jpeg", "jpeg_scan", "nyuzi", "coralnpu")
PPA = ("setup_tns", "setup_wns", "dynamic_power", "leakage_power")
HOLD = ("hold_tns", "hold_wns")
ERC = ("slew", "cap", "fanout")
GLOBAL = ("runtime_penalty", "displacement_penalty", "overflow_penalty")
ELIGIBLE = "design_and_runtime_checks_passed"


def num(value):
    if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value):
        raise ValueError("Expected a finite number")
    return value


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-10)


def fmt(value):
    return f"{0.0 if value == 0 else value:+.6f}"


def paint(value, active=True):
    color = "#c62828" if value < 0 else "#08783f" if value > 0 else "#6b7280"
    if not active:
        color = "#6b7280"
    suffix = "" if active else "（不計分）"
    return f'<span style="color:{color}">{fmt(value)}{suffix}</span>'


SCENARIO_GROUPS = (
    ("Setup", PPA[:2], "weight"),
    ("Power", PPA[2:], "weight"),
    ("Hold", HOLD, "hold_weight"),
    ("ERC", ERC, "weight"),
)
GLOBAL_LABELS = dict(zip(GLOBAL, ("Runtime", "Displacement", "Overflow")))
METRIC_NAMES = {
    "setup_tns": "TNS", "setup_wns": "WNS", "hold_tns": "TNS", "hold_wns": "WNS",
    "dynamic_power": "Dynamic", "leakage_power": "Leakage",
    "slew": "Slew", "cap": "Capacitance", "fanout": "Fanout",
}


def cell(value):
    return html.escape(str(value)).replace("|", "&#124;").replace(chr(10), " ").replace(chr(13), " ")


def details_link(case, label=None, content=None):
    slug = case.replace("_", "-")
    anchor = slug if label is None else f"{slug}-{label.lower()}"
    return f"[{content or label or slug}](#{anchor})"


def breakdown(entry):
    _, _, globals_, _, detail = entry
    per_scene = {
        label: {scene: math.fsum(rows[key][3] for key in keys)
                for scene, (_, rows) in detail.items()}
        for label, keys, _ in SCENARIO_GROUPS
    }
    components = {label: math.fsum(values.values()) for label, values in per_scene.items()}
    components.update({GLOBAL_LABELS[key]: value for key, value in globals_.items()})
    worst = min(components, key=components.__getitem__)
    return components, per_scene, worst if components[worst] < 0 else None


def scenario_hint(values):
    deductions = {scene: -value for scene, value in values.items() if value < 0}
    if not deductions:
        return "-"
    main = max(deductions, key=deductions.__getitem__)
    # Compare negative contributions only, so gains elsewhere cannot inflate a scene's share.
    if deductions[main] > math.fsum(deductions.values()) / 2:
        return cell(main)
    return "扣分分散在多個 scenario"


def describe_points(value):
    amount = f"{abs(value):.6f}"
    if amount == "0.000000":
        return "不加不扣分"
    verb = "扣了" if value < 0 else "加了"
    return f"{verb} **{amount} 分**"


def impact_share(value, magnitude):
    return f"{abs(value) / magnitude:.1%}" if magnitude else "—"


def table(lines, columns, rows):
    lines.extend(["| " + " | ".join(columns) + " |",
                  "| " + " | ".join("---" for _ in columns) + " |"])
    lines.extend("| " + " | ".join(map(str, row)) + " |" for row in rows)
    lines.append("")


def unpack(data, allow_reference=False):
    expected = "unverified_dummy" if allow_reference else ELIGIBLE
    if data["eligibility"] != expected or data["higher_is_better"] is not True:
        raise ValueError("Not an eligible evaluator score")
    score = num(data["score"])
    metrics = data["config"]["weights"]
    global_items = {key: -num(data["components"][key]) for key in GLOBAL}
    detail, subtotals, sums = {}, {}, {key: [] for key in ("ppa", "hold_penalty", "erc_penalty")}
    for scene, entry in data["scenarios"].items():
        rows = {}
        for keys, wkey, sign, group in (
            (PPA, "weight", 1, "ppa"),
            (HOLD, "hold_weight", -1, "hold_penalty"),
            (ERC, "weight", -1, "erc_penalty"),
        ):
            weight = num(entry[wkey])
            terms = [num(entry["weighted_terms"][key]) for key in keys]
            sums[group].append(weight * math.fsum(terms))
            for key, term in zip(keys, terms):
                active = weight != 0 and num(metrics[key]) != 0
                if key.endswith("_power") and entry["mode"] != "functional":
                    active = False
                rows[key] = (metrics[key], term, weight, sign * weight * term, active)
        detail[scene] = (entry, rows)
        subtotals[scene] = math.fsum(row[3] for row in rows.values())
    if not detail:
        raise ValueError("No MCMM scenarios")
    for key, values in sums.items():
        if not close(math.fsum(values), num(data["components"][key])):
            raise ValueError(f"MCMM breakdown does not reconcile: {key}")
    mcmm = math.fsum(subtotals.values())
    if not close(math.fsum([mcmm, *global_items.values()]), score):
        raise ValueError("Scenario and global contributions do not reconcile with score")
    return score, mcmm, global_items, subtotals, detail


def score_directory(result):
    for name in ("data", "scores"):
        path = result / name
        if path.is_dir():
            return path
    return result / "score_for_ai"


def selected_cases(result, requested):
    info = result / "run_info.txt"
    if not requested and info.is_file():
        for line in info.read_text(encoding="utf-8").splitlines():
            if line.startswith("cases="):
                requested = line[6:].split()
                break
    if not requested:
        if info.is_file():
            return CASES
        available = tuple(case for case in CASES if (score_directory(result) / f"{case}_score.json").is_file())
        return available or CASES
    cases = tuple(case.replace("/", "_") for case in requested)
    if len(set(cases)) != len(cases) or any(case not in CASES for case in cases):
        raise ValueError("Invalid or duplicate case names")
    return cases


def verify_reference(data, case, reference_kind):
    source = REFERENCES / case.replace("_scan", "/scan")
    candidate = "baseline.csv" if reference_kind == "baseline" else "resizer.csv"
    for role, filename in (("baseline", "baseline.csv"), ("reference", "resizer.csv"), ("candidate", candidate)):
        if data["inputs"][role]["sha256"] != hashlib.sha256((source / filename).read_bytes()).hexdigest():
            raise ValueError(f"{role} does not match the official reference CSV")
    runtimes = json.loads((source / "runtimes.json").read_text(encoding="utf-8"))
    for key in ("tool_s", "flow_s"):
        ref = runtimes["reference_" + key]
        if data["runtimes"][key] != ref or data["runtimes"]["reference_" + key] != ref:
            raise ValueError("Reference score must use the official Resizer runtime as the neutral value")


def render(result, output=None, requested=None, reference_kind=None):
    directory = score_directory(result)
    cases, errors, raw_data = {}, {}, {}
    selected = selected_cases(result, requested)
    for case in selected:
        path = directory / f"{case}_score.json"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if reference_kind:
                verify_reference(data, case, reference_kind)
            cases[case] = unpack(data, allow_reference=reference_kind is not None)
            raw_data[case] = data
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as err:
            errors[case] = str(err) if path.exists() else "No eligible score"
    values = {case: entry[0] for case, entry in cases.items()}
    summaries = {case: breakdown(entry) for case, entry in cases.items()}
    ordered = sorted(cases, key=values.__getitem__)
    total = math.fsum(values.values())
    full_run = len(selected) == len(CASES)
    if errors:
        total_label = "已完成案例小計（有案例未取得分數）"
    elif full_run:
        total_label = "六案總分"
    else:
        total_label = "指定案例小計（非六案總分）"
    lines = ["# 跑分報表", "", f"Run: {cell(result.name)}", "",
             f"**{total_label}: {fmt(total) if values else 'N/A'}** ({len(cases)}/{len(selected)})", "",
             "內部比較，每案權重為 1。紅色是扣分、綠色是加分、灰色是零分或不計分。", "",
             "**分數單位：**所有分數欄都已換算成總分點數，權重與正負號已計入。不用再乘權重，也不要跨表重複加總。", "",
             "全案項目包含 Runtime、Displacement 和 Overflow。", "",
             "**影響占比**＝該項分數絕對值 ÷ 同表同層級分數的絕對值總和。不計入合計欄；全為零時顯示 —。占比只比較影響大小，不是淨分數占比。", "",
             "## 總覽", "",
             "總分＝各 case 分數加總（每案權重 1）。", ""]
    overview = []
    case_magnitude = math.fsum(abs(score) for score in values.values())
    for case in ordered:
        components, per_scene, worst = summaries[case]
        bottleneck = ("**" + details_link(case, worst, f"{worst} {paint(components[worst])}") + "**"
                      if worst else "-")
        hint = scenario_hint(per_scene[worst]) if worst in per_scene else "-"
        overview.append((details_link(case), paint(values[case]), impact_share(values[case], case_magnitude), bottleneck, hint, "PASS"))
    overview.extend((case.replace("_", "-"), "N/A", "—", "-", "-", f"FAILED: {cell(errors[case])}")
                    for case in selected if case in errors)
    table(lines, ("Case", "分數", "影響占比", "最大扣分項", "主要扣分 scenario", "狀態"), overview)

    for case in ordered:
        score, mcmm, global_items, subtotals, detail = cases[case]
        components, per_scene, worst = summaries[case]
        display = case.replace("_", "-")
        lines.extend([f"## {display}", "",
                      f"**Case 分數：{fmt(score)}**", "",
                      f"MCMM {describe_points(mcmm)}，全案項目 {describe_points(math.fsum(global_items.values()))}。", ""])
        lines.extend(["Case 分數＝Setup ＋ Power ＋ Hold ＋ ERC ＋ Runtime ＋ Displacement ＋ Overflow。前四項各自加總所有 scenario，後三項各計一次。", ""])
        breakdown_rows = []
        component_magnitude = math.fsum(abs(value) for value in components.values())
        for label, value in components.items():
            shown = paint(value)
            breakdown_rows.append((details_link(case, label), f"**{shown}**" if label == worst else shown,
                                   impact_share(value, component_magnitude),
                                   scenario_hint(per_scene[label]) if label in per_scene and value < 0 else "-"))
        table(lines, ("Component", "加權貢獻", "影響占比", "主要扣分 scenario"), breakdown_rows)
        lines.extend([f"### {display} MCMM", "", "每列總貢獻＝該 scenario 的 Setup ＋ Power ＋ Hold ＋ ERC 小計。所有列加總就是 MCMM 小計。", ""])
        scenario_magnitude = math.fsum(abs(value) for value in subtotals.values())
        table(lines, ("Scenario", "Mode", "Setup / Power / ERC weight", "Hold weight", "總貢獻", "影響占比"),
              [(cell(scene), cell(entry["mode"]), f'{entry["weight"]:.6f}', f'{entry["hold_weight"]:.6f}',
                paint(subtotals[scene]), impact_share(subtotals[scene], scenario_magnitude)) for scene, (entry, _) in detail.items()])
        for label, keys, weight_key in SCENARIO_GROUPS:
            lines.extend([f"### {display} {label}", "",
                          "Metric 權重：" + ", ".join(
                              f"{METRIC_NAMES[key]} {next(iter(detail.values()))[1][key][0]:.6g}"
                              for key in keys) + ".", ""])
            sign = "−" if label in {"Hold", "ERC"} else ""
            subtotal = " ＋ ".join(METRIC_NAMES[key] for key in keys)
            normalized = {
                "Setup": "（candidate slack − baseline slack）÷ abs(baseline slack ＋ ε)",
                "Power": "（baseline 功耗 − candidate 功耗）÷ baseline 功耗；僅 functional scenario 計分",
                "Hold": "max(0, 違規量 − 容許值) ÷（容許值 ＋ ε），其中違規量＝max(0, −candidate slack)",
                "ERC": "（candidate 違規總量 − baseline 違規總量）÷（baseline 違規總量 ＋ ε）",
            }[label]
            lines.extend([f"各 metric 欄＝{sign}Scenario 權重 × Metric 權重 × 正規化計分值。本列合計＝{subtotal}。",
                          f"正規化計分值＝{normalized}。", ""])
            metric_magnitude = math.fsum(abs(rows[key][3]) for _, rows in detail.values()
                                         for key in keys if rows[key][4])
            lines.extend(["各 metric 分數後的括號為全表影響占比，分母不含本列合計與不計分項目。", ""])
            table(lines, ("Scenario", "Mode", "Scenario 權重", *(METRIC_NAMES[key] for key in keys),
                          "本列合計"),
                  [(cell(scene), cell(info["mode"]), f"{info[weight_key]:.6f}",
                    *(paint(rows[key][3], rows[key][4]) +
                      (f" ({impact_share(rows[key][3], metric_magnitude)})" if rows[key][4] else "")
                      for key in keys),
                    paint(per_scene[label][scene]))
                   for scene, (info, rows) in detail.items()])
        for key, value in global_items.items():
            label = GLOBAL_LABELS[key]
            formula = {
                "Runtime": "Runtime 貢獻＝−Σ〔權重 ×（candidate 秒數 − Resizer 秒數）÷ Resizer 秒數〕，加總 tool 與 flow 兩項。",
                "Displacement": "Displacement 貢獻＝−權重 ×（candidate 平均位移 − Resizer 平均位移）÷（Resizer 平均位移 ＋ ε）。",
                "Overflow": "Overflow 貢獻＝−Σ〔權重 × max(0, candidate overflow − 門檻) ÷ max(1, 門檻 ＋ ε)〕，加總最大與總 overflow 兩項。",
            }[label]
            lines.extend([f"### {display} {label}", "", formula, ""])
            table(lines, ("全案項目（只計一次）", "加權貢獻"), [(label, paint(value))])
        lines.extend([f"### {display} {TITLE}", "",
                      "差值＝實際值 − 比較值。改善率＝往較好方向的差值 ÷ 比較值的絕對值；正值代表改善，比較值為零不算百分比。", ""])
        scenario_deductions = {(scene, key) for scene, (_, metrics) in detail.items()
                               for key, (_, _, _, points, active) in metrics.items()
                               if active and points < 0}
        shown_data = raw_data[case]
        if reference_kind == "baseline":
            shown_data = {**shown_data, "runtimes": {}}
        raw_rows, has_snapshot = comparison_rows(shown_data, result, case, REFERENCES,
                                                 scenario_deductions)
        if not has_snapshot:
            lines.extend(["這次跑分未保留可核對的原始 metrics；下表只列分數檔內已保存的 Runtime。", ""])
        else:
            lines.extend(["Hold 門檻餘裕為負表示超出容許值。Setup／Hold 使用 evaluator 匯出的 slack（非違規記為 0）；Scan 模式不列功耗。", ""])
        if raw_rows:
            lines.extend(["「實際值」標紅表示該 metric 的加權貢獻為負（拉低總分），不單看改善率。", ""])
            formatted = []
            for row, deducted in raw_rows:
                escaped = [cell(item) for item in row]
                if deducted:
                    escaped[3] = f'<span style="color:#c62828">{escaped[3]}</span>'
                formatted.append(escaped)
            table(lines, ("Scenario", "Metric", "基準來源", "實際值", "比較值", "差值", "改善率", "Hold 門檻餘裕"),
                  formatted)
    if reference_kind:
        title = "Baseline" if reference_kind == "baseline" else "Official Resizer"
        timing = ("未提供 baseline 的 tool/flow runtime；Runtime 計分設為中性，明細不列假設值。"
                  if reference_kind == "baseline" else "Runtime 使用主辦方量測的數據，與自身相比不加不扣分。")
        lines[0] = f"# {title} 官方參考成績"
        lines[4:4] = ["來源：主辦方提供的參考 CSV 與暫定評分設定。僅供比較，沒有重新評測或核發提交認證。",
                      "", timing, ""]
    if output is None:
        output = result / "report.md"
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent, delete=False) as temp:
        temp.write("\n".join(lines).rstrip() + "\n")
        tmp = Path(temp.name)
    tmp.replace(output)
    return 1 if errors else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run_directory", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("-c", "--cases", nargs="+")
    parser.add_argument("--reference-kind", choices=("baseline", "official_resizer"),
                        help="Render a verified organizer reference CSV archive, not a submission")
    args = parser.parse_args()
    if not score_directory(args.run_directory).is_dir():
        parser.error("run_directory is missing data/ (or legacy scores/ or score_for_ai/)")
    try:
        sys.exit(render(args.run_directory, args.output, args.cases, args.reference_kind))
    except ValueError as exc:
        parser.error(str(exc))
