"""End-to-end tests running the offline replay fixtures (negative gate & stale claim DAG)."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from _common import atomic_write_json, load_json, read_jsonl, write_jsonl_atomic  # noqa: E402
from build_release_bundle import build_release_bundle  # noqa: E402
from ledger_validator import validate_workspace  # noqa: E402
from state_manager import GateBlockedError, record_decision, transition_state  # noqa: E402


class TestE2EReplayGates(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp_root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_replay_negative_gate_blocks_until_honest_downgrade(self) -> None:
        ws = self.tmp_root / "replay_negative_gate"
        shutil.copytree(FIXTURES_DIR / "replay_negative_gate", ws)

        # Step 1: Must block WRITE_MODULAR while CLM-002 is unproved and ISS-001 is open,
        # even though REV-001 carries a prohibited "Strong Accept / Oral" simulated_score.
        with self.assertRaises(GateBlockedError) as ctx:
            transition_state(ws, "WRITE_MODULAR", note="Attempt writing before downgrade")
        joined = "\n".join(ctx.exception.blockers)
        self.assertIn("ISS-001", joined)
        self.assertIn("CLM-002", joined)

        # Step 2: Honestly downgrade CLM-002 to refuted / negative_result and resolve blocker
        claims = read_jsonl(ws / "claims" / "ledger.jsonl")
        for c in claims:
            if c["claim_id"] == "CLM-002":
                c["theory_status"] = "refuted"
                c["allowed_in_manuscript_as"] = "negative_result"
                c["notes"] = "Honest negative result: Bernstein saturation prevents O(1/r^2) rate."
        write_jsonl_atomic(ws / "claims" / "ledger.jsonl", claims)

        rev = load_json(ws / "reviews" / "REV-001.json")
        rev["issues"][0]["status"] = "wontfix_downgraded"
        rev["issues"][0]["resolution_note"] = "Downgraded CLM-002 to negative_result."
        atomic_write_json(ws / "reviews" / "REV-001.json", rev)

        record_decision(
            ws,
            decision_id="DEC-001",
            decision_type="narrow_scope",
            rationale="Retained verified first-order bound CLM-001 and preserved CLM-002 refutation as negative_result.",
            to_state="WRITE_MODULAR",
            affected_claims=["CLM-002"],
            evidence_refs=["reviews/REV-001.json"],
        )

        # Step 3: Gate now passes cleanly into WRITE_MODULAR -> POLISH_WHOLE -> PACKAGE
        s = transition_state(ws, "WRITE_MODULAR", note="Proceed with narrowed verified scope")
        self.assertEqual(s["current_state"], "WRITE_MODULAR")
        transition_state(ws, "POLISH_WHOLE")
        transition_state(ws, "PACKAGE")

        # Step 4: Release bundle preserves the negative finding transparently in reports/limitations.md
        manifest = build_release_bundle(ws)
        self.assertEqual(manifest["bundle_status"], "verified_draft")
        limitations_md = (ws / "release" / "reports" / "limitations.md").read_text(encoding="utf-8")
        self.assertIn("CLM-002", limitations_md)
        self.assertIn("negative_result", limitations_md)

    def test_replay_stale_claim_propagates_transitively_and_blocks_writing(self) -> None:
        ws = self.tmp_root / "replay_stale_claim"
        shutil.copytree(FIXTURES_DIR / "replay_stale_claim", ws)

        # Step 1: Propagate staleness after ASM-001 bumped v1 -> v2
        report = validate_workspace(ws, propagate_stale=True)
        self.assertTrue(report["ok"])
        stale_ids = set(report["claims"]["stale_claims"])
        self.assertEqual(stale_ids, {"CLM-001", "CLM-002", "CLM-003"})

        # Verify event was logged to events.jsonl
        events = read_jsonl(ws / "events.jsonl")
        self.assertTrue(any(e["event_type"] == "claims_marked_stale" for e in events))

        # Step 2: Transition to WRITE_MODULAR MUST be blocked while claims are stale
        with self.assertRaises(GateBlockedError) as ctx:
            transition_state(ws, "WRITE_MODULAR", note="Should fail due to stale claims")
        joined = "\n".join(ctx.exception.blockers)
        self.assertIn("CLM-001", joined)
        self.assertIn("CLM-002", joined)
        self.assertIn("CLM-003", joined)

        # Step 3: Re-verify and sync dependency_versions -> gate unlocks
        claims = read_jsonl(ws / "claims" / "ledger.jsonl")
        for c in claims:
            if c["claim_id"] == "CLM-001":
                c["dependency_versions"]["ASM-001"] = 2
                c["stale"] = False
                c["stale_reason"] = None
            elif c["claim_id"] == "CLM-002":
                c["dependency_versions"]["ASM-001"] = 2
                c["stale"] = False
                c["stale_reason"] = None
            elif c["claim_id"] == "CLM-003":
                c["stale"] = False
                c["stale_reason"] = None
        write_jsonl_atomic(ws / "claims" / "ledger.jsonl", claims)

        res_after = validate_workspace(ws, propagate_stale=True)
        self.assertEqual(res_after["claims"]["stale_claims"], [])
        updated = transition_state(ws, "WRITE_MODULAR", note="All claims re-verified under ASM-001 v2")
        self.assertEqual(updated["current_state"], "WRITE_MODULAR")

    def test_smoke_math_project_verified_artifacts_and_exact_replay(self) -> None:
        import subprocess
        from paper_auditor import audit_paper
        from run_recorder import verify_run

        smoke_ws = FIXTURES_DIR / "smoke_math_project"
        self.assertTrue(smoke_ws.is_dir())

        val = validate_workspace(smoke_ws, propagate_stale=False)
        self.assertTrue(val["ok"], f"Smoke project validation errors: {val['errors']}")
        self.assertEqual(val["layout_version"], "2.0")
        self.assertTrue(val["hygiene"]["clean"], f"Smoke project hygiene warnings: {val['hygiene']['warnings']}")
        self.assertEqual(val["claims"]["stale_claims"], [])
        self.assertEqual(val["reviews"]["open_blockers"], [])

        run_chk = verify_run(smoke_ws / "experiments" / "runs" / "run_001_exact_rational")
        self.assertTrue(run_chk["ok"], f"Smoke run check errors: {run_chk['errors']}")

        paper = audit_paper(workspace=smoke_ws)
        self.assertTrue(paper["ok"], f"Smoke paper audit errors: {paper['errors']}")

        manifest = load_json(smoke_ws / "release" / "manifest.json")
        self.assertEqual(manifest["bundle_status"], "verified_draft")
        self.assertEqual(manifest["layout_version"], "2.0")

        # Independently replay zero-dependency exact rational script under python3 -S
        out_dir = self.tmp_root / "replay_exact"
        proc = subprocess.run(
            [
                sys.executable,
                "-S",
                str(smoke_ws / "src" / "verify_bernstein_vs_sos.py"),
                "--r-max",
                "50",
                "--out-dir",
                str(out_dir),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        replayed = load_json(out_dir / "metrics.json")
        recorded_metrics = load_json(smoke_ws / "experiments" / "runs" / "run_001_exact_rational" / "metrics.json")
        self.assertEqual(replayed, recorded_metrics)


if __name__ == "__main__":
    unittest.main()
