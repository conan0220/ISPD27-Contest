"""Exercise best selection with real reference data and synthetic experiment scores."""
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from update_best import SOLUTIONS, update


class BestTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.workspace = Path(tmp.name)
        self.root = self.workspace / "solutions"
        self.root.mkdir()
        for name in ("baseline", "official_resizer"):
            shutil.copytree(SOLUTIONS / name / "runs", self.root / name / "runs")
            (self.root / name / "run.sh").touch()
        self.reference = next((self.root / "official_resizer" / "runs").iterdir())

    def experiment(self, label, gain=0, name="resizer_hold_uncapped"):
        run = self.root / name / "runs" / label
        shutil.copytree(self.reference, run)
        (run.parent.parent / "run.sh").touch()
        for path in (run / "data").glob("*_score.json"):
            data = json.loads(path.read_text())
            data["eligibility"] = "design_and_runtime_checks_passed"
            data["components"]["runtime_penalty"] -= gain
            data["score"] += gain
            path.write_text(json.dumps(data))
        return run

    def test_discovers_new_solutions_and_only_counts_complete_runs(self):
        run = self.experiment("partial", 20)
        (run / "data/coralnpu_score.json").unlink()
        non_solution = self.experiment("full", 40, name="not_a_solution")
        (non_solution.parent.parent / "run.sh").unlink()
        self.experiment("full", 50, name="scripts")
        (self.root / "external_symlink").symlink_to(non_solution.parent.parent)
        self.assertIn("/official_resizer/", update(self.root)[1])
        winner = self.experiment("complete", 1, name="brand_new_solution")
        update(self.root)
        self.assertEqual((self.workspace / "best/run").resolve(), winner)
        named_links = self.workspace / "best/solution"
        self.assertFalse(named_links.is_symlink())
        self.assertEqual([p.name for p in named_links.iterdir()], ["brand_new_solution"])
        self.assertEqual((named_links / "brand_new_solution").resolve(), winner.parent.parent)
        self.assertTrue((self.workspace / "best/run/report.md").is_file())

    def test_removes_stale_link_when_an_old_solution_is_removed(self):
        winner = self.experiment("full", 1, name="new_name")
        update(self.root)
        shutil.rmtree(winner.parent.parent)
        self.assertIn("/official_resizer/", update(self.root)[1])
        self.assertEqual([p.name for p in (self.workspace / "best/solution").iterdir()],
                         ["official_resizer"])

    def test_migrates_existing_alias_and_keeps_runs(self):
        best = self.workspace / "best"
        best.mkdir()
        (best / "solution").symlink_to("run/../..")
        (best / "run").symlink_to(f"../official_resizer/runs/{self.reference.name}")
        update(self.root)
        named = best / "solution/official_resizer"
        self.assertTrue(named.is_symlink())
        self.assertEqual(named.resolve(), self.reference.parent.parent)
        self.assertTrue((best / "run/report.md").is_file())

    def test_tie_keeps_incumbent(self):
        winner = self.experiment("z", 1)
        update(self.root)
        self.experiment("a", 1)
        update(self.root)
        self.assertEqual((self.workspace / "best/run").resolve(), winner)

    def test_bad_reference_provenance_and_config_are_excluded(self):
        path = self.reference / "data/aes_score.json"
        data = json.loads(path.read_text())
        data["inputs"]["candidate"]["sha256"] = "invalid"
        path.write_text(json.dumps(data))
        self.assertIn("/baseline/", update(self.root)[1])
        run = self.experiment("wrong-config", 40)
        path = run / "data/aes_score.json"
        data = json.loads(path.read_text())
        data["inputs"]["config"]["sha256"] = "invalid"
        path.write_text(json.dumps(data))
        self.assertIn("/baseline/", update(self.root)[1])


if __name__ == "__main__":
    unittest.main()
