"""Tests for prompt-specified conference LaTeX templates and tiered workspace .venv auto-setup."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from env_setup import plan_environment_setup, setup_workspace_environment  # noqa: E402
from init_project import init_workspace  # noqa: E402
from mode_router import extract_template_request, infer_research_config  # noqa: E402
from state_manager import load_state  # noqa: E402
from template_manager import apply_template, inspect_template  # noqa: E402


class TestTemplateAndEnvSetup(unittest.TestCase):
    def test_prompt_extracts_local_url_and_named_templates(self) -> None:
        r_local = extract_template_request("帮我研究 KV Cache 压缩，用我本地的 ./icml2026_kit.zip 模板，面向 ICML")
        self.assertIsNotNone(r_local)
        assert r_local is not None
        self.assertEqual(r_local["kind"], "local_path")
        self.assertEqual(r_local["source"], "./icml2026_kit.zip")
        self.assertFalse(r_local["requires_network_confirmation"])

        r_url = extract_template_request(
            "Research sparse SOS targeting NeurIPS using template https://example.org/neurips2026.zip"
        )
        self.assertIsNotNone(r_url)
        assert r_url is not None
        self.assertEqual(r_url["kind"], "url")
        self.assertEqual(r_url["source"], "https://example.org/neurips2026.zip")
        self.assertTrue(r_url["requires_network_confirmation"])

        r_named = extract_template_request("请帮我做最优传输研究，按 IEEEtran 模板排版")
        self.assertIsNotNone(r_named)
        assert r_named is not None
        self.assertEqual(r_named["kind"], "named")
        self.assertEqual(r_named["source"], "IEEEtran")

        inferred = infer_research_config(
            "Research visual hallucination targeting NeurIPS using NeurIPS official template"
        )
        self.assertIsNotNone(inferred["template_request"])
        self.assertEqual(inferred["template_request"]["kind"], "named")
        self.assertIn("template=", inferred["human_summary"])

    def test_local_zip_template_binding_and_zip_slip_protection(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            zip_path = root / "icml2026.zip"
            with zipfile.ZipFile(zip_path, "w") as zf:
                zf.writestr("icml2026/icml2026.sty", "% ICML style stub\n")
                zf.writestr(
                    "icml2026/main.tex",
                    "\\documentclass[10pt,twocolumn]{article}\n\\usepackage{icml2026}\n\\begin{document}\nHi\n\\end{document}\n",
                )

            ws = root / "ws"
            summary = init_workspace(
                workspace=ws,
                prompt=f"帮我研究大模型推理的 KV Cache 压缩，面向 ICML，用 {zip_path} 模板",
                skip_probe=True,
            )
            tmpl = summary["template"]
            self.assertIsNotNone(tmpl)
            self.assertEqual(tmpl["status"], "applied")
            self.assertEqual(tmpl["source_kind"], "local_zip")
            self.assertEqual(tmpl["main_tex"], "main.tex")
            self.assertEqual(tmpl["column_layout"], "two")
            self.assertIn("icml2026.sty", tmpl["sty_files"])
            self.assertTrue((ws / "manuscript" / "icml2026.sty").is_file())
            self.assertTrue((ws / "manuscript" / "macros.tex").is_file())
            self.assertTrue((ws / "manuscript" / "template_manifest.json").is_file())

            state = load_state(ws)
            self.assertEqual(state["template"]["status"], "applied")
            inspected = inspect_template(ws)
            self.assertEqual(inspected["live_scan"]["main_tex"], "main.tex")

            # Zip-Slip archive must be rejected cleanly
            bad_zip = root / "evil.zip"
            with zipfile.ZipFile(bad_zip, "w") as zf:
                zf.writestr("../escape.txt", "nope")
            with self.assertRaises(ValueError):
                apply_template(ws, source=str(bad_zip))

    def test_remote_url_template_requires_explicit_confirmation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws"
            summary = init_workspace(
                workspace=ws,
                prompt="Research optimal transport targeting ICML using template https://example.org/icml.zip",
                skip_probe=True,
            )
            tmpl = summary["template"]
            self.assertIsNotNone(tmpl)
            self.assertEqual(tmpl["status"], "confirmation_required")
            self.assertTrue(tmpl["requires_user_confirmation"])
            self.assertIn("--allow-network", tmpl["confirmation_prompt"])

    def test_named_venue_template_scaffolds_layout_matched_starter(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws"
            init_workspace(
                workspace=ws,
                domain="artificial-intelligence",
                venue="icml",
                skip_probe=True,
            )
            res = apply_template(ws, source="ICML", venue_id="icml")
            self.assertIn(res["status"], ("fallback_starter_scaffolded", "applied_local_tex_class"))
            self.assertEqual(res["column_layout"], "two")
            self.assertTrue((ws / "manuscript" / "main.tex").is_file())
            self.assertIn("twocolumn", (ws / "manuscript" / "main.tex").read_text(encoding="utf-8"))

    def test_tiered_env_setup_policy_domain_packages_and_isolated_venv(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws"
            init_workspace(
                workspace=ws,
                domain="operations-research",
                venue="mathematical-programming",
                skip_probe=True,
            )
            # Simulate a minimal machine with no pdflatex and no pdftoppm
            minimal_probe = {
                "binaries": {
                    "pdflatex": {"available": False},
                    "tectonic": {"available": False},
                    "pdftoppm": {"available": False},
                },
                "python_packages": {"pypdfium2": {"available": False}},
            }
            plan = plan_environment_setup(ws, domain_id="operations-research", probe_report=minimal_probe)
            self.assertTrue(plan["permission_policy"]["workspace_venv_auto_install"])
            self.assertTrue(plan["permission_policy"]["system_packages_require_confirmation"])
            self.assertTrue(plan["permission_policy"]["remote_template_downloads_require_confirmation"])

            desired = plan["tier1_workspace_venv"]["desired_packages"]
            for pkg in ("numpy", "scipy", "matplotlib", "pytest", "sympy", "cvxpy", "pypdfium2", "pillow"):
                self.assertIn(pkg, desired)

            tier2_ids = [a["id"] for a in plan["tier2_system_actions_requiring_confirmation"]]
            self.assertIn("install_latex_engine", tier2_ids)
            for action in plan["tier2_system_actions_requiring_confirmation"]:
                self.assertTrue(action["requires_user_confirmation"])

            # Create real isolated workspace .venv offline (no network install) and verify probe + gitignore
            res = setup_workspace_environment(ws, domain_id="operations-research", no_install=True)
            self.assertTrue(res["ok"])
            self.assertTrue(res["tier1_workspace_venv"]["venv_exists"])
            self.assertTrue(Path(res["tier1_workspace_venv"]["python_executable"]).exists())
            self.assertIn(".venv/", (ws / ".gitignore").read_text(encoding="utf-8"))

            # Verify ar_cli.py exposes setup-env --plan cleanly
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "ar_cli.py"), "setup-env", "--workspace", str(ws), "--plan"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            cli_out = json.loads(proc.stdout)
            self.assertEqual(cli_out["mode"], "plan_only")
            self.assertTrue(cli_out["tier1_workspace_venv"]["auto_allowed"])


if __name__ == "__main__":
    unittest.main()
