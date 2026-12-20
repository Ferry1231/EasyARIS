"""Tests for schemas, state machine, budgets, resume, hard gates, and SKILL.md integrity."""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from _common import atomic_write_json, read_jsonl, write_jsonl_atomic  # noqa: E402
from init_project import init_workspace  # noqa: E402
from state_manager import (  # noqa: E402
    BudgetExhaustedError,
    GateBlockedError,
    get_resume_summary,
    load_state,
    transition_state,
    write_checkpoint,
)


class TestSchemasAndState(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self._tmp.name) / "ws"
        init_workspace(
            workspace=self.ws,
            project_id="unit-state-test",
            title="Unit State Test",
            research_request="Test domain",
            domain="algorithms-learning-theory",
            mode="review-on-demand",
            max_rounds=2,
            max_wall_seconds=100,
            max_execution_runs=2,
            skip_probe=True,
        )

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_valid_transitions_and_resume_after_interruption(self) -> None:
        s1 = transition_state(self.ws, "SCOUT", note="Start scouting", increment_round=True)
        self.assertEqual(s1["current_state"], "SCOUT")
        self.assertEqual(s1["round"], 1)
        self.assertEqual(s1["budget"]["tokens_used"], "unknown")
        self.assertEqual(s1["budget"]["cost_usd"], "unknown")

        transition_state(self.ws, "SELECT", note="Picked candidate")
        write_checkpoint(self.ws, ["Selected TOP-001"], "Proceed to SPECIFY")

        # Simulate interruption: reload strictly from disk
        resume = get_resume_summary(self.ws)
        self.assertEqual(resume["current_state"], "SELECT")
        self.assertEqual(resume["round"], 1)
        self.assertIn("SPECIFY", resume["allowed_next_states"])
        self.assertEqual(resume["budget"]["tokens_used"], "unknown")

        events = read_jsonl(self.ws / ".autoresearch" / "events.jsonl")
        event_types = [e["event_type"] for e in events]
        self.assertIn("project_initialized", event_types)
        self.assertIn("state_transition", event_types)
        self.assertIn("checkpoint_written", event_types)

    def test_invalid_transition_rejected(self) -> None:
        with self.assertRaises(ValueError):
            transition_state(self.ws, "WRITE_MODULAR", note="Illegal skip")

    def test_budget_exhaustion_blocks_further_work_but_allows_graceful_stop(self) -> None:
        transition_state(self.ws, "SCOUT", increment_round=True)
        transition_state(self.ws, "SELECT", increment_round=True)
        # rounds_used is now 2 == max_rounds (2)
        with self.assertRaises(BudgetExhaustedError):
            transition_state(self.ws, "SPECIFY", note="Should fail due to budget")

        state = load_state(self.ws)
        self.assertEqual(state["stop_reason"], "budget_exhausted")

        # Graceful STOP transition must still succeed
        stopped = transition_state(self.ws, "STOP", note="Graceful budget stop")
        self.assertEqual(stopped["current_state"], "STOP")

    def test_hard_gate_blocks_open_blocker_and_simulated_oral_unverified_theorem(self) -> None:
        # Advance cleanly to DECIDE
        for nxt in ("SCOUT", "SELECT", "SPECIFY", "RED_TEAM", "EXECUTE", "VERIFY", "DECIDE"):
            transition_state(self.ws, nxt)

        # Register an unverified theorem supported only by empirical_status
        write_jsonl_atomic(
            self.ws / "process" / "verification" / "claims" / "ledger.jsonl",
            [
                {
                    "schema_version": "1.0",
                    "claim_id": "CLM-001",
                    "version": 1,
                    "kind": "theorem",
                    "statement": "Unproved universal bound.",
                    "assumptions": [],
                    "depends_on": [],
                    "dependency_versions": {},
                    "theory_status": "conjectured",
                    "experimental_status": "supported_finite",
                    "allowed_in_manuscript_as": "theorem",
                    "proof_artifacts": [],
                    "evidence_runs": [],
                    "stale": False,
                    "stale_reason": None,
                    "updated_at": "2026-01-01T00:00:00Z",
                }
            ],
        )
        # Add review with bogus Strong Accept / Oral self-score AND an open blocker
        atomic_write_json(
            self.ws / "process" / "review" / "reviews" / "REV-001.json",
            {
                "schema_version": "1.0",
                "review_id": "REV-001",
                "round": 1,
                "target_artifact": "process/verification/claims/ledger.jsonl",
                "reviewer_role": "critical_reviewer",
                "isolation_mode": "subagent",
                "simulated_score_disallowed": True,
                "simulated_score": "Strong Accept / Oral",
                "verdict": "revise",
                "issues": [
                    {
                        "issue_id": "ISS-001",
                        "severity": "blocker",
                        "category": "unproved_theorem",
                        "target_claim_id": "CLM-001",
                        "summary": "Empirical grid agreement does not prove theorem CLM-001.",
                        "status": "open",
                    }
                ],
                "summary": "Blocked.",
                "created_at": "2026-01-01T00:00:00Z",
            },
        )

        with self.assertRaises(GateBlockedError) as ctx:
            transition_state(self.ws, "WRITE_MODULAR", note="Attempt premature write")

        joined = "\n".join(ctx.exception.blockers)
        self.assertIn("Unverified theorem promotion", joined)
        self.assertIn("Open blocker review issue", joined)

    def test_skill_md_frontmatter_word_count_and_relative_links(self) -> None:
        skill_dir = REPO_ROOT / "skills" / "autoresearch"
        skill_md = skill_dir / "SKILL.md"
        text = skill_md.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        self.assertEqual(len(parts), 3, "SKILL.md must have valid YAML frontmatter")
        fm, body = parts[1], parts[2]

        self.assertIn("name: autoresearch", fm)
        desc_match = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
        self.assertIsNotNone(desc_match)
        desc = desc_match.group(1).strip()
        self.assertLess(len(desc), 450, f"Description too long ({len(desc)} chars >= 450)")

        total_words = len(text.split())
        body_words = len(body.split())
        self.assertLess(total_words, 2000, f"SKILL.md exceeds 2,000 words ({total_words})")
        self.assertGreaterEqual(body_words, 1300, f"SKILL.md body below 1,300 words ({body_words})")
        self.assertLessEqual(body_words, 1800, f"SKILL.md body above 1,800 words ({body_words})")

        # Verify every relative markdown link in SKILL.md and references/*.md exists on disk
        link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)\)")
        md_files = [skill_md] + sorted((skill_dir / "references").rglob("*.md"))
        for md in md_files:
            content = md.read_text(encoding="utf-8")
            for target in link_re.findall(content):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (md.parent / target).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken relative link {target!r} inside {md.relative_to(REPO_ROOT)}",
                )


if __name__ == "__main__":
    unittest.main()
