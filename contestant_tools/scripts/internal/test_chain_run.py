import contextlib
import csv
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import chain_run as ch

SCRIPTS = Path(__file__).resolve().parents[1]
STAMP = "20261211T162935"


def fixture(case_dir, case, time=12.0, value=-1):
    stem = ch.flat(case)
    ev = case_dir / "evaluation"
    ev.mkdir(parents=True)
    (case_dir / "tool").mkdir()
    for path in ch.design_paths(case_dir, case).values():
        path.write_text(f"optimized-{path.name}", encoding="utf-8")
    hashes = {k: ch.sha(p) for k, p in ch.design_paths(case_dir, case).items()}
    ch.write(ev / "runtime_validation.json", {"passed": True, "tool_s": time, "flow_s": time + 2,
                                              "input_sha256": hashes})
    ch.write(ev / "run_config.json", {"BENCHMARK": case})
    ch.write(ev / "evaluation_runtime.json", {"evaluation_wall_seconds": 2})
    with (ev / "summary.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        columns = ch.TIMING + ch.PHYSICAL
        writer.writerow(("corner",) + columns)
        writer.writerow(("WC",) + (value,) * len(columns))
    ch.write(ev / "legality.json", {
        "design": case, "runtime_measured": True, "complete_contest_legality": True,
        "design_legality_passed": True,
        "files_sha256": {p.name: ch.sha(p) for p in ev.iterdir()},
    })


class ChainTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.run = self.root / "contestant_tools/solutions/A/runs" / STAMP
        fixture(self.run / "aes", "aes")
        fixture(self.run / "jpeg_scan", "jpeg/scan")
        ch.write(self.run / "run.json", {"mode": "standalone", "cases": ["aes", "jpeg/scan"]})

    def test_case_selection_legacy_and_manifest(self):
        self.assertEqual(ch.selected_cases(self.run), ["aes", "jpeg/scan"])
        (self.run / "run.json").unlink()
        (self.run / "report.md").write_text("| [aes](#aes) | PASS |\n| jpeg-scan | N/A | FAILED |\n")
        self.assertEqual(ch.selected_cases(self.run), ["aes", "jpeg/scan"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ch.preflight(self.run, ["jpeg/scan"])
        self.assertEqual(buf.getvalue(), "jpeg/scan\n")
        with self.assertRaisesRegex(ValueError, "not in source"):
            ch.preflight(self.run, ["jpeg"])

    def test_tamper_or_missing_errors(self):
        path = self.run / "jpeg_scan/tool/jpeg_scan.def"
        path.write_text("changed")
        with self.assertRaisesRegex(ValueError, "changed jpeg_scan.def"):
            ch.preflight(self.run, [])
        path.unlink()
        with self.assertRaisesRegex(ValueError, "missing jpeg_scan.def"):
            ch.preflight(self.run, [])

    def test_staging_wrapper_report_and_rechain(self):
        official = self.root / "original"
        official.mkdir()
        (official / "input.def").write_text("golden")
        (official / "input.v").write_text("golden")
        (official / "mcmm.tcl").write_text("official config")
        case = "jpeg/scan"
        data = self.root / "contestant_tools/solutions/B/runs/20261211T170000/data"
        data.mkdir(parents=True)
        ch.write(data.parent / "run.json", {"mode": "continuation", "solution": "B",
                                           "source": {"solution": "A", "run": STAMP}, "cases": [case]})
        staged = self.root / "staged"
        ch.prepare(self.run, case, official, staged, data)
        self.assertEqual((staged / "input.def").read_text(), "optimized-jpeg_scan.def")
        self.assertEqual((official / "input.def").read_text(), "golden")
        runner = self.root / "test_solver.sh"
        runner.write_text('[[ "$INPUT_DEF" == "$1/input.def" && "$MCMM_CONFIG" == "$1/mcmm.tcl" && "$BENCHMARK_REL" == jpeg/scan && "$4" == top ]]\n')
        subprocess.run(["bash", str(SCRIPTS / "internal/run_continued_solver.sh"), str(staged), case,
                        "bash", str(runner), str(official), "platform", "output", "top"], check=True)
        out = data.parent / "jpeg_scan"
        fixture(out, case, time=3, value=-0.5)
        ch.collect(case, out, staged, data)
        record = ch.obj(data / "jpeg_scan_continuation.json")
        self.assertEqual((record["source_tool_s"], record["additional_tool_s"],
                          record["cumulative_tool_s"], record["evaluation_s"]), (12, 3, 15, 2))
        ch.report(data.parent, self.root / "no_reference")
        report = (data.parent / "report.md").read_text()
        self.assertIn("| jpeg/scan | PASS | 12.000 | 3.000 | 15.000 | 2.000 |", report)
        self.assertIn("| WC | setup_tns_ns | -1 | -0.5 | +0.5 |", report)
        self.assertFalse(list(data.glob("*_score.json")))
        prior, _ = ch.validated(out, case)
        self.assertEqual(ch.source_time(data.parent, case, prior), 15)

    def test_user_entry_modes(self):
        scripts = self.root / "contestant_tools/scripts"
        internal = scripts / "internal"
        internal.mkdir(parents=True)
        for name in ("eval_solution.sh", "internal/chain_run.py"):
            shutil.copyfile(SCRIPTS / name, scripts / name)
        (internal / "generate_score_report.sh").write_text("#!/bin/bash\nexit 0\n")
        (internal / "update_best.py").write_text('print("BEST TEST MARKER")\n')
        sol = self.root / "contestant_tools/solutions/B"
        sol.mkdir(parents=True)
        (sol / "run.sh").touch()
        fake = self.root / "docker"
        fake.write_text('#!/bin/bash\nif [[ "$1" == image ]]; then echo sha256:mock; else exit 0; fi\n')
        fake.chmod(0o755)
        env = {**os.environ, "PATH": str(self.root) + ":" + os.environ["PATH"]}

        def run(*args):
            return subprocess.run(["bash", str(scripts / "eval_solution.sh"), "-s", "B", *args],
                                  env=env, text=True, capture_output=True, cwd=self.root)
        source = ("--from-solution", "A", "--from-run", STAMP)
        self.assertEqual(run("--from-run", STAMP).returncode, 2)
        self.assertEqual(run(*source, "-c", "aes", "jpeg/scan").returncode, 2)
        a = run(*source)
        self.assertEqual(a.returncode, 0, a.stderr)
        self.assertIn("Cases: aes jpeg/scan", a.stdout)
        self.assertIn("contestant_tools/solutions/B/runs/", a.stdout)
        self.assertNotIn("BEST TEST MARKER", a.stdout)
        b = run(*source, "-c", "jpeg/scan")
        self.assertEqual(b.returncode, 0, b.stderr)
        self.assertIn("Cases: jpeg/scan", b.stdout)
        c = run()
        self.assertEqual(c.returncode, 0, c.stderr)
        self.assertIn("Cases: aes aes/scan jpeg jpeg/scan nyuzi coralnpu", c.stdout)
        self.assertIn("BEST TEST MARKER", c.stdout)


if __name__ == "__main__":
    unittest.main()
