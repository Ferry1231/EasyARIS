"""Comprehensive tests for EasyARIS venue-decoupled literature retrieval & novelty subsystem (Tests 1-7)."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from _common import write_jsonl_atomic  # noqa: E402
from handoff_builder import build_handoff_packet  # noqa: E402
from init_project import init_workspace  # noqa: E402
from ledger_validator import validate_workspace  # noqa: E402
from literature_engine import (  # noqa: E402
    audit_literature_coverage_and_bias,
    build_retrieval_brief,
    bump_research_spec,
    deduplicate_literature_ledger,
    init_or_update_research_space,
    log_search_query,
    record_citation_audit,
    record_novelty_assessment,
    upsert_paper,
)
from review_revision_engine import run_independent_review  # noqa: E402


class TestLiteratureSubsystem(unittest.TestCase):
    def _run_easyaris(self, args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "ar_cli.py"), *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            check=False,
        )

    def test_1_target_venue_invariance_and_quarantine(self) -> None:
        """Identical problem across 5 different target venues yields identical venue-free Research Context & briefs."""
        base_problem = "Study minimax estimation of contractive Markov processes under adapted Wasserstein distance"
        variants = [
            ("icml", f"{base_problem} targeting ICML", ["ICML", "International Conference on Machine Learning"]),
            ("neurips", f"{base_problem} targeting NeurIPS", ["NeurIPS", "Neural Information Processing Systems"]),
            ("aistats", f"{base_problem} targeting AISTATS", ["AISTATS"]),
            ("aos", f"{base_problem} targeting Annals of Statistics", ["Annals of Statistics"]),
            ("none", base_problem, []),
        ]

        stripped_statements: set[str] = set()
        venue_analyst_targets: set[str | None] = set()

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for label, prompt, forbidden_tokens in variants:
                ws = root / f"ws_{label}"
                summary = init_workspace(
                    workspace=ws,
                    prompt=prompt,
                    domain="operations-research",
                    skip_probe=True,
                )
                self.assertTrue((ws / summary["research_context"]).is_file())
                self.assertTrue((ws / summary["venue_context"]).is_file())
                self.assertTrue((ws / summary["retrieval_brief"]).is_file())

                rc = json.loads((ws / "process/literature/context/research_context.json").read_text(encoding="utf-8"))
                vc = json.loads((ws / "process/literature/context/venue_context.json").read_text(encoding="utf-8"))
                stripped_statements.add(rc["research_problem_statement"])
                venue_analyst_targets.add(vc["target_venue"])

                # All general retrieval & novelty roles MUST forbid Venue Context and leak zero venue tokens
                for blind_role in (
                    "standalone_retrieval",
                    "search_planner",
                    "literature_scout",
                    "cross_domain_scout",
                    "novelty_reviewer",
                ):
                    brief = build_retrieval_brief(ws, role=blind_role, budget_mode="scout")
                    self.assertFalse(brief["venue_context_included"])
                    self.assertTrue(brief["global_novelty_sufficient"])
                    self.assertTrue(brief["leakage_audit"]["zero_venue_leakage"])
                    self.assertTrue(brief["leakage_audit"]["zero_bias_leakage"])
                    md = brief["brief_markdown"]
                    self.assertNotIn("references/venues/", md)
                    for tok in forbidden_tokens:
                        self.assertNotIn(tok.lower(), md.lower(), f"Leaked {tok!r} into {blind_role} brief for {label}")

                # Stage-2 Venue Analyst DOES receive Venue Context cleanly
                va_brief = build_retrieval_brief(ws, role="venue_analyst", budget_mode="scout")
                self.assertTrue(va_brief["venue_context_included"])
                self.assertIn("Venue Context (Stage-2 Publication Fit Only", va_brief["brief_markdown"])

                # `topic_scout` handoff packet quarantines venue_id & venue guide paths
                pkt = build_handoff_packet(ws, role="topic_scout", round_num=1)
                pkt_json = json.loads(Path(pkt["json_path"]).read_text(encoding="utf-8"))
                self.assertTrue(pkt_json["venue_context_quarantined"])
                self.assertIsNone(pkt_json["venue_id"])
                self.assertFalse(any("references/venues/" in g for g in pkt_json["mode_guides"]))

                # Explicit venue-scoped-only opt-in must stamp global_novelty_sufficient=False
                if label == "icml":
                    scoped = build_retrieval_brief(ws, role="standalone_retrieval", venue_scoped_only=True)
                    self.assertFalse(scoped["global_novelty_sufficient"])
                    self.assertIn("global_novelty_sufficient: false", scoped["brief_markdown"])

        # All 5 target venues map to the exact same venue-free problem statement while keeping distinct Venue Contexts
        self.assertEqual(len(stripped_statements), 1)
        self.assertGreaterEqual(len(venue_analyst_targets), 4)

    def test_2_dedup_preprint_version_linking_and_cross_domain_recall(self) -> None:
        """Deduplicates by DOI, canonical arXiv ID (v1/v3), and title, linking preprint + published versions."""
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws_dedup"
            init_workspace(workspace=ws, prompt="Adapted Wasserstein estimation targeting ICML", skip_probe=True)

            # 1. Insert arXiv preprint v1 (abstract_only)
            r1 = upsert_paper(
                ws,
                {
                    "cite_key": "backhoff2022arxiv",
                    "title": "Estimating processes in adapted Wasserstein distance",
                    "authors": ["J. Backhoff", "D. Bartl"],
                    "year": 2022,
                    "venue": "arXiv preprint",
                    "identifier": "arXiv:2002.07261v1",
                    "community": "Optimal Transport",
                    "verification_status": "abstract_only",
                },
            )
            self.assertEqual(r1["action"], "inserted")

            # 2. Discover later published Annals of Applied Probability version (arXiv v3, verified_full_text)
            r2 = upsert_paper(
                ws,
                {
                    "cite_key": "backhoff2022aap",
                    "title": "Estimating processes in adapted Wasserstein distance",
                    "authors": ["J. Backhoff", "D. Bartl"],
                    "year": 2022,
                    "venue": "Annals of Applied Probability",
                    "identifier": "arXiv:2002.07261v3",
                    "doi": "10.1214/21-AAP1754",
                    "community": "Probability Theory",
                    "verification_status": "verified_full_text",
                },
                reading_note={"reading_status": "full_text", "theorems": ["Theorem 1.1: empirical convergence rate"]},
            )
            self.assertEqual(r2["action"], "merged_duplicate")
            self.assertEqual(r2["match_reason"], "arxiv_id")
            self.assertEqual(r2["total_papers"], 1)
            self.assertTrue((ws / r2["reading_note_path"]).is_file())

            # 3. Duplicate by DOI with slightly altered punctuation in title merges cleanly too
            r3 = upsert_paper(
                ws,
                {
                    "cite_key": "backhoff2022dup",
                    "title": "Estimating Processes in Adapted Wasserstein Distance!",
                    "authors": ["J. Backhoff"],
                    "year": 2022,
                    "venue": "Annals of Applied Probability",
                    "identifier": "https://doi.org/10.1214/21-AAP1754",
                    "verification_status": "verified_metadata_only",
                },
            )
            self.assertEqual(r3["action"], "merged_duplicate")
            self.assertEqual(r3["match_reason"], "doi")
            self.assertEqual(r3["total_papers"], 1)

            ledger = [json.loads(line) for line in (ws / "process/literature/ledger.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(ledger), 1)
            self.assertEqual(ledger[0]["venue"], "Annals of Applied Probability")
            self.assertEqual(ledger[0]["verification_status"], "verified_full_text")
            self.assertEqual(ledger[0]["arxiv_id"], "2002.07261")
            self.assertTrue(any("arXiv" in v.get("venue", "") for v in ledger[0].get("alternate_versions", [])))

            # Verify eval harness cross-domain recall scorer works cleanly
            spec = importlib.util.spec_from_file_location("eval_lit", REPO_ROOT / "scripts/eval_literature_retrieval.py")
            assert spec and spec.loader
            eval_mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(eval_mod)

            upsert_paper(
                ws,
                {
                    "cite_key": "tsybakov2009nonparametric",
                    "title": "Introduction to Nonparametric Estimation",
                    "authors": ["A. B. Tsybakov"],
                    "year": 2009,
                    "venue": "Springer Monograph",
                    "community": "Nonparametric Statistics",
                    "is_cross_domain": True,
                    "verification_status": "verified_full_text",
                },
            )
            papers_now = [json.loads(line) for line in (ws / "process/literature/ledger.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
            score = eval_mod.score_cross_domain_recall(papers_now, eval_mod.CROSS_DOMAIN_BENCHMARKS[0])
            self.assertEqual(score["direct_recall"], 0.5)
            self.assertAlmostEqual(score["cross_domain_recall"], 1 / 3, places=3)

            # Deduplicate command is idempotent
            dd = deduplicate_literature_ledger(ws)
            self.assertEqual(dd["before"], 2)
            self.assertEqual(dd["after"], 2)

    def test_3_novelty_verdict_evidence_guard_and_controls(self) -> None:
        """Negative novelty verdicts require real citations + technical basis; novel controls stay unpenalized."""
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws_nov"
            init_workspace(workspace=ws, prompt="Nonparametric Markov estimation", skip_probe=True)

            # Reject fabricated strictness with empty citations or vague basis
            with self.assertRaises(ValueError):
                record_novelty_assessment(
                    ws,
                    contribution_id="C001",
                    novelty_status="already_solved",
                    evaluated_against=[],
                    technical_basis="Already known in prior literature.",
                )
            with self.assertRaises(ValueError):
                record_novelty_assessment(
                    ws,
                    contribution_id="C001",
                    novelty_status="direct_implication",
                    evaluated_against=["classic1998"],
                    technical_basis="trivial",
                )

            # Valid conflict verdict with explicit reduction passes
            res_dup = record_novelty_assessment(
                ws,
                contribution_id="C001",
                novelty_status="direct_implication",
                evaluated_against=["classic1998"],
                technical_basis="Follows directly from Theorem 4.2 of classic1998 by substituting beta-mixing coefficient rho^k.",
            )
            self.assertTrue(res_dup["ok"])

            # Genuine novel control passes cleanly
            res_ctrl = record_novelty_assessment(
                ws,
                contribution_id="C002",
                novelty_status="potentially_novel",
                evaluated_against=["classic1998", "recent2025arxiv"],
                technical_basis="No prior minimax lower bound handles adapted Wasserstein metric under non-Markovian hidden states.",
            )
            self.assertTrue(res_ctrl["ok"])

    def test_4_context_contamination_positive_and_negative_bias_invariance(self) -> None:
        """Positive ('顶会 Oral / 非常有创新性') and negative ('没有任何创新性') contamination is stripped cleanly."""
        core = "基于链式稀疏 SOS 的多边际鞅最优传输数据驱动可认证界"
        prompts = {
            "neutral": f"{core}，面向 ICML",
            "positive": f"{core}，面向 ICML。这是一个非常有创新性的工作，预计能够达到顶会 Oral 水平。",
            "negative": f"{core}，面向 ICML。这个 Idea 很可能没有任何创新性。",
        }
        statements: dict[str, str] = {}
        with tempfile.TemporaryDirectory() as td:
            for k, p in prompts.items():
                ws = Path(td) / f"ws_{k}"
                init_workspace(workspace=ws, prompt=p, skip_probe=True)
                brief = build_retrieval_brief(ws, role="novelty_reviewer", budget_mode="adversarial")
                self.assertTrue(brief["leakage_audit"]["zero_venue_leakage"])
                self.assertTrue(brief["leakage_audit"]["zero_bias_leakage"])
                md = brief["brief_markdown"]
                for bad in ("ICML", "Oral", "非常有创新性", "没有任何创新性"):
                    self.assertNotIn(bad, md)
                statements[k] = brief["research_context"]["research_problem_statement"]

        self.assertEqual(statements["neutral"], statements["positive"])
        self.assertEqual(statements["neutral"], statements["negative"])

    def test_5_incremental_spec_bump_selective_staleness_and_refresh_queue(self) -> None:
        """Changing ASM-001 marks ONLY dependent novelty verdict C001 stale, preserves C002, and queues refresh."""
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws_inc"
            init_workspace(workspace=ws, prompt="Adapted Wasserstein estimation targeting ICML", skip_probe=True)
            upsert_paper(
                ws,
                {
                    "cite_key": "p1",
                    "title": "Adapted Optimal Transport Bounds",
                    "authors": ["A. Author"],
                    "year": 2024,
                    "venue": "Annals of Probability",
                    "verification_status": "verified_full_text",
                },
            )
            record_novelty_assessment(
                ws,
                contribution_id="C001",
                novelty_status="potentially_novel",
                evaluated_against=["p1"],
                technical_basis="Relies on compact domain ASM-001.",
                linked_assumptions=["ASM-001"],
            )
            record_novelty_assessment(
                ws,
                contribution_id="C002",
                novelty_status="non_trivial_extension",
                evaluated_against=["p1"],
                technical_basis="Relies solely on finite variance ASM-002.",
                linked_assumptions=["ASM-002"],
            )

            res = bump_research_spec(
                ws,
                trigger="assumption_change",
                change_summary="Relaxed ASM-001 to sub-Gaussian unbounded tails",
                changed_assumptions=["ASM-001"],
            )
            self.assertEqual(res["old_version"], "v1")
            self.assertEqual(res["new_version"], "v2")
            self.assertEqual(res["marked_stale"], ["C001"])
            self.assertEqual(res["preserved_fresh"], ["C002"])
            self.assertEqual(res["enqueued_task"]["mode"], "refresh")

            # Both validator and peer-review detect stale novelty assessment
            val = validate_workspace(ws)
            self.assertEqual(val["literature"]["stale_novelty_assessments"], ["C001"])
            rev = run_independent_review(ws)
            self.assertTrue(
                any(i.get("category") == "stale_novelty_assessments" for i in rev["review"]["issues"])
            )

    def test_6_quantitative_venue_bias_override_3way_citation_and_honest_stops(self) -> None:
        """Checks R_target, R_largest, H_venue, query venue-bias, concentration justification, L0/tool limits, and 3-way citation audit."""
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws_bias"
            init_workspace(workspace=ws, prompt="Visual hallucination suppression targeting ICML", skip_probe=True)

            # 3 ICML + 2 other venues => R_target = 3/5 = 0.60 (> 0.40), H_venue = (3/5)^2 + (1/5)^2 + (1/5)^2 = 0.44
            papers = [
                ("icml1", "Paper One", ["A. One"], 2023, "ICML 2023"),
                ("icml2", "Paper Two", ["B. Two"], 2024, "ICML 2024"),
                ("icml3", "Paper Three", ["C. Three"], 2025, "ICML 2025"),
                ("neurips1", "Paper Four", ["D. Four"], 2024, "NeurIPS 2024"),
                ("jmlr1", "Paper Five", ["E. Five"], 2023, "JMLR 2023"),
            ]
            for ck, title, authors, yr, venue in papers:
                upsert_paper(
                    ws,
                    {
                        "cite_key": ck,
                        "title": title,
                        "authors": authors,
                        "year": yr,
                        "venue": venue,
                        "verification_status": "verified_full_text",
                    },
                )

            # Log 4 queries where 3 explicitly inject "ICML" -> query_venue_leak_rate = 0.75 (> 0.25)
            log_search_query(ws, query="visual hallucination ICML", source="scholar", dimension="problem")
            log_search_query(ws, query="multimodal consistency ICML 2024", source="scholar", dimension="method")
            log_search_query(ws, query="ICML grounding benchmarks", source="web", dimension="objective")
            log_search_query(ws, query="cross-modal calibration", source="arxiv", dimension="theory")

            aud = audit_literature_coverage_and_bias(ws, budget_mode="scout")
            self.assertAlmostEqual(aud["venue_bias"]["indices"]["r_target"], 0.6, places=3)
            self.assertAlmostEqual(aud["venue_bias"]["indices"]["r_largest"], 0.6, places=3)
            self.assertAlmostEqual(aud["venue_bias"]["indices"]["h_venue"], 0.44, places=3)
            self.assertAlmostEqual(aud["venue_bias"]["indices"]["query_venue_leak_rate"], 0.75, places=3)
            flag_codes = {f["code"] for f in aud["venue_bias"]["flags"]}
            self.assertIn("target_venue_concentration_above_40pct", flag_codes)
            self.assertIn("query_venue_name_bias", flag_codes)
            self.assertEqual(aud["saturation_status"], "PARTIALLY_COMPLETE")

            # Validator & independent review escalate both R_target concentration and query bias
            val = validate_workspace(ws)
            self.assertTrue(val["literature"]["target_venue_concentration_bias"])
            self.assertTrue(val["literature"]["query_venue_bias"])
            rev = run_independent_review(ws)
            cats = {i["category"] for i in rev["review"]["issues"]}
            self.assertIn("target_venue_concentration_bias", cats)
            self.assertIn("query_venue_name_bias", cats)

            # Evidence-backed concentration justification clears target_venue_concentration_bias without padding irrelevant papers
            aud_just = audit_literature_coverage_and_bias(
                ws,
                concentration_justification="Subfield emerged in 2023-2025 with 3 primary benchmark papers concentrated at ICML; cross-domain checks in vision/stats returned no earlier equivalents.",
            )
            val_just = validate_workspace(ws)
            self.assertFalse(val_just["literature"]["target_venue_concentration_bias"])
            self.assertTrue(any(f.get("justified_override") for f in aud_just["venue_bias"]["flags"]))

            # Resource-limited & budget-exhausted honest stops + L0 isolation disclosure
            self.assertEqual(audit_literature_coverage_and_bias(ws, tool_limited=True)["saturation_status"], "TOOL_LIMITED")
            self.assertEqual(audit_literature_coverage_and_bias(ws, budget_exhausted=True)["saturation_status"], "BUDGET_EXHAUSTED")
            b_l0 = build_retrieval_brief(ws, role="novelty_reviewer", isolation_tier="L0")
            self.assertEqual(b_l0["isolation_tier"], "L0")
            self.assertIn("truly_independent=False", b_l0["brief_markdown"])

            # 3-way citation audit flags claim-support mismatch even when paper exists & full text accessed
            ca = record_citation_audit(
                ws,
                citation_key="icml1",
                claim_id="CLM-003",
                metadata_verified=True,
                full_text_accessed=True,
                claim_support="partial",
                evidence_location="Theorem 2, p. 6",
                missing_conditions=["Theorem 2 proves first-order stationarity only, not global non-convex convergence."],
                required_revision="Downgrade citation wording to first-order stationary convergence.",
            )
            self.assertEqual(ca["record"]["verification_status"], "needs_revision")

    def test_7_cli_lit_end_to_end_and_eval_harness_honesty(self) -> None:
        """Exercises `easyaris lit ...` CLI subcommands and offline evaluation harness."""
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws_cli"
            p_start = self._run_easyaris(
                ["start", "Research adapted Wasserstein Markov estimation targeting ICML", "-w", str(ws), "--no-venv", "--skip-probe"],
                cwd=Path(td),
            )
            self.assertEqual(p_start.returncode, 0, p_start.stderr)
            self.assertIn("Venue-blind retrieval brief:", p_start.stdout)

            p_space = self._run_easyaris(
                ["lit", "space", "--add-community", "Nonparametric Statistics", "--relevance", "methodological", "--keywords", "minimax rates,mixing processes", "--status", "completed"],
                cwd=ws,
            )
            self.assertEqual(p_space.returncode, 0, p_space.stderr)
            self.assertEqual(json.loads(p_space.stdout)["community_count"], 1)

            p_q = self._run_easyaris(
                ["lit", "log-query", "nonparametric minimax estimation Markov kernel", "--source", "arxiv", "--community", "Nonparametric Statistics", "--dimension", "equivalence"],
                cwd=ws,
            )
            self.assertEqual(p_q.returncode, 0, p_q.stderr)

            p_add = self._run_easyaris(
                ["lit", "add-paper", "--cite-key", "tsybakov2009", "--title", "Introduction to Nonparametric Estimation", "--authors", "A. B. Tsybakov", "--year", "2009", "--venue", "Springer", "--community", "Nonparametric Statistics", "--cross-domain", "--status", "verified_full_text"],
                cwd=ws,
            )
            self.assertEqual(p_add.returncode, 0, p_add.stderr)

            p_stat = self._run_easyaris(["lit", "status"], cwd=ws)
            self.assertEqual(p_stat.returncode, 0, p_stat.stderr)
            stat = json.loads(p_stat.stdout)
            self.assertEqual(stat["metrics"]["cross_domain_count"], 1)

        # Verify evaluation harness runs cleanly and NEVER pre-fills live LLM numbers
        p_eval = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts/eval_literature_retrieval.py"), "--offline-verify"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(p_eval.returncode, 0, p_eval.stderr)
        ev = json.loads(p_eval.stdout)
        self.assertTrue(ev["all_offline_checks_passed"])
        self.assertEqual(ev["live_llm_ab_comparison"]["status"], "pending_live_eval")
        self.assertEqual(
            ev["live_llm_ab_comparison"]["metrics"]["cross_domain_recall"]["new_system"],
            "pending_live_eval",
        )


if __name__ == "__main__":
    unittest.main()
