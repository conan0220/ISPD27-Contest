"""Keep the raw metrics used by an already calculated score, for reporting only."""
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import sys

# CSV key, display name, unit, display multiplier, higher is better.
SCENE = (
    ("setup_wns_ns", "Setup WNS", "ps", 1000, True),
    ("setup_tns_ns", "Setup TNS", "ps", 1000, True),
    ("hold_wns_ns", "Hold WNS", "ps", 1000, True),
    ("hold_tns_ns", "Hold TNS", "ps", 1000, True),
    ("dynamic_power_w", "Dynamic Power", "mW", 1000, False),
    ("leakage_power_w", "Leakage Power", "mW", 1000, False),
    ("slew_violation_sum_ps", "Slew violations", "ps", 1, False),
    ("cap_violation_sum_ff", "Capacitance violations", "fF", 1, False),
    ("fanout_violation_sum", "Fanout violations", "", 1, False),
)
PHYSICAL = (
    ("average_displacement_um", "平均位移", "µm", 1, False),
    ("max_global_routing_overflow", "最大 Overflow", "", 1, False),
    ("global_routing_overflow", "總 Overflow", "", 1, False),
)
# Map raw CSV columns to the evaluator's scenario score terms.
SCENE_SCORE_KEYS = {
    "setup_wns_ns": "setup_wns", "setup_tns_ns": "setup_tns",
    "hold_wns_ns": "hold_wns", "hold_tns_ns": "hold_tns",
    "dynamic_power_w": "dynamic_power", "leakage_power_w": "leakage_power",
    "slew_violation_sum_ps": "slew", "cap_violation_sum_ff": "cap", "fanout_violation_sum": "fanout",
}
COLUMNS = tuple(metric[0] for metric in SCENE + PHYSICAL)
EMPTY = "—"
TITLE = "原始數值比較"


def read_snapshot(data, paths):
    snapshot = {}
    for role, path in paths.items():
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != data["inputs"][role]["sha256"]:
            raise ValueError(f"{role} summary does not match this score")
        rows = {}
        for row in csv.DictReader(io.StringIO(raw.decode("utf-8"))):
            if (row["design"], row["scenario"]) != (data["design"], data["configuration"]):
                raise ValueError(f"{role} summary has a different design/configuration")
            corner = row["corner"]
            if corner in rows:
                raise ValueError(f"duplicate corner: {corner}")
            metrics = {key: float(row[key]) for key in COLUMNS}
            if not all(math.isfinite(value) for value in metrics.values()):
                raise ValueError(f"invalid raw metric in {role}/{corner}")
            rows[corner] = metrics
        if rows.keys() != data["scenarios"].keys():
            raise ValueError(f"{role} summary has different corners")
        snapshot[role] = rows
    return snapshot


def show(value, unit, scale, signed=False):
    value = value * scale
    if value == 0:
        value = 0.0
    return format(value, "+.6g" if signed else ".6g") + (f" {unit}" if unit else "")


def compare(value, reference, unit, scale, higher):
    delta = value - reference
    improvement = delta if higher else -delta
    return (show(value, unit, scale), show(reference, unit, scale),
            show(delta, unit, scale, signed=True),
            f"{improvement / abs(reference):+.1%}" if reference else EMPTY)


def comparison_rows(data, run, case, references, scenario_deductions):
    """Return (row, deducted) pairs; deduction is independent of the raw delta."""
    weights = data["config"]["weights"]
    snapshot = data.get("raw_metrics")
    if snapshot is None:
        candidate = run / case / "evaluation" / "summary.csv"
        reference = references / case.replace("_scan", "/scan")
        # Older runs may have retained the exact candidate CSV with --keep-out-dir.
        if candidate.is_file():
            try:
                snapshot = read_snapshot(data, {"baseline": reference / "baseline.csv",
                                                "candidate": candidate,
                                                "reference": reference / "resizer.csv"})
            except (OSError, ValueError, KeyError):
                pass
    rows = []
    if snapshot:
        scene_config = next(data["config"][key] for key in ("scenarios", "scan_scenarios")
                            if key in data["config"] and data["config"][key].keys() == data["scenarios"].keys())
        for scene, info in data["scenarios"].items():
            for key, label, unit, scale, higher in SCENE:
                if key.endswith("_power_w") and info["mode"] != "functional":
                    continue
                value = snapshot["candidate"][scene][key]
                baseline = snapshot["baseline"][scene][key]
                margin = EMPTY
                if key.startswith("hold_"):
                    tolerance = scene_config[scene][key.replace("_ns", "_tolerance_ns")]
                    raw_margin = value + tolerance
                    margin = f"{show(raw_margin, unit, scale, signed=True)}（門檻 {show(-tolerance, unit, scale)}）"
                row = (scene, label, "Baseline", *compare(value, baseline, unit, scale, higher), margin)
                rows.append((row, (scene, SCENE_SCORE_KEYS[key]) in scenario_deductions))
        first_scene = next(iter(data["scenarios"]))
        for key, label, unit, scale, higher in PHYSICAL:
            value = snapshot["candidate"][first_scene][key]
            if key.endswith("displacement_um"):
                kind, ref = "Resizer", snapshot["reference"][first_scene][key]
                deducted = data["components"]["displacement_penalty"] > 0
            else:
                threshold_key = "max" if key.startswith("max_") else "total"
                kind, ref = "門檻", data["config"]["overflow_thresholds"][threshold_key]
                # The overflow normalization denominator is strictly positive.
                deducted = weights[threshold_key + "_overflow"] * max(0.0, value - ref) > 0
            rows.append((("全案", label, kind, *compare(value, ref, unit, scale, higher), EMPTY), deducted))
    for key, label in (("tool_s", "Tool Runtime"), ("flow_s", "Flow Runtime")):
        times = data.get("runtimes", {})
        if key in times and "reference_" + key in times:
            actual, ref = times[key], times["reference_" + key]
            # The evaluator scores tool and flow runtimes separately.
            deducted = ref > 0 and weights[key[:-2] + "_runtime"] * (actual - ref) / ref > 0
            rows.append((("全案", label, "Resizer", *compare(actual, ref, "s", 1, False), EMPTY), deducted))
    return rows, bool(snapshot)


def main():
    score, destination, baseline, candidate, reference = map(Path, sys.argv[1:])
    data = json.loads(score.read_text())
    data["raw_metrics"] = read_snapshot(data, {"baseline": baseline, "candidate": candidate, "reference": reference})
    destination.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
