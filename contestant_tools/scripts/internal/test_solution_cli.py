"""Exercise stage creation and same-process dispatch without the contest image."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import solution_cli as cli


class PipelineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        patcher = patch.object(cli, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_order_snapshot_and_no_overwrite(self):
        cli.create("A", [])
        cli.create("B", [])
        (self.root / "A/stages/001.tcl").write_text("set a 1\n")
        (self.root / "B/stages/001.tcl").write_text("set b 2\n")
        cli.create("AB", ["A", "B", "A"])
        paths = cli.source_stages("AB")
        self.assertEqual([name for name, _ in paths], ["A", "B", "A"])
        self.assertEqual([path.read_text() for _, path in paths], ["set a 1\n", "set b 2\n", "set a 1\n"])
        shutil.rmtree(self.root / "A")
        self.assertEqual(paths[0][1].read_text(), "set a 1\n")
        cli.create("ABB", ["AB", "B"])
        self.assertEqual([name for name, _ in cli.source_stages("ABB")], ["A", "B", "A", "B"])
        with self.assertRaisesRegex(ValueError, "Already exists"):
            cli.create("AB", [])

    def test_legacy_solution_cannot_compose(self):
        legacy = self.root / "legacy"
        legacy.mkdir()
        (legacy / "run.sh").touch()
        with self.assertRaisesRegex(ValueError, "standalone-only"):
            cli.create("new", ["legacy"])
        self.assertFalse((self.root / "new").exists())

    @unittest.skipUnless(shutil.which("tclsh"), "requires Tcl")
    def test_one_load_and_one_output_pair(self):
        cli.create("A", [])
        cli.create("B", [])
        (self.root / "A/stages/001.tcl").write_text("set private 1; incr ::design_state\n")
        (self.root / "B/stages/001.tcl").write_text(
            'if {$::design_state != 1 || $::writes != 0 || [info exists private]} {error "bad handoff"}\n'
        )
        cli.create("AB", ["A", "B"])
        bundle = self.root / "AB"
        (bundle / "runtime/load.tcl").write_text(
            'incr ::reads; set ::writes 0; set ::design_state 0\n'
            'proc write_def args {incr ::writes}\n'
            'proc write_verilog args {incr ::writes}\n'
            'proc physical_only {} {return {}}\n'
        )
        (bundle / "test.tcl").write_text(
            'set ::reads 0\n'
            'set ::env(SLA_RUNTIME) [file join [pwd] runtime]\n'
            'set ::env(SLA_STAGES) "A\\tstages/001.tcl\\nB\\tstages/002.tcl"\n'
            'set ::env(OUTPUT_DEF) unused; set ::env(OUTPUT_VERILOG) unused\n'
            'source runtime/pipeline.tcl\n'
            'if {$::reads != 1 || $::writes != 2} {error "extra I/O"}\n'
        )
        p = subprocess.run(["tclsh", "test.tcl"], cwd=bundle, check=True, capture_output=True, text=True)
        self.assertEqual(p.stdout.count("PIPELINE_STAGE"), 2)


if __name__ == "__main__":
    unittest.main()
