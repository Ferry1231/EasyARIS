"""Tests for cross-platform multi-host skill installer, uninstall, and zip export."""

from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INSTALLERS_DIR = REPO_ROOT / "installers"
if str(INSTALLERS_DIR) not in sys.path:
    sys.path.insert(0, str(INSTALLERS_DIR))

import install_skill  # noqa: E402


class TestInstaller(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp_root = Path(self._tmp.name)
        self.fake_home = self.tmp_root / "home"
        self.fake_ws = self.tmp_root / "project"
        self.fake_home.mkdir()
        self.fake_ws.mkdir()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_dry_run_creates_no_files(self) -> None:
        res = install_skill.run_installer(
            hosts=["all"],
            scope="global",
            home=self.fake_home,
            legacy_codex=True,
            install_plugin=True,
            dry_run=True,
        )
        self.assertTrue(res["ok"])
        self.assertTrue(res["dry_run"])
        self.assertEqual(list(self.fake_home.iterdir()), [])
        self.assertTrue(any("DeepSeek Harness" in n for n in res["notes"]))

    def test_global_install_and_uninstall_for_every_host(self) -> None:
        expected_paths = {
            "agents": self.fake_home / ".agents" / "skills" / "autoresearch",
            "codex": self.fake_home / ".agents" / "skills" / "autoresearch",
            "claude-code": self.fake_home / ".claude" / "skills" / "autoresearch",
            "antigravity": self.fake_home / ".gemini" / "config" / "skills" / "autoresearch",
            "trae": self.fake_home / ".trae" / "skills" / "autoresearch",
            "workbuddy": self.fake_home / ".workbuddy" / "skills" / "autoresearch",
        }

        for host, expected_dir in expected_paths.items():
            res = install_skill.run_installer(
                hosts=[host],
                scope="global",
                home=self.fake_home,
                legacy_codex=(host == "codex"),
                install_plugin=(host == "claude-code"),
            )
            self.assertTrue(res["ok"])
            self.assertTrue((expected_dir / "SKILL.md").is_file(), f"Missing SKILL.md for {host}")
            self.assertTrue((expected_dir / "scripts" / "ar_cli.py").is_file())

            if host == "codex":
                legacy = self.fake_home / ".codex" / "skills" / "autoresearch" / "SKILL.md"
                self.assertTrue(legacy.is_file())

            if host == "claude-code":
                plugin_dir = self.fake_home / ".claude" / "plugins" / "autoresearch"
                self.assertTrue((plugin_dir / ".claude-plugin" / "plugin.json").is_file())
                self.assertTrue((plugin_dir / "agents" / "critical-reviewer.md").is_file())
                self.assertTrue((plugin_dir / "skills" / "autoresearch" / "SKILL.md").is_file())

            # Uninstall cleanly
            unres = install_skill.run_installer(
                hosts=[host],
                scope="global",
                home=self.fake_home,
                legacy_codex=(host == "codex"),
                install_plugin=(host == "claude-code"),
                uninstall=True,
            )
            self.assertTrue(unres["ok"])
            self.assertFalse(expected_dir.exists(), f"Failed to uninstall {host}")

    def test_dsh_custom_target_dir_and_workspace_symlink_mode(self) -> None:
        custom_dsh = self.tmp_root / "custom_dsh_skills"
        res_dsh = install_skill.run_installer(
            hosts=["dsh"],
            scope="global",
            home=self.fake_home,
            target_dir=custom_dsh,
        )
        self.assertTrue(res_dsh["ok"])
        self.assertTrue((custom_dsh / "autoresearch" / "SKILL.md").is_file())
        self.assertTrue(len(res_dsh["notes"]) >= 1)

        res_ws = install_skill.run_installer(
            hosts=["antigravity"],
            scope="workspace",
            workspace=self.fake_ws,
            mode="symlink",
        )
        self.assertTrue(res_ws["ok"])
        ws_dest = self.fake_ws / ".agents" / "skills" / "autoresearch"
        self.assertTrue(ws_dest.is_symlink())
        self.assertTrue((ws_dest / "SKILL.md").is_file())

    def test_export_zip_contains_clean_skill_bundle(self) -> None:
        zip_path = self.tmp_root / "autoresearch-upload.zip"
        res = install_skill.run_installer(hosts=[], export_zip=zip_path)
        self.assertTrue(res["ok"])
        self.assertTrue(zip_path.is_file())

        with zipfile.ZipFile(zip_path, "r") as zf:
            names = set(zf.namelist())
            self.assertIn("autoresearch/SKILL.md", names)
            self.assertIn("autoresearch/scripts/ar_cli.py", names)
            self.assertIn("autoresearch/references/workflow-state-machine.md", names)
            self.assertIn("autoresearch/assets/templates/tikz_teaser_starter.tex", names)
            self.assertFalse(any("__pycache__" in n or n.endswith(".pyc") for n in names))


if __name__ == "__main__":
    unittest.main()
