"""Tests for blind-review handoff packet isolation and hype/score stripping."""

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

from _common import atomic_write_json, write_jsonl_atomic  # noqa: E402
from handoff_builder import build_handoff_packet  # noqa: E402
from init_project import init_workspace  # noqa: E402
from run_recorder import record_run  # noqa: E402


class TestHandoffIsolation(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self._tmp.name) / "ws"
        init_workspace(
            workspace=self.ws,
            project_id="handoff-iso-test",
            title="Handoff Isolation Test",
            research_request="Test",
            domain="algorithms-learning-theory",
            skip_probe=True,
        )
        (self.ws / "proofs" / "clm_001.md").write_text(
            "Proof: exact algebraic identity holds for all r >= 2.\n", encoding="utf-8"
        )
        run_dir = self.ws / "experiments" / "runs" / "run_001"
        run_dir.mkdir(parents=True)
        atomic_write_json(run_dir / "metrics.json", {"sos_gap": 0.0, "bernstein_gap": -0.5})
        record_run(run_dir, workspace=self.ws, command="python3 src/eval.py")

        # Deliberately embed author self-praise, venue-tier hype, and simulated scores
        atomic_write_json(
            self.ws / "process" / "planning" / "plans" / "PLAN-001.json",
            {
                "plan_id": "PLAN-001",
                "problem_statement": "Compare SOS gap vs Bernstein gap on [-1,1]. This is a groundbreaking result worthy of Strong Accept and Oral presentation.",
                "self_assessment": "Guaranteed Accept with Score: 9/10!",
                "simulated_score": "Strong Accept / Oral",
                "target_tier": "Oral",
            },
        )
        write_jsonl_atomic(
            self.ws / "process" / "verification" / "claims" / "ledger.jsonl",
            [
                {
                    "schema_version": "1.0",
                    "claim_id": "CLM-001",
                    "version": 1,
                    "kind": "theorem",
                    "statement": "For r >= 2, SOS degree-2 certificate attains exact gap 0 on x^2. Clearly beats SOTA with remarkable novelty!",
                    "assumptions": [],
                    "depends_on": [],
                    "dependency_versions": {},
                    "theory_status": "draft_proof",
                    "experimental_status": "supported_finite",
                    "allowed_in_manuscript_as": "conjecture",
                    "proof_artifacts": ["proofs/clm_001.md"],
                    "evidence_runs": ["run_001"],
                    "author_confidence": "10/10 Oral paper",
                    "stale": False,
                    "stale_reason": None,
                    "updated_at": "2026-01-01T00:00:00Z",
                }
            ],
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_blind_reviewer_packet_strips_hype_and_lists_referenced_artifacts(self) -> None:
        res = build_handoff_packet(self.ws, role="critical_reviewer", round_num=1)
        self.assertTrue(res["ok"])
        self.assertTrue(res["blind_isolated"])
        self.assertEqual(res["packet_id"], "r01_critical_reviewer")
        self.assertGreater(res["stripping_audit"]["stripped_fields"], 0)
        self.assertGreater(res["stripping_audit"]["stripped_phrases"], 0)

        md_text = Path(res["md_path"]).read_text(encoding="utf-8")
        json_pkt = json.loads(Path(res["json_path"]).read_text(encoding="utf-8"))

        # Verify zero leaked hype / self-scores in both MD and JSON payload
        combined = md_text + "\n" + json.dumps(json_pkt)
        for forbidden in (
            "Strong Accept",
            "Oral presentation",
            "Score: 9/10",
            "groundbreaking",
            "Clearly beats SOTA",
            "self_assessment",
            "simulated_score",
            "author_confidence",
            "sha256",
        ):
            self.assertNotIn(forbidden, combined.lower() if forbidden == "sha256" else combined, f"Leaked forbidden token: {forbidden}")

        # Verify real scientific content and referenced artifacts are preserved
        self.assertIn("SOS degree-2 certificate attains exact gap 0 on x^2", md_text)
        self.assertIn("run_001", md_text)
        self.assertIn("proofs/clm_001.md", md_text)
        artifact_paths = {a["path"]: a for a in json_pkt["referenced_artifacts"]}
        self.assertIn("proofs/clm_001.md", artifact_paths)
        self.assertTrue(artifact_paths["proofs/clm_001.md"]["exists"])
        self.assertGreater(artifact_paths["proofs/clm_001.md"]["size_bytes"], 0)
        self.assertIn("experiments/runs/run_001/run_manifest.json", artifact_paths)


if __name__ == "__main__":
    unittest.main()
