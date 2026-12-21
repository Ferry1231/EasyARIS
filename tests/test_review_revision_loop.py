"""Tests for domain-routed independent paper review, 3-mode project-wide revision, and multi-round loop."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from _common import atomic_write_json, write_jsonl_atomic  # noqa: E402
from init_project import init_workspace  # noqa: E402
from ledger_validator import validate_workspace  # noqa: E402
from review_revision_engine import (  # noqa: E402
    DEFAULT_REVIEW_REVISION_ROUNDS,
    complete_project_revision,
    configure_review_loop,
    continue_review_loop,
    create_project_revision,
    export_external_review_prompt,
    get_default_review_rounds,
    import_external_review,
    parse_external_review_text,
    record_referee_findings,
    resolve_review_rubric,
    run_independent_review,
    start_review_loop,
    stop_review_loop,
)
from state_manager import load_state, transition_state  # noqa: E402


class TestReviewRevisionLoop(unittest.TestCase):
    def _run_easyaris(self, args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(REPO_ROOT / "easyaris"), *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            check=False,
        )

    def test_feature1_domain_and_venue_routed_independent_review(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)

            # 1) Mathematics / Annals workspace -> theory_math rubric
            ws_math = root / "ws_math"
            init_workspace(
                workspace=ws_math,
                prompt="Prove a sharp Turan density bound in extremal hypergraph theory targeting Annals of Mathematics.",
                skip_probe=True,
            )
            rub_math = resolve_review_rubric(ws_math)
            self.assertEqual(rub_math["domain_id"], "mathematics")
            self.assertEqual(rub_math["domain_family"], "theory_math")
            self.assertEqual(rub_math["venue_id"], "annals-of-mathematics")
            self.assertTrue(any("Proof" in d["dimension"] for d in rub_math["dimensions"]))

            # 2) Computer Systems / OSDI workspace -> systems_engineering rubric
            ws_sys = root / "ws_sys"
            init_workspace(
                workspace=ws_sys,
                prompt="Design dynamic KV cache scheduling for LLM inference systems targeting OSDI.",
                skip_probe=True,
            )
            rub_sys = resolve_review_rubric(ws_sys)
            self.assertEqual(rub_sys["domain_id"], "computer-systems")
            self.assertEqual(rub_sys["domain_family"], "systems_engineering")
            self.assertEqual(rub_sys["venue_id"], "osdi")
            self.assertTrue(any("Systems" in d["dimension"] for d in rub_sys["dimensions"]))

            # 3) Auto-customized unlisted domain -> custom_hybrid rubric routed from workspace custom registry
            ws_custom = root / "ws_custom"
            init_workspace(
                workspace=ws_custom,
                prompt="Conduct research in precision agriculture targeting Computers and Electronics in Agriculture.",
                skip_probe=True,
            )
            rub_custom = resolve_review_rubric(ws_custom)
            self.assertEqual(rub_custom["domain_family"], "custom_hybrid")
            self.assertEqual(rub_custom["domain_source"], "custom")
            self.assertTrue(len(rub_custom["mandatory_gates"]) >= 1)

            # 4) Run full independent review on verified smoke_math_project fixture
            ws_smoke = root / "smoke"
            shutil.copytree(REPO_ROOT / "tests" / "fixtures" / "smoke_math_project", ws_smoke)
            res = run_independent_review(ws_smoke)
            self.assertTrue(res["ok"])
            self.assertEqual(res["domain_family"], "theory_math")
            self.assertEqual(res["open_blockers"], 0)
            self.assertTrue((ws_smoke / res["review_file"]).is_file())
            self.assertTrue((ws_smoke / res["report_file"]).is_file())
            self.assertTrue((ws_smoke / res["packet_file"]).is_file())

            # Validate schema compliance of generated PEER_REV JSON
            audit = validate_workspace(ws_smoke)
            self.assertEqual(audit["reviews"]["errors"], [])

            # 5) Record isolated referee findings with a blocker; verify simulated pass is rejected
            rec = record_referee_findings(
                ws_smoke,
                res["review_id"],
                issues=[
                    {
                        "severity": "blocker",
                        "summary": "Theorem 1 misses boundary case x=0 in proof derivation.",
                        "recommendation": "Prove x=0 separately in proofs/theorem1.md and re-verify.",
                    }
                ],
                verdict="pass",  # must be overridden to 'revise' because open blocker exists
            )
            self.assertEqual(rec["verdict"], "revise")
            self.assertIn(rec["recommended_backtrack_state"], ("SCOUT", "EXECUTE"))
            saved_rev = json.loads((ws_smoke / rec["review_file"]).read_text(encoding="utf-8"))
            ref_issues = [i for i in saved_rev["issues"] if "boundary case x=0" in i["summary"]]
            self.assertEqual(len(ref_issues), 1)
            self.assertEqual(ref_issues[0]["project_layer"], "theory_proofs")
            self.assertEqual(ref_issues[0]["recommended_stage"], "EXECUTE")

    def test_feature2_project_wide_revision_all_three_modes_a_b_c(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            ws = root / "ws_rev"
            shutil.copytree(REPO_ROOT / "tests" / "fixtures" / "smoke_math_project", ws)

            # Add an unverified theorem claim to trigger upstream theory_proofs blocker
            write_jsonl_atomic(
                ws / "process" / "verification" / "claims" / "ledger.jsonl",
                [
                    {
                        "schema_version": "1.0",
                        "claim_id": "CLM-099",
                        "version": 1,
                        "kind": "theorem",
                        "statement": "Unproved universal certificate bound.",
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

            # Mode 2a: Internal independent review -> project-wide revision plan + backtrack reopen from STOP/PACKAGE
            rev_int = run_independent_review(ws)
            self.assertGreaterEqual(rev_int["open_blockers"], 1)
            plan_a = create_project_revision(ws, mode="internal", review_id=rev_int["review_id"], apply_backtrack=True)
            self.assertTrue(plan_a["ok"])
            self.assertEqual(plan_a["mode"], "internal")
            self.assertIn("theory_proofs", plan_a["affected_layers"])
            self.assertTrue((ws / plan_a["plan_file"]).is_file())
            self.assertTrue((ws / plan_a["response_file"]).is_file())
            self.assertIn(load_state(ws)["current_state"], ("EXECUTE", "SPECIFY", "SCOUT", "DECIDE"))

            # Mode 2b Step 1: Export self-contained External Model Review Prompt
            exp = export_external_review_prompt(ws)
            self.assertTrue(exp["ok"])
            prompt_file = ws / exp["prompt_file"]
            self.assertTrue(prompt_file.is_file())
            prompt_txt = prompt_file.read_text(encoding="utf-8")
            self.assertIn("External Independent Peer-Review Prompt", prompt_txt)
            self.assertIn("Mandatory Domain Verification Gates", prompt_txt)
            self.assertIn("easyaris revise --mode external", prompt_txt)

            # Mode 2b Step 2: Import structured JSON external model review (with simulated hype stripped)
            ext_json_reply = """Here is my independent review.
This is a Strong Accept / Oral (9/10) paper overall, except for two critical gaps:

```json
{
  "verdict": "pass",
  "summary": "Promising direction, clearly beats SOTA, but requires stronger baselines and a missing assumption.",
  "strengths": ["Clear formulation"],
  "issues": [
    {
      "severity": "blocker",
      "project_layer": "problem_scope",
      "target_claim_id": "CLM-099",
      "summary": "Missing compactness assumption in problem formulation.",
      "recommendation": "Add explicit compactness assumption in plans/ and claims/ledger.jsonl."
    },
    {
      "severity": "major",
      "project_layer": "experiments_baselines",
      "summary": "Missing comparison against tuned baseline solver on large benchmarks.",
      "recommendation": "Run baseline benchmark in src/ and record outputs in runs/."
    }
  ]
}
```
"""
            ext_file = root / "external_model_reply.md"
            ext_file.write_text(ext_json_reply, encoding="utf-8")
            imp = import_external_review(ws, review_file=ext_file, reviewer_model="External-Frontier-Model")
            self.assertTrue(imp["ok"])
            self.assertEqual(imp["verdict"], "revise")  # blocker overrides pass
            self.assertEqual(imp["open_blockers"], 1)
            self.assertEqual(imp["open_majors"], 1)
            self.assertEqual(imp["recommended_backtrack_state"], "SPECIFY")
            self.assertGreater(imp["review"]["stripped_hype_hits"], 0)
            self.assertEqual(validate_workspace(ws)["reviews"]["errors"], [])

            # Mode 2c: Directly supply a freeform Chinese/English external review and create project-wide revision plan
            zh_ext_text = """## 严重问题
- [致命] 相关工作遗漏了 2025 年最新文献对比，请补充完整全文核验。
## 主要不足
- 消融实验缺少多种子统计误差棒，需要在代码中补跑并重新记录实验目录。
## 次要建议
- 图 2 坐标轴字号偏小，请在论文排版阶段调整。
"""
            plan_c = create_project_revision(
                ws,
                mode="external",
                external_text=zh_ext_text,
                reviewer_model="Human-Reviewer-B",
            )
            self.assertTrue(plan_c["ok"])
            self.assertEqual(plan_c["mode"], "external")
            self.assertIn("literature", plan_c["affected_layers"])
            self.assertIn("experiments_baselines", plan_c["affected_layers"])
            self.assertIn("manuscript_figures", plan_c["affected_layers"])
            self.assertEqual(plan_c["recommended_backtrack_state"], "SCOUT")

            # Complete revision & verify issues are marked resolved
            done_c = complete_project_revision(
                ws,
                plan_c["revision_id"],
                summary="Verified 2025 references, ran 5-seed ablation, resized Figure 2.",
                resolve_all=True,
            )
            self.assertTrue(done_c["ok"])
            self.assertEqual(done_c["status"], "completed")
            self.assertEqual(done_c["remaining_open"], 0)

    def test_feature3_configurable_multi_round_loop_with_reports_and_manual_stop_continue(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws_loop"
            shutil.copytree(REPO_ROOT / "tests" / "fixtures" / "smoke_math_project", ws)

            # Default rounds must be 5 out of the box
            self.assertEqual(DEFAULT_REVIEW_REVISION_ROUNDS, 5)
            self.assertEqual(get_default_review_rounds(ws), 5)

            # User can customize default rounds via CLI (`review-loop config --default-rounds 3`)
            p_cfg = self._run_easyaris(["review-loop", "config", "--default-rounds", "3"], cwd=ws)
            self.assertEqual(p_cfg.returncode, 0, p_cfg.stderr)
            self.assertEqual(get_default_review_rounds(ws), 3)

            # Start loop via CLI (uses newly configured default = 3 rounds)
            p_start = self._run_easyaris(["review-loop", "start", "--json"], cwd=ws)
            self.assertEqual(p_start.returncode, 0, p_start.stderr)
            r1 = json.loads(p_start.stdout)
            self.assertEqual(r1["max_rounds"], 3)
            self.assertEqual(r1["current_round"], 1)
            self.assertEqual(r1["rounds_remaining"], 2)
            self.assertEqual(r1["status"], "awaiting_user_decision")
            self.assertTrue(r1["awaiting_user_decision"])
            self.assertTrue((ws / r1["report_file"]).is_file())
            self.assertTrue((ws / r1["revision_plan_file"]).is_file())
            self.assertTrue(load_state(ws)["paused"])

            # `easyaris report` must surface the active review_loop status
            p_rep = self._run_easyaris(["report", "--json"], cwd=ws)
            self.assertEqual(p_rep.returncode, 0, p_rep.stderr)
            rep_data = json.loads(p_rep.stdout)
            self.assertIsNotNone(rep_data["review_loop"])
            self.assertEqual(rep_data["review_loop"]["current_round"], 1)
            self.assertEqual(rep_data["review_loop"]["max_rounds"], 3)

            # Continue to Round 2 via CLI -> emits Round 2 report with delta & pauses again
            p_cont = self._run_easyaris(
                ["review-loop", "continue", "--summary", "Refined proofs and verified baselines", "--resolve-all", "--json"],
                cwd=ws,
            )
            self.assertEqual(p_cont.returncode, 0, p_cont.stderr)
            r2 = json.loads(p_cont.stdout)
            self.assertEqual(r2["current_round"], 2)
            self.assertEqual(r2["rounds_remaining"], 1)
            self.assertEqual(r2["status"], "awaiting_user_decision")
            r2_report_txt = (ws / r2["report_file"]).read_text(encoding="utf-8")
            self.assertIn("Round 2 / 3", r2_report_txt)
            self.assertIn("Round-over-Round Progress Delta", r2_report_txt)

            # User decides to manually stop after Round 2 report
            p_stop = self._run_easyaris(
                ["review-loop", "stop", "--reason", "Satisfied with quality after Round 2"],
                cwd=ws,
            )
            self.assertEqual(p_stop.returncode, 0, p_stop.stderr)
            stop_data = json.loads(p_stop.stdout)
            self.assertEqual(stop_data["status"], "stopped_by_user")
            self.assertEqual(stop_data["completed_rounds"], 2)
            self.assertFalse(load_state(ws)["paused"])
            self.assertTrue((ws / stop_data["final_summary_file"]).is_file())

            # Test running a 2-round loop all the way to natural completion
            l2_r1 = start_review_loop(ws, rounds=2)
            self.assertEqual(l2_r1["current_round"], 1)
            self.assertEqual(l2_r1["status"], "awaiting_user_decision")
            l2_r2 = continue_review_loop(ws, revision_summary="Final polish", resolve_all=True)
            self.assertEqual(l2_r2["current_round"], 2)
            self.assertEqual(l2_r2["rounds_remaining"], 0)
            self.assertEqual(l2_r2["status"], "completed")
            self.assertFalse(l2_r2["awaiting_user_decision"])
            self.assertTrue((ws / l2_r2["final_summary_file"]).is_file())

            # CLI shorthand check: `easyaris review prompt --json` and `easyaris revise --mode external-prompt --json`
            p_rp = self._run_easyaris(["review", "prompt", "--json"], cwd=ws)
            self.assertEqual(p_rp.returncode, 0, p_rp.stderr)
            self.assertTrue(json.loads(p_rp.stdout)["ok"])

            p_ep = self._run_easyaris(["revise", "--mode", "external-prompt", "--json"], cwd=ws)
            self.assertEqual(p_ep.returncode, 0, p_ep.stderr)
            self.assertTrue(json.loads(p_ep.stdout)["ok"])

    def test_venue_agnostic_literature_guardrail_and_tunnel_vision_audit(self) -> None:
        from _common import load_yaml_file, write_jsonl_atomic
        from handoff_builder import build_handoff_packet
        from ledger_validator import validate_workspace

        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "icml_lit_ws"
            summary = init_workspace(
                workspace=ws,
                prompt="帮我在人工智能领域研究视觉幻觉，面向 ICML",
                skip_probe=True,
            )
            self.assertEqual(summary["venue_id"], "icml")
            self.assertEqual(summary["literature_search_scope"], "all_venues_and_preprints")
            st = load_state(ws)
            self.assertEqual(st["literature_search_scope"], "all_venues_and_preprints")
            cfg = load_yaml_file(ws / "research.yaml")
            self.assertEqual(cfg["literature_search_scope"], "all_venues_and_preprints")
            self.assertFalse(cfg["guardrails"]["venue_restricted_literature_search"])

            icml_only_entries = [
                {
                    "schema_version": "1.0",
                    "cite_key": "alpha2023icml",
                    "title": "Alpha Study on Vision Alignment",
                    "authors": ["A. Researcher"],
                    "year": 2023,
                    "venue": "ICML 2023",
                    "identifier": "PMLR:202:1001",
                    "verification_status": "verified_full_text",
                },
                {
                    "schema_version": "1.0",
                    "cite_key": "beta2024icml",
                    "title": "Beta Study on Hallucination Decoding",
                    "authors": ["B. Researcher"],
                    "year": 2024,
                    "venue": "ICML 2024",
                    "identifier": "arXiv:2402.00001",
                    "verification_status": "verified_full_text",
                },
                {
                    "schema_version": "1.0",
                    "cite_key": "gamma2025icml",
                    "title": "Gamma Study on Multimodal Grounding",
                    "authors": ["C. Researcher"],
                    "year": 2025,
                    "venue": "International Conference on Machine Learning (ICML 2025)",
                    "identifier": "PMLR:235:2048",
                    "verification_status": "verified_full_text",
                },
            ]
            write_jsonl_atomic(ws / "process" / "literature" / "ledger.jsonl", icml_only_entries)

            # 1. Validator detects single-venue tunnel vision across ICML-only references
            audit1 = validate_workspace(ws)
            self.assertTrue(audit1["literature"]["single_venue_tunnel_vision"])
            self.assertEqual(audit1["literature"]["target_venue_matches"], 3)
            self.assertEqual(audit1["literature"]["other_venue_count"], 0)
            self.assertEqual(audit1["literature"]["preprint_count"], 0)
            self.assertTrue(
                any("single-venue literature tunnel vision" in w for w in audit1["literature"]["warnings"])
            )

            # 2. Independent peer review raises major SCOUT-routed issue & exposes venue tags in packets
            rev1 = run_independent_review(ws)
            tv_issues = [
                iss
                for iss in rev1["review"]["issues"]
                if iss.get("category") == "single_venue_literature_tunnel_vision"
            ]
            self.assertEqual(len(tv_issues), 1)
            self.assertEqual(tv_issues[0]["severity"], "major")
            self.assertEqual(tv_issues[0]["project_layer"], "literature")
            self.assertEqual(tv_issues[0]["recommended_stage"], "SCOUT")
            self.assertEqual(rev1["recommended_backtrack_state"], "SCOUT")

            packet_txt = (ws / rev1["packet_file"]).read_text(encoding="utf-8")
            self.assertIn("Literature Search Scope:", packet_txt)
            self.assertIn("[ICML 2024]", packet_txt)

            ext_prompt = export_external_review_prompt(ws)
            ext_txt = (ws / ext_prompt["prompt_file"]).read_text(encoding="utf-8")
            self.assertIn("Literature Search Scope:", ext_txt)
            self.assertIn("[ICML 2024]", ext_txt)

            handoff = build_handoff_packet(ws, role="critical_reviewer", round_num=1)
            handoff_txt = Path(handoff["md_path"]).read_text(encoding="utf-8")
            self.assertIn("all_venues_and_preprints", handoff_txt)
            self.assertIn("[ICML 2024]", handoff_txt)

            # 3. Adding an arXiv preprint clears tunnel vision immediately
            with_preprint = icml_only_entries + [
                {
                    "schema_version": "1.0",
                    "cite_key": "delta2025arxiv",
                    "title": "Cross-Modal Calibration Without Venue Bias",
                    "authors": ["D. Researcher"],
                    "year": 2025,
                    "venue": "arXiv preprint",
                    "identifier": "arXiv:2501.09999",
                    "verification_status": "verified_full_text",
                }
            ]
            write_jsonl_atomic(ws / "process" / "literature" / "ledger.jsonl", with_preprint)
            audit2 = validate_workspace(ws)
            self.assertFalse(audit2["literature"]["single_venue_tunnel_vision"])
            self.assertEqual(audit2["literature"]["preprint_count"], 1)
            rev2 = run_independent_review(ws)
            self.assertFalse(
                any(
                    iss.get("category") == "single_venue_literature_tunnel_vision"
                    for iss in rev2["review"]["issues"]
                )
            )

            # 4. Adding a different conference/journal (e.g. CVPR / JMLR) also clears tunnel vision
            with_other_venue = icml_only_entries + [
                {
                    "schema_version": "1.0",
                    "cite_key": "eps2024cvpr",
                    "title": "Visual Grounding Under Distribution Shift",
                    "authors": ["E. Researcher"],
                    "year": 2024,
                    "venue": "CVPR 2024",
                    "identifier": "doi:10.1109/CVPR.2024.0001",
                    "verification_status": "verified_full_text",
                }
            ]
            write_jsonl_atomic(ws / "process" / "literature" / "ledger.jsonl", with_other_venue)
            audit3 = validate_workspace(ws)
            self.assertFalse(audit3["literature"]["single_venue_tunnel_vision"])
            self.assertEqual(audit3["literature"]["other_venue_count"], 1)

    def test_parallel_outer_peer_review_panel_and_anti_premature_loop_early_stop(self) -> None:
        from _common import read_jsonl

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            ws = root / "ws_panel_loop"
            shutil.copytree(REPO_ROOT / "tests" / "fixtures" / "smoke_math_project", ws)

            # Mark fixture literature verified_full_text so deterministic pre-audit is 100% clean (0 blockers/majors/minors)
            lit_path = ws / "process" / "literature" / "ledger.jsonl"
            lit_entries = read_jsonl(lit_path)
            for item in lit_entries:
                item["verification_status"] = "verified_full_text"
            write_jsonl_atomic(lit_path, lit_entries)

            # 1. Deterministic pre-audit alone MUST emit pending_panel_review (NEVER final 'pass')
            rev = run_independent_review(ws)
            self.assertEqual(rev["pre_audit_verdict"], "clean")
            self.assertEqual(rev["qualitative_review_status"], "pending_panel_review")
            self.assertEqual(rev["verdict"], "pending_panel_review")
            self.assertEqual(
                rev["expected_personas"],
                ["adversarial_skeptic", "empirical_pragmatist", "novelty_positioning_referee"],
            )
            self.assertTrue((ws / rev["panel_manifest"]).is_file())
            self.assertEqual(validate_workspace(ws)["reviews"]["errors"], [])

            # 2. Starting a 5-round loop with --stop-on-pass MUST NOT converge at Round 1 on deterministic pre-audit!
            p_start = self._run_easyaris(
                ["review-loop", "start", "--rounds", "5", "--stop-on-pass", "--json"],
                cwd=ws,
            )
            self.assertEqual(p_start.returncode, 0, p_start.stderr)
            r1 = json.loads(p_start.stdout)
            self.assertEqual(r1["current_round"], 1)
            self.assertEqual(r1["max_rounds"], 5)
            self.assertEqual(r1["min_rounds"], 2)
            self.assertEqual(r1["status"], "awaiting_user_decision")
            self.assertEqual(r1["qualitative_review_status"], "pending_panel_review")
            self.assertEqual(r1["verdict"], "pending_panel_review")
            self.assertTrue((ws / r1["panel_manifest"]).is_file())

            # 3. Record Round 1 parallel multi-persona panel where 2 vote pass and 1 catches a blocker
            r1_panel_file = root / "r1_panel.json"
            atomic_write_json(
                r1_panel_file,
                {
                    "adversarial_skeptic": {
                        "verdict": "revise",
                        "summary": "Found an edge-case range gap in proof derivation.",
                        "attempted_falsifications": [{"check": "Tested boundary n=2049 underflow"}],
                        "issues": [
                            {
                                "severity": "blocker",
                                "summary": "Theorem proof fails to guard normal-range underflow at n=2049.",
                                "recommendation": "Add explicit normal-range guard in proofs/ and re-verify.",
                            }
                        ],
                    },
                    "empirical_pragmatist": {
                        "verdict": "pass",
                        "summary": "Baselines and recorded metrics replay cleanly.",
                        "attempted_falsifications": [{"check": "Re-ran recorded benchmark"}],
                        "issues": [],
                    },
                    "novelty_positioning_referee": {
                        "verdict": "pass",
                        "summary": "Cross-venue and preprint literature coverage is balanced.",
                        "attempted_falsifications": [{"check": "Checked SIAM and arXiv prior art"}],
                        "issues": [],
                    },
                },
            )
            p_rec1 = self._run_easyaris(
                ["review-loop", "record-panel", "--panel-file", str(r1_panel_file)],
                cwd=ws,
            )
            self.assertEqual(p_rec1.returncode, 0, p_rec1.stderr)
            rec1 = json.loads(p_rec1.stdout)
            self.assertEqual(rec1["qualitative_review_status"], "recorded")
            self.assertEqual(rec1["verdict"], "revise")
            self.assertEqual(rec1["open_blockers"], 1)
            self.assertEqual(rec1["unique_critical_preserved"], 1)
            self.assertEqual(rec1["loop_sync"]["loop_status"], "awaiting_user_decision")
            r1_report_txt = (ws / r1["report_file"]).read_text(encoding="utf-8")
            self.assertIn("Multi-Persona Review Panel Synthesis", r1_report_txt)
            self.assertIn("Panel Disagreements & Unique Catches", r1_report_txt)
            self.assertIn("normal-range underflow at n=2049", r1_report_txt)

            # 4. Continue to Round 2 (still awaits Round 2 qualitative panel review before converging)
            p_c2 = self._run_easyaris(
                ["review-loop", "continue", "--summary", "Added normal-range guard and verified", "--resolve-all", "--json"],
                cwd=ws,
            )
            self.assertEqual(p_c2.returncode, 0, p_c2.stderr)
            r2 = json.loads(p_c2.stdout)
            self.assertEqual(r2["current_round"], 2)
            self.assertEqual(r2["status"], "awaiting_user_decision")
            self.assertEqual(r2["verdict"], "pending_panel_review")

            # 5. Record unanimous clean Round 2 panel -> now min_rounds=2 & zero open issues -> legitimately converges!
            r2_panel_file = root / "r2_panel.json"
            atomic_write_json(
                r2_panel_file,
                {
                    "adversarial_skeptic": {
                        "verdict": "pass",
                        "attempted_falsifications": [{"check": "Re-tested n=2049 & boundary x=+-1"}],
                        "issues": [],
                    },
                    "empirical_pragmatist": {
                        "verdict": "pass",
                        "attempted_falsifications": [{"check": "Re-checked timing & multi-seed runs"}],
                        "issues": [],
                    },
                    "novelty_positioning_referee": {
                        "verdict": "pass",
                        "attempted_falsifications": [{"check": "Confirmed scope matches proved theorem"}],
                        "issues": [],
                    },
                },
            )
            p_rec2 = self._run_easyaris(
                ["review-loop", "record-panel", "--panel-file", str(r2_panel_file)],
                cwd=ws,
            )
            self.assertEqual(p_rec2.returncode, 0, p_rec2.stderr)
            rec2 = json.loads(p_rec2.stdout)
            self.assertEqual(rec2["verdict"], "pass")
            self.assertEqual(rec2["loop_sync"]["loop_status"], "converged")
            self.assertTrue(rec2["loop_sync"]["converged"])
            self.assertTrue((ws / rec2["loop_sync"]["final_summary_file"]).is_file())

            # 6. Without --stop-on-pass, a 5-round loop runs all 5 rounds cleanly
            l5 = start_review_loop(ws, rounds=5, stop_on_pass=False)
            self.assertEqual(l5["current_round"], 1)
            self.assertEqual(l5["status"], "awaiting_user_decision")
            for expected_rnd in (2, 3, 4, 5):
                nxt = continue_review_loop(ws, revision_summary=f"Completed round {expected_rnd - 1}", resolve_all=True)
                self.assertEqual(nxt["current_round"], expected_rnd)
                if expected_rnd < 5:
                    self.assertEqual(nxt["status"], "awaiting_user_decision")
                else:
                    self.assertEqual(nxt["status"], "completed")

    def test_structure_aware_external_review_markdown_parser_avoids_119_bogus_issues(self) -> None:
        # Modeled on real user external review containing headings, schedule tables, code blocks, and multi-line items
        complex_md = """---
title: External Review Notes
reviewer: Senior Referee
---

# 审稿与投稿建议

日期：2026-12-17
目标期刊：SIAM Journal on Numerical Analysis
评分：6/10

---

## 总体评价
本文对路径图结构化病态诊断给出了较好的前向误差控制，但核心假设与实验协议仍有关键缺口。

## 投稿时间表

| 阶段 | 截止日期 | 目标里程碑 |
| :--- | :--- | :--- |
| 第一阶段 | 2026-12-20 | 补全定理假设与证明 |
| 第二阶段 | 2026-12-25 | 重跑高精度对照实验 |
| 第三阶段 | 2026-12-30 | 完成定稿排版 |

## 严重问题

1. **CLM-001 缺少正规数范围边界假设：**
   在 2049 节点均匀链上存在浮点下溢，证明中未显式声明输入满足正规数下界。
   - 影响：结论在极小权值区间失效。
   - 修改建议：在 `plans/PLAN-001.json` 与 `proofs/` 中补齐正规数范围条件并复测。

## 主要问题清单

| 编号 | 严重程度 | 问题描述 | 修改建议 |
| :--- | :---: | :--- | :--- |
| E01 | 严重 | 缺少与精确固定谱轨道定理的严格等价证明（CLM-002） | 补写完整推导并在 proofs/ 中给出反例边界 |
| E02 | 主要 | 实验缺少多种子强基线对比与配对误差棒 | 在 src/ 补跑 5 种子实验并用 run record 记录 |
| E03 | 次要 | 图 3 坐标轴刻度标签略小 | 在论文排版阶段微调字体大小 |

## 技术附录：复现脚本片段

### 附录 A：示例检查代码

```python
import math
for n in [65, 257, 2049]:
    # This code line must NEVER become an EXT issue!
    print(n, math.ldexp(1.0, -1022))
```

### 附录 B：参考链接说明
- 本节仅记录投稿格式参考，不属于审稿缺陷。
"""
        parsed = parse_external_review_text(complex_md)
        # Must extract ONLY the 4 real issues (1 numbered blocker + 3 rows from the issue table), NOT 119 lines!
        self.assertEqual(len(parsed["issues"]), 4, f"Unexpected parsed issues: {parsed['issues']}")
        by_sev = [i["severity"] for i in parsed["issues"]]
        self.assertEqual(by_sev, ["blocker", "blocker", "major", "minor"])
        self.assertEqual(parsed["issues"][0]["target_claim_id"], "CLM-001")
        self.assertIn("补齐正规数范围条件", parsed["issues"][0]["recommendation"])
        self.assertEqual(parsed["issues"][1]["issue_id"], "E01")
        self.assertEqual(parsed["issues"][1]["target_claim_id"], "CLM-002")
        self.assertEqual(parsed["issues"][2]["issue_id"], "E02")
        self.assertEqual(parsed["issues"][3]["issue_id"], "E03")

        # Verify zero leaked headings, code lines, divider lines, or schedule table rows
        joined = " ".join(i["summary"] for i in parsed["issues"])
        for bogus in ("审稿与投稿建议", "投稿时间表", "2026-12-20", "import math", "ldexp", "---", "| :---"):
            self.assertNotIn(bogus, joined)

        # Inline semicolon-separated --text still parses cleanly into distinct severity items
        inline_parsed = parse_external_review_text(
            "Blocker: Theorem 2 misses compactness assumption; Major: add multi-seed baseline on ImageNet-C"
        )
        self.assertEqual(len(inline_parsed["issues"]), 2)
        self.assertEqual(inline_parsed["issues"][0]["severity"], "blocker")
        self.assertEqual(inline_parsed["issues"][1]["severity"], "major")


if __name__ == "__main__":
    unittest.main()
