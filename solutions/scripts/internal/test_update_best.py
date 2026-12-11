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
        self.root = Path(tmp.name)
        for name in ("baseline", "official_resizer"):
            shutil.copytree(SOLUTIONS / name / "runs", self.root / name / "runs")
        self.reference = next((self.root / "official_resizer" / "runs").iterdir())

    def experiment(self, label, gain=0, name="resizer_hold_uncapped"):
        run = self.root / name / "runs" / label
        shutil.copytree(self.reference, run)
        for path in (run / "data").glob("*_score.json"):
            data = json.loads(path.read_text())
            data["eligibility"] = "design_and_runtime_checks_passed"
            data["components"]["runtime_penalty"] -= gain
            data["score"] += gain
            path.write_text(json.dumps(data))
        return run

    def test_complete_only_and_whitelist(self):
        run = self.experiment("partial", 20)
        (run / "data/coralnpu_score.json").unlink()
        self.experiment("full", 40, name="not_enrolled")
        self.assertIn("/official_resizer/", update(self.root)[1])
        winner = self.experiment("complete", 1)
        update(self.root)
        self.assertEqual((self.root / "best/run").resolve(), winner)
        named_links = self.root / "best/solution"
        self.assertFalse(named_links.is_symlink())
        self.assertEqual([p.name for p in named_links.iterdir()], ["resizer_hold_uncapped"])
        self.assertEqual((named_links / "resizer_hold_uncapped").resolve(), winner.parent.parent)
        self.assertTrue((self.root / "best/run/report.md").is_file())

    def test_migrates_existing_alias_and_keeps_runs(self):
        best = self.root / "best"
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
        self.assertEqual((self.root / "best/run").resolve(), winner)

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
