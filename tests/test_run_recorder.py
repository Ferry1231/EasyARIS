"""Tests for reproducible experiment run recording and completeness verification."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import run_recorder  # noqa: E402


class TestRunRecorder(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.run_dir = Path(self._tmp.name) / "runs" / "run_001"
        (self.run_dir / "plot_data").mkdir(parents=True)
        (self.run_dir / "metrics.json").write_text(
            json.dumps({"gap": 0.0, "seed": 42}) + "\n", encoding="utf-8"
        )
        (self.run_dir / "plot_data" / "curve.json").write_text(
            json.dumps({"r": [2, 3, 4], "err": [1.0, 0.5, 0.3333]}) + "\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_record_and_check_pass_and_overwrite_guard(self) -> None:
        manifest = run_recorder.record_run(
            self.run_dir,
            command="python3 src/eval.py --seed 42",
            script="src/eval.py",
            seeds=[42],
            note="Exact rational test",
        )
        self.assertEqual(manifest["file_count"], 2)
        self.assertEqual(manifest["status"], "completed")
        self.assertEqual(manifest["exit_code"], 0)
        self.assertEqual(manifest["seeds"], [42])
        self.assertTrue((self.run_dir / "run_manifest.json").exists())
        self.assertNotIn("sha256", json.dumps(manifest).lower())

        # Verification succeeds cleanly
        res = run_recorder.verify_run(self.run_dir)
        self.assertTrue(res["ok"])
        self.assertEqual(res["errors"], [])
        self.assertEqual(run_recorder.main(["check", "--run-dir", str(self.run_dir)]), 0)

        # Attempting to overwrite an existing run manifest without overwrite=True must fail
        with self.assertRaises(FileExistsError):
            run_recorder.record_run(self.run_dir, command="python3 src/eval.py")

    def test_corrupted_json_or_missing_output_detected(self) -> None:
        run_recorder.record_run(self.run_dir, command="python3 src/eval.py --seed 42")

        # Delete plot_data file and corrupt metrics.json
        (self.run_dir / "plot_data" / "curve.json").unlink()
        (self.run_dir / "metrics.json").write_text("{broken json", encoding="utf-8")

        res = run_recorder.verify_run(self.run_dir)
        self.assertFalse(res["ok"])
        self.assertTrue(any("Missing recorded output file" in err for err in res["errors"]))
        self.assertTrue(any("Invalid JSON" in err for err in res["errors"]))
        self.assertEqual(run_recorder.main(["check", "--run-dir", str(self.run_dir)]), 1)

    def test_completed_run_rejects_nonzero_exit_code(self) -> None:
        with self.assertRaises(ValueError):
            run_recorder.record_run(self.run_dir, exit_code=1, status="completed")

        # Documented failure runs with non-zero exit code are allowed cleanly
        manifest = run_recorder.record_run(
            self.run_dir,
            command="python3 src/eval.py --stress",
            exit_code=1,
            status="failed_documented",
            note="Expected OOM failure at batch size 4096",
        )
        self.assertEqual(manifest["status"], "failed_documented")
        res = run_recorder.verify_run(self.run_dir)
        self.assertTrue(res["ok"])


if __name__ == "__main__":
    unittest.main()
