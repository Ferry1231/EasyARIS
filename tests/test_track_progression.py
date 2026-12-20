"""Tests for all four idea progression strategies (focused, multi-candidate, adaptive, portfolio)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from build_release_bundle import build_release_bundle  # noqa: E402
from init_project import init_workspace  # noqa: E402
from state_manager import get_resume_summary  # noqa: E402
import track_manager  # noqa: E402


class TestTrackProgression(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp_root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_focused_strategy_allows_single_active_track_only(self) -> None:
        ws = self.tmp_root / "focused_ws"
        init_workspace(
            workspace=ws,
            project_id="focused-test",
            entry_mode="idea-driven",
            progression_mode="focused",
            domain="mathematics",
            venue="advances-in-mathematics",
            skip_probe=True,
        )
        t1 = track_manager.add_track(
            ws, track_id="TRK-001", title="Main Idea", hypothesis="H1"
        )
        self.assertEqual(t1["status"], "promoted")
        self.assertEqual(t1["budget_share"], 1.0)

        # Focused mode rejects a second active track
        with self.assertRaises(ValueError):
            track_manager.add_track(ws, track_id="TRK-002", title="Second Idea", hypothesis="H2")

    def test_multi_candidate_and_adaptive_prune_focus_and_preserve_limitations(self) -> None:
        ws = self.tmp_root / "adaptive_ws"
        init_workspace(
            workspace=ws,
            project_id="adaptive-test",
            entry_mode="topic-driven",
            progression_mode="adaptive",
            domain="formal-methods",
            venue="cav",
            skip_probe=True,
        )

        track_manager.add_track(ws, track_id="TRK-001", title="Clause Learning Heuristic", hypothesis="H1", budget_share=0.33)
        track_manager.add_track(ws, track_id="TRK-002", title="Naive Restart Rule", hypothesis="H2", budget_share=0.33)
        track_manager.add_track(ws, track_id="TRK-003", title="Hybrid Portfolio Heuristic", hypothesis="H3", budget_share=0.34)

        # Score tracks on objective early evidence
        s1 = track_manager.score_track(
            ws, track_id="TRK-001", verifiability=5, baseline_beat=4.5, novelty=4, resource_fit=4.5, falsification_status="passed"
        )
        s2 = track_manager.score_track(
            ws, track_id="TRK-002", verifiability=3, baseline_beat=1.0, novelty=2, resource_fit=5.0, falsification_status="refuted", evidence_notes="Fails baseline PAR-2"
        )
        s3 = track_manager.score_track(
            ws, track_id="TRK-003", verifiability=4, baseline_beat=3.5, novelty=3.5, resource_fit=3.5, falsification_status="passed"
        )
        self.assertEqual(s2["early_evidence"]["composite_score"], 0.0)
        self.assertGreater(s1["early_evidence"]["composite_score"], s3["early_evidence"]["composite_score"])

        # Refuted track cannot be promoted via focus
        with self.assertRaises(ValueError):
            track_manager.focus_track(ws, track_id="TRK-002")

        # Prune weak/refuted track, then converge adaptively on TRK-001
        track_manager.prune_track(ws, track_id="TRK-002", reason="Refuted by baseline PAR-2 check")
        foc = track_manager.focus_track(ws, track_id="TRK-001", rationale="Highest objective early evidence score")
        self.assertEqual(foc["primary_track_id"], "TRK-001")
        self.assertEqual(foc["parked_tracks"], ["TRK-003"])

        st = track_manager.get_track_status(ws)
        self.assertEqual(st["primary_track_id"], "TRK-001")
        self.assertEqual(st["pruned"], 1)
        self.assertEqual(st["parked"], 1)

        resume = get_resume_summary(ws)
        self.assertEqual(resume["tracks"]["primary_track_id"], "TRK-001")
        self.assertEqual(resume["tracks"]["pruned"], 1)

        # Release bundle transparently documents pruned/parked tracks in reports/limitations.md
        build_release_bundle(ws)
        lim_text = (ws / "release" / "reports" / "limitations.md").read_text(encoding="utf-8")
        self.assertIn("TRK-002", lim_text)
        self.assertIn("TRK-003", lim_text)

    def test_portfolio_strategy_spawns_isolated_subprojects(self) -> None:
        ws = self.tmp_root / "portfolio_ws"
        init_workspace(
            workspace=ws,
            project_id="crypto-portfolio",
            entry_mode="domain-driven",
            mode="autonomous",
            progression_mode="portfolio",
            domain="cryptography-security",
            venue="crypto",
            max_rounds=12,
            skip_probe=True,
        )
        track_manager.add_track(ws, track_id="TRK-001", title="Lattice Folding SNARK", hypothesis="H1", budget_share=0.5)
        track_manager.add_track(ws, track_id="TRK-002", title="Post-Quantum Blind Signature", hypothesis="H2", budget_share=0.5)

        p1 = track_manager.init_portfolio_subproject(ws, track_id="TRK-001", skip_probe=True)
        p2 = track_manager.init_portfolio_subproject(ws, track_id="TRK-002", skip_probe=True)
        self.assertTrue(p1["ok"])
        self.assertTrue(p2["ok"])

        sub1 = ws / "process" / "planning" / "tracks" / "TRK-001"
        sub2 = ws / "process" / "planning" / "tracks" / "TRK-002"
        self.assertTrue((sub1 / ".autoresearch" / "state.json").is_file())
        self.assertTrue((sub2 / ".autoresearch" / "state.json").is_file())
        self.assertTrue((sub1 / "process" / "verification" / "claims" / "ledger.jsonl").is_file())
        self.assertTrue((sub2 / "process" / "verification" / "claims" / "ledger.jsonl").is_file())

        st = track_manager.get_track_status(ws)
        self.assertEqual(st["active_or_promoted"], 2)
        sub_paths = {t["track_id"]: t["subproject_path"] for t in st["tracks"]}
        self.assertEqual(sub_paths["TRK-001"], "process/planning/tracks/TRK-001")
        self.assertEqual(sub_paths["TRK-002"], "process/planning/tracks/TRK-002")


if __name__ == "__main__":
    unittest.main()
