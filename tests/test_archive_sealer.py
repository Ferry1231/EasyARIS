"""Tests for immutable run sealing and SHA-256 tamper detection."""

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

import archive_sealer  # noqa: E402


class TestArchiveSealer(unittest.TestCase):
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

    def test_seal_and_verify_pass_and_immutability(self) -> None:
        manifest = archive_sealer.seal_run(self.run_dir, note="Exact rational test")
        self.assertEqual(manifest["file_count"], 2)
        self.assertTrue((self.run_dir / "seal_manifest.json").exists())

        # Verification succeeds cleanly
        res = archive_sealer.verify_seal(self.run_dir)
        self.assertTrue(res["ok"])
        self.assertEqual(res["errors"], [])
        self.assertEqual(archive_sealer.main(["verify", "--run-dir", str(self.run_dir)]), 0)

        # Attempting to re-seal / overwrite an existing seal must fail
        with self.assertRaises(FileExistsError):
            archive_sealer.seal_run(self.run_dir)

    def test_tamper_modification_detected(self) -> None:
        archive_sealer.seal_run(self.run_dir)
        # Silently alter a number inside metrics.json
        (self.run_dir / "metrics.json").write_text(
            json.dumps({"gap": 0.0001, "seed": 42}) + "\n", encoding="utf-8"
        )
        res = archive_sealer.verify_seal(self.run_dir)
        self.assertFalse(res["ok"])
        self.assertTrue(any("Tampered file" in err for err in res["errors"]))
        self.assertEqual(archive_sealer.main(["verify", "--run-dir", str(self.run_dir)]), 1)

    def test_tamper_deletion_and_extra_file_detected(self) -> None:
        archive_sealer.seal_run(self.run_dir)
        (self.run_dir / "plot_data" / "curve.json").unlink()
        (self.run_dir / "injected_extra.txt").write_text("sneaky\n", encoding="utf-8")

        res = archive_sealer.verify_seal(self.run_dir)
        self.assertFalse(res["ok"])
        self.assertTrue(any("Deleted file" in err for err in res["errors"]))
        self.assertTrue(any("Unexpected unsealed file" in err for err in res["errors"]))


if __name__ == "__main__":
    unittest.main()
