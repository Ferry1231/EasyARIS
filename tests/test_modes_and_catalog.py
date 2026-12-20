"""Tests for 24-domain / 97-venue style catalog, 4-level inference (Domain/Direction/Topic/Idea), and custom mode registration."""

from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
TEMPLATES_DIR = REPO_ROOT / "skills" / "autoresearch" / "assets" / "templates"
INSTALLERS_DIR = REPO_ROOT / "installers"
for p in (SCRIPTS_DIR, INSTALLERS_DIR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import ar_cli  # noqa: E402
import catalog_manager  # noqa: E402
import install_skill  # noqa: E402
from init_project import init_workspace  # noqa: E402
from mode_router import infer_research_config  # noqa: E402


class TestModesAndCatalog(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp_root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_builtin_24_domains_97_venues_guides_exist_and_profiles_removed(self) -> None:
        # Legacy profiles/ folder should be cleanly gone
        self.assertFalse((REPO_ROOT / "skills" / "autoresearch" / "references" / "profiles").exists())

        cat = catalog_manager.load_catalog()
        domains = cat["domains"]
        venues = cat["venues"]

        builtin_d = [d for d in domains.values() if d.get("source") == "builtin"]
        builtin_v = [v for v in venues.values() if v.get("source") == "builtin"]

        self.assertEqual(len(builtin_d), 24)
        self.assertEqual(sorted(d["number"] for d in builtin_d), list(range(1, 25)))
        self.assertGreaterEqual(len(builtin_v), 96)

        for d in builtin_d:
            self.assertNotIn("legacy_profile", d)
            self.assertGreaterEqual(len(d["venue_ids"]), 4, f"{d['id']} has < 4 venues")
            self.assertGreaterEqual(len(d["example_directions"]), 4, f"{d['id']} missing example_directions")
            guide = catalog_manager.resolve_guide_file(d)
            self.assertTrue(guide.is_file(), f"Missing domain guide: {guide}")
            text = guide.read_text(encoding="utf-8")
            self.assertIn(d["name_en"], text)
            self.assertIn(d["name_zh"], text)
            self.assertIn("The agent itself drives scientific discovery", text)
            self.assertIn("Literature search is always venue-agnostic", text)

        for v in builtin_v:
            self.assertIn(v["domain_id"], domains)
            guide = catalog_manager.resolve_guide_file(v)
            self.assertTrue(guide.is_file(), f"Missing venue guide: {guide}")
            text = guide.read_text(encoding="utf-8")
            self.assertIn(v["name"], text)
            self.assertIn("Literature Search Scope (Non-Negotiable)", text)
            self.assertIn("Common Rejection Modes", text)

    def test_four_level_granularity_inference_domain_direction_topic_idea(self) -> None:
        # L1: domain-driven -> adaptive
        r1 = infer_research_config("帮我在人工智能领域，并完成一项面向 NeurIPS 的研究")
        self.assertEqual(r1["entry_mode"], "domain-driven")
        self.assertEqual(r1["oversight_mode"], "review-on-demand")
        self.assertEqual(r1["progression_mode"], "adaptive")
        self.assertEqual(r1["domain_id"], "artificial-intelligence")
        self.assertEqual(r1["venue_id"], "neurips")
        self.assertEqual(r1["literature_search_scope"], "all_venues_and_preprints")

        # L2: direction-driven across multiple real domains (AI/Multimodal, Systems/LLM Inference, OR/OT, Physics/QI)
        r2a = infer_research_config("帮我在人工智能的多模态大模型方向，完成一项面向 CVPR 的研究")
        self.assertEqual(r2a["entry_mode"], "direction-driven")
        self.assertEqual(r2a["progression_mode"], "adaptive")
        self.assertEqual(r2a["domain_id"], "artificial-intelligence")
        self.assertEqual(r2a["direction_hint"], "多模态大模型")
        self.assertEqual(r2a["venue_id"], "cvpr")

        r2b = infer_research_config("帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究")
        self.assertEqual(r2b["entry_mode"], "direction-driven")
        self.assertEqual(r2b["domain_id"], "computer-systems")
        self.assertEqual(r2b["direction_hint"], "LLM 推理系统")
        self.assertEqual(r2b["venue_id"], "osdi")

        r2c = infer_research_config("帮我在运筹学的最优传输方向，完成一项面向 Mathematical Programming 的研究")
        self.assertEqual(r2c["entry_mode"], "direction-driven")
        self.assertEqual(r2c["domain_id"], "operations-research")
        self.assertEqual(r2c["direction_hint"], "最优传输")
        self.assertEqual(r2c["venue_id"], "mathematical-programming")

        r2d = infer_research_config("帮我在理论物理的量子信息方向，完成一项面向 PRL 的研究")
        self.assertEqual(r2d["entry_mode"], "direction-driven")
        self.assertEqual(r2d["domain_id"], "physics")
        self.assertEqual(r2d["direction_hint"], "量子信息")
        self.assertEqual(r2d["venue_id"], "prl")

        # L3: topic-driven -> multi-candidate
        r3a = infer_research_config("帮我在 LLM 推理系统中研究 KV Cache 管理问题，面向 OSDI")
        self.assertEqual(r3a["entry_mode"], "topic-driven")
        self.assertEqual(r3a["progression_mode"], "multi-candidate")
        self.assertEqual(r3a["domain_id"], "computer-systems")
        self.assertEqual(r3a["venue_id"], "osdi")

        r3b = infer_research_config("帮我在人工智能的 Agent 方向研究持续学习问题，面向 ICML")
        self.assertEqual(r3b["entry_mode"], "topic-driven")
        self.assertEqual(r3b["progression_mode"], "multi-candidate")
        self.assertEqual(r3b["domain_id"], "artificial-intelligence")
        self.assertEqual(r3b["venue_id"], "icml")

        # L4: idea-driven -> focused
        r4a = infer_research_config("基于跨模态一致性的视觉幻觉抑制方法，帮我面向 NeurIPS 验证并写稿")
        self.assertEqual(r4a["entry_mode"], "idea-driven")
        self.assertEqual(r4a["progression_mode"], "focused")
        self.assertEqual(r4a["domain_id"], "artificial-intelligence")
        self.assertEqual(r4a["venue_id"], "neurips")

        r4b = infer_research_config("利用稀疏 SOS 证书改进特定超图的 Turán 密度上界，面向 JAMS")
        self.assertEqual(r4b["entry_mode"], "idea-driven")
        self.assertEqual(r4b["progression_mode"], "focused")
        self.assertEqual(r4b["domain_id"], "mathematics")
        self.assertEqual(r4b["venue_id"], "jams")

        r4c = infer_research_config("基于链式稀疏 SOS 的多边际鞅最优传输数据驱动可认证界，面向 Mathematical Programming")
        self.assertEqual(r4c["entry_mode"], "idea-driven")
        self.assertEqual(r4c["progression_mode"], "focused")
        self.assertEqual(r4c["domain_id"], "operations-research")
        self.assertEqual(r4c["venue_id"], "mathematical-programming")

        # Oversight + portfolio + explicit override checks
        r5 = infer_research_config("全自动在密码学领域同时维护多个独立课题，面向CRYPTO")
        self.assertEqual(r5["oversight_mode"], "autonomous")
        self.assertEqual(r5["progression_mode"], "portfolio")
        self.assertEqual(r5["domain_id"], "cryptography-security")
        self.assertEqual(r5["venue_id"], "crypto")

        r6 = infer_research_config(
            "帮我在人工智能领域做一篇 NeurIPS 研究",
            entry_mode="direction-driven",
            oversight_mode="guided",
            progression_mode="focused",
        )
        self.assertEqual(r6["entry_mode"], "direction-driven")
        self.assertEqual(r6["oversight_mode"], "guided")
        self.assertEqual(r6["progression_mode"], "focused")

    def test_zero_friction_workspace_init_from_single_prompt(self) -> None:
        ws = self.tmp_root / "prompt_ws"
        summary = init_workspace(
            workspace=ws,
            prompt="帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究",
            skip_probe=True,
        )
        self.assertEqual(summary["domain_id"], "computer-systems")
        self.assertEqual(summary["direction_hint"], "LLM 推理系统")
        self.assertEqual(summary["venue_id"], "osdi")
        self.assertEqual(summary["entry_mode"], "direction-driven")
        self.assertEqual(summary["mode"], "review-on-demand")
        self.assertEqual(summary["progression_mode"], "adaptive")
        self.assertEqual(summary["page_limit"], 12)
        self.assertIn("references/domains/computer-systems.md", summary["mode_guides"])
        self.assertIn("references/venues/computer-systems/osdi.md", summary["mode_guides"])
        self.assertTrue((ws / "process" / "planning" / "tracks" / "tracks.json").is_file())

    def test_custom_domain_and_venue_registration_with_auto_guides_and_inference(self) -> None:
        custom_dir = self.tmp_root / "custom_registry"

        rc1 = ar_cli.main(
            [
                "catalog",
                "--custom-dir",
                str(custom_dir),
                "add-domain",
                "--from-json",
                str(TEMPLATES_DIR / "custom_domain_spec.json"),
            ]
        )
        self.assertEqual(rc1, 0)

        rc2 = ar_cli.main(
            [
                "catalog",
                "--custom-dir",
                str(custom_dir),
                "add-venue",
                "--from-json",
                str(TEMPLATES_DIR / "custom_venue_spec.json"),
            ]
        )
        self.assertEqual(rc2, 0)

        dom_guide = custom_dir / "references" / "domains" / "quantum-information-engineering.md"
        venue_guide = custom_dir / "references" / "venues" / "quantum-information-engineering" / "prx-quantum.md"
        self.assertTrue(dom_guide.is_file())
        self.assertTrue(venue_guide.is_file())
        self.assertIn("PRX Quantum", dom_guide.read_text(encoding="utf-8"))
        self.assertIn("Quantum Information & Error Correction", dom_guide.read_text(encoding="utf-8"))
        self.assertIn("PRX Quantum", venue_guide.read_text(encoding="utf-8"))

        # Single-sentence auto-inference recognizes the custom domain, direction, and journal!
        inferred = infer_research_config(
            "帮我在量子纠错方向，完成一项面向 PRX Quantum 的研究",
            custom_dir=custom_dir,
        )
        self.assertEqual(inferred["entry_mode"], "direction-driven")
        self.assertEqual(inferred["domain_id"], "quantum-information-engineering")
        self.assertEqual(inferred["venue_id"], "prx-quantum")
        self.assertEqual(inferred["page_limit"], 18)

        # Attach custom venue to a built-in domain
        res_ai_v = catalog_manager.add_custom_venue(
            venue_id="aaai-custom",
            domain_id="artificial-intelligence",
            name="AAAI Conference on Artificial Intelligence",
            short_name="AAAI",
            venue_type="conference",
            typical_page_limit=7,
            custom_dir=custom_dir,
        )
        self.assertTrue(res_ai_v["ok"])
        self.assertTrue(Path(res_ai_v["guide_file"]).is_file())

        # Refuses overwriting built-in domain or venue
        with self.assertRaises(ValueError):
            catalog_manager.add_custom_domain(
                domain_id="mathematics",
                name_en="Fake Math",
                custom_dir=custom_dir,
            )
        with self.assertRaises(ValueError):
            catalog_manager.add_custom_venue(
                venue_id="neurips",
                domain_id="artificial-intelligence",
                name="Fake NeurIPS",
                custom_dir=custom_dir,
            )

        rm = catalog_manager.remove_custom_entry(
            domain_id="quantum-information-engineering",
            custom_dir=custom_dir,
        )
        self.assertIn("domain:quantum-information-engineering", rm["removed"])
        self.assertIn("venue:prx-quantum", rm["removed"])
        self.assertFalse(dom_guide.exists())
        self.assertFalse(venue_guide.exists())

    def test_export_zip_bundles_domains_registry_without_legacy_profiles(self) -> None:
        zip_path = self.tmp_root / "full_skill.zip"
        install_skill.run_installer(hosts=[], export_zip=zip_path)
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = set(zf.namelist())
            self.assertIn("autoresearch/registry/domains.json", names)
            self.assertIn("autoresearch/registry/venues.json", names)
            self.assertIn("autoresearch/references/usage-modes.md", names)
            self.assertIn("autoresearch/references/domains/mathematics.md", names)
            self.assertIn("autoresearch/references/venues/artificial-intelligence/neurips.md", names)
            self.assertFalse(any("references/profiles/" in n for n in names))
            self.assertFalse(any("references/disciplines/" in n for n in names))

    def test_out_of_catalog_domain_and_venue_detection_and_auto_customization_e2e(self) -> None:
        from build_release_bundle import build_release_bundle
        from handoff_builder import build_handoff_packet
        from ledger_validator import validate_workspace
        from state_manager import get_resume_summary
        from track_manager import add_track, init_portfolio_subproject

        # 1. Read-only infer detects unlisted CN domain + unlisted journal cleanly
        r_cn = infer_research_config(
            "帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture"
        )
        self.assertFalse(r_cn["domain_in_catalog"])
        self.assertTrue(r_cn["needs_custom_domain"])
        self.assertEqual(r_cn["domain_id"], "precision-agriculture")
        self.assertFalse(r_cn["venue_in_catalog"])
        self.assertTrue(r_cn["needs_custom_venue"])
        self.assertEqual(r_cn["venue_id"], "computers-and-electronics-in-agriculture")
        self.assertEqual(r_cn["entry_mode"], "topic-driven")
        self.assertEqual(r_cn["progression_mode"], "multi-candidate")

        # 2. Pure non-ASCII unseen domain generates stable ASCII slug + preserves Chinese alias
        r_unseen = infer_research_config(
            "帮我在敦煌文献数字化保护领域完成一项面向 Digital Scholarship in the Humanities 的研究"
        )
        self.assertFalse(r_unseen["domain_in_catalog"])
        self.assertTrue(r_unseen["domain_id"].startswith("custom-domain-"))
        self.assertFalse(r_unseen["venue_in_catalog"])
        self.assertEqual(r_unseen["venue_id"], "digital-scholarship-in-the-humanities")

        # 3. Built-in domain + unlisted venue auto-detects ONLY venue as unlisted
        r_ven_only = infer_research_config("Help me do research in robotics targeting CoRL")
        self.assertTrue(r_ven_only["domain_in_catalog"])
        self.assertEqual(r_ven_only["domain_id"], "robotics-engineering")
        self.assertFalse(r_ven_only["venue_in_catalog"])
        self.assertEqual(r_ven_only["venue_id"], "corl")

        # 4. Compound unlisted domain overlapping a built-in substring ("机器人") is NOT misclassified
        r_overlap = infer_research_config(
            "帮我在精准农业与农业机器人领域，完成一项面向 Computers and Electronics in Agriculture 的研究"
        )
        self.assertFalse(r_overlap["domain_in_catalog"])
        self.assertNotEqual(r_overlap["domain_id"], "robotics-engineering")

        # 5. Zero-friction init automatically scaffolds workspace-local custom templates & guides
        ws = self.tmp_root / "agri_auto_ws"
        summary = init_workspace(
            workspace=ws,
            prompt="Help me conduct research in precision agriculture on crop disease hyperspectral monitoring targeting Computers and Electronics in Agriculture",
            progression_mode="portfolio",
            skip_probe=True,
        )
        self.assertFalse(summary["domain_in_catalog"])
        self.assertTrue(summary["custom_domain_auto_created"])
        self.assertFalse(summary["venue_in_catalog"])
        self.assertTrue(summary["custom_venue_auto_created"])
        self.assertEqual(summary["custom_registry_dir"], ".autoresearch/custom_registry")

        dom_guide = ws / ".autoresearch/custom_registry/references/domains/precision-agriculture.md"
        ven_guide = (
            ws
            / ".autoresearch/custom_registry/references/venues/precision-agriculture/computers-and-electronics-in-agriculture.md"
        )
        self.assertTrue(dom_guide.is_file())
        self.assertTrue(ven_guide.is_file())
        self.assertIn("Auto-Customization Refinement Protocol", dom_guide.read_text(encoding="utf-8"))
        self.assertIn("Auto-Customization Refinement Protocol", ven_guide.read_text(encoding="utf-8"))

        # 6. Validate, resume, blind handoff, portfolio subproject, and release work seamlessly
        audit = validate_workspace(ws)
        self.assertTrue(audit["ok"])
        self.assertFalse(any("mode_guide file not found" in w for w in audit["warnings"]))

        resume = get_resume_summary(ws)
        self.assertEqual(resume["custom_registry_dir"], ".autoresearch/custom_registry")
        self.assertTrue(resume["custom_domain_auto_created"])
        self.assertIn("Review and enrich", resume["recommended_next_action"])

        import json

        pkt = build_handoff_packet(ws, role="critical_reviewer", round_num=1)
        pkt_body = json.loads(Path(pkt["json_path"]).read_text(encoding="utf-8"))
        self.assertIn(
            ".autoresearch/custom_registry/references/domains/precision-agriculture.md",
            pkt_body["mode_guides"],
        )
        self.assertIn(
            ".autoresearch/custom_registry/references/domains/precision-agriculture.md",
            Path(pkt["md_path"]).read_text(encoding="utf-8"),
        )

        add_track(
            ws,
            track_id="TRK-001",
            title="Hyperspectral Red-Edge Index",
            hypothesis="Early leaf-blight detection via sparse band selection",
        )
        sub = init_portfolio_subproject(ws, track_id="TRK-001", skip_probe=True)
        self.assertTrue(sub["ok"])
        self.assertEqual(sub["subproject"]["domain_id"], "precision-agriculture")
        self.assertEqual(sub["subproject"]["venue_id"], "computers-and-electronics-in-agriculture")

        rel = build_release_bundle(ws)
        self.assertTrue((ws / "release/reports/disclosure.md").is_file())
        disc = (ws / "release/reports/disclosure.md").read_text(encoding="utf-8")
        self.assertIn("auto-customized domain", disc)
        self.assertIn("auto-customized venue", disc)
        self.assertEqual(rel["bundle_status"], "incomplete_budget_stop")


if __name__ == "__main__":
    unittest.main()
