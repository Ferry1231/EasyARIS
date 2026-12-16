"""Tests for 24-discipline / 97-venue catalog, single-sentence mode inference, and custom mode registration."""

from __future__ import annotations

import json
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

    def test_builtin_24_disciplines_97_venues_and_guides_exist(self) -> None:
        cat = catalog_manager.load_catalog()
        disciplines = cat["disciplines"]
        venues = cat["venues"]

        builtin_d = [d for d in disciplines.values() if d.get("source") == "builtin"]
        builtin_v = [v for v in venues.values() if v.get("source") == "builtin"]

        self.assertEqual(len(builtin_d), 24)
        self.assertEqual(sorted(d["number"] for d in builtin_d), list(range(1, 25)))
        self.assertGreaterEqual(len(builtin_v), 96)

        for d in builtin_d:
            self.assertGreaterEqual(len(d["venue_ids"]), 4, f"{d['id']} has < 4 venues")
            guide = catalog_manager.resolve_guide_file(d)
            self.assertTrue(guide.is_file(), f"Missing discipline guide: {guide}")
            text = guide.read_text(encoding="utf-8")
            self.assertIn(d["name_en"], text)
            self.assertIn(d["name_zh"], text)

        for v in builtin_v:
            self.assertIn(v["discipline_id"], disciplines)
            guide = catalog_manager.resolve_guide_file(v)
            self.assertTrue(guide.is_file(), f"Missing venue guide: {guide}")
            text = guide.read_text(encoding="utf-8")
            self.assertIn(v["name"], text)
            self.assertIn("Common Rejection Modes", text)

    def test_zero_friction_single_sentence_inference_cn_and_en(self) -> None:
        # 1. Domain-driven CN + NeurIPS -> domain-driven, review-on-demand, adaptive
        r1 = infer_research_config("帮我在人工智能领域，并完成一项面向 NeurIPS 的研究")
        self.assertEqual(r1["entry_mode"], "domain-driven")
        self.assertEqual(r1["oversight_mode"], "review-on-demand")
        self.assertEqual(r1["progression_mode"], "adaptive")
        self.assertEqual(r1["discipline_id"], "artificial-intelligence")
        self.assertEqual(r1["venue_id"], "neurips")
        self.assertEqual(r1["page_limit"], 9)

        # 2. Idea-driven CN + ICML -> idea-driven, focused
        r2 = infer_research_config("我有一个idea：用稀疏投影加速最优传输，面向ICML验证")
        self.assertEqual(r2["entry_mode"], "idea-driven")
        self.assertEqual(r2["oversight_mode"], "review-on-demand")
        self.assertEqual(r2["progression_mode"], "focused")
        self.assertEqual(r2["venue_id"], "icml")
        self.assertEqual(r2["page_limit"], 8)

        # 3. Topic-driven CN + CAV + multi-candidate
        r3 = infer_research_config("帮我在形式化验证领域研究 SMT 求解器并行启发式，面向 CAV，同时探索多个方向优胜劣汰")
        self.assertEqual(r3["entry_mode"], "topic-driven")
        self.assertEqual(r3["progression_mode"], "multi-candidate")
        self.assertEqual(r3["discipline_id"], "formal-methods")
        self.assertEqual(r3["venue_id"], "cav")

        # 4. Autonomous + portfolio + CRYPTO
        r4 = infer_research_config("全自动在密码学领域同时维护多个独立课题，面向CRYPTO")
        self.assertEqual(r4["oversight_mode"], "autonomous")
        self.assertEqual(r4["progression_mode"], "portfolio")
        self.assertEqual(r4["discipline_id"], "cryptography-security")
        self.assertEqual(r4["venue_id"], "crypto")

        # 5. Guided English prompt targeting Mathematical Finance
        r5 = infer_research_config("Guided research on rough volatility pricing targeting Mathematical Finance")
        self.assertEqual(r5["oversight_mode"], "guided")
        self.assertEqual(r5["entry_mode"], "topic-driven")
        self.assertEqual(r5["discipline_id"], "computational-finance")
        self.assertEqual(r5["venue_id"], "mathematical-finance")

        # 6. Explicit overrides take precedence over inference
        r6 = infer_research_config(
            "帮我在人工智能领域做一篇 NeurIPS 研究",
            entry_mode="idea-driven",
            oversight_mode="guided",
            progression_mode="focused",
        )
        self.assertEqual(r6["entry_mode"], "idea-driven")
        self.assertEqual(r6["oversight_mode"], "guided")
        self.assertEqual(r6["progression_mode"], "focused")

    def test_zero_friction_workspace_init_from_single_prompt(self) -> None:
        ws = self.tmp_root / "prompt_ws"
        summary = init_workspace(
            workspace=ws,
            prompt="帮我在机器人与工程仿真领域，完成一项面向 RSS 的研究",
            skip_probe=True,
        )
        self.assertEqual(summary["discipline_id"], "robotics-engineering")
        self.assertEqual(summary["venue_id"], "rss")
        self.assertEqual(summary["entry_mode"], "domain-driven")
        self.assertEqual(summary["mode"], "review-on-demand")
        self.assertEqual(summary["progression_mode"], "adaptive")
        self.assertEqual(summary["page_limit"], 8)
        self.assertIn("references/disciplines/robotics-engineering.md", summary["mode_guides"])
        self.assertIn("references/venues/robotics-engineering/rss.md", summary["mode_guides"])
        self.assertTrue((ws / "tracks" / "tracks.json").is_file())

    def test_custom_discipline_and_venue_registration_with_auto_guides_and_inference(self) -> None:
        custom_dir = self.tmp_root / "custom_registry"

        # Register custom discipline from template JSON
        rc1 = ar_cli.main(
            [
                "catalog",
                "--custom-dir",
                str(custom_dir),
                "add-discipline",
                "--from-json",
                str(TEMPLATES_DIR / "custom_discipline_spec.json"),
            ]
        )
        self.assertEqual(rc1, 0)

        # Register custom venue under that custom discipline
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

        # Verify generated Markdown guides exist and contain rich custom criteria
        disc_guide = custom_dir / "references" / "disciplines" / "quantum-information-engineering.md"
        venue_guide = custom_dir / "references" / "venues" / "quantum-information-engineering" / "prx-quantum.md"
        self.assertTrue(disc_guide.is_file())
        self.assertTrue(venue_guide.is_file())
        self.assertIn("PRX Quantum", disc_guide.read_text(encoding="utf-8"))
        self.assertIn("Quantum Information & Error Correction", disc_guide.read_text(encoding="utf-8"))
        self.assertIn("PRX Quantum", venue_guide.read_text(encoding="utf-8"))

        # Verify single-sentence auto-inference immediately recognizes custom discipline & venue!
        inferred = infer_research_config(
            "帮我在量子纠错领域，完成一项面向 PRX Quantum 的研究",
            custom_dir=custom_dir,
        )
        self.assertEqual(inferred["discipline_id"], "quantum-information-engineering")
        self.assertEqual(inferred["venue_id"], "prx-quantum")
        self.assertEqual(inferred["page_limit"], 18)

        # Also test attaching a custom venue to a built-in discipline
        res_ai_v = catalog_manager.add_custom_venue(
            venue_id="aaai-custom",
            discipline_id="artificial-intelligence",
            name="AAAI Conference on Artificial Intelligence",
            short_name="AAAI",
            venue_type="conference",
            typical_page_limit=7,
            custom_dir=custom_dir,
        )
        self.assertTrue(res_ai_v["ok"])
        self.assertTrue(Path(res_ai_v["guide_file"]).is_file())

        # Refuses overwriting a built-in discipline or venue
        with self.assertRaises(ValueError):
            catalog_manager.add_custom_discipline(
                discipline_id="mathematics",
                name_en="Fake Math",
                custom_dir=custom_dir,
            )
        with self.assertRaises(ValueError):
            catalog_manager.add_custom_venue(
                venue_id="neurips",
                discipline_id="artificial-intelligence",
                name="Fake NeurIPS",
                custom_dir=custom_dir,
            )

        # Remove custom entries cleanly
        rm = catalog_manager.remove_custom_entry(
            discipline_id="quantum-information-engineering",
            custom_dir=custom_dir,
        )
        self.assertIn("discipline:quantum-information-engineering", rm["removed"])
        self.assertIn("venue:prx-quantum", rm["removed"])
        self.assertFalse(disc_guide.exists())
        self.assertFalse(venue_guide.exists())

    def test_export_zip_bundles_registry_and_all_discipline_venue_guides(self) -> None:
        zip_path = self.tmp_root / "full_skill.zip"
        install_skill.run_installer(hosts=[], export_zip=zip_path)
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = set(zf.namelist())
            self.assertIn("autoresearch/registry/disciplines.json", names)
            self.assertIn("autoresearch/registry/venues.json", names)
            self.assertIn("autoresearch/references/usage-modes.md", names)
            self.assertIn("autoresearch/references/disciplines/mathematics.md", names)
            self.assertIn("autoresearch/references/venues/artificial-intelligence/neurips.md", names)
            self.assertIn("autoresearch/scripts/mode_router.py", names)
            self.assertIn("autoresearch/scripts/catalog_manager.py", names)
            self.assertIn("autoresearch/scripts/track_manager.py", names)


if __name__ == "__main__":
    unittest.main()
