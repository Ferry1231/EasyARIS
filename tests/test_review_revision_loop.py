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


if __name__ == "__main__":
    unittest.main()
