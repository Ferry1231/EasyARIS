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

    def test_all_hosts_including_codebuddy_qoder_zcode_minimax_and_cli_aliases_install_cleanly(self) -> None:
        expected_new_hosts = {
            "cursor": self.fake_home / ".cursor" / "skills" / "autoresearch",
            "devin": self.fake_home / ".config" / "devin" / "skills" / "autoresearch",
            "factory-droid": self.fake_home / ".factory" / "skills" / "autoresearch",
            "gemini-cli": self.fake_home / ".gemini" / "skills" / "autoresearch",
            "github-copilot": self.fake_home / ".copilot" / "skills" / "autoresearch",
            "grok-build": self.fake_home / ".grok" / "skills" / "autoresearch",
            "kimi-code": self.fake_home / ".kimi" / "skills" / "autoresearch",
            "opencode": self.fake_home / ".config" / "opencode" / "skills" / "autoresearch",
            "pi": self.fake_home / ".pi" / "agent" / "skills" / "autoresearch",
            "qwen-code": self.fake_home / ".qwen" / "skills" / "autoresearch",
            "hermes": self.fake_home / ".hermes" / "skills" / "autoresearch",
            "muse": self.fake_home / ".muse" / "skills" / "autoresearch",
            "codebuddy": self.fake_home / ".codebuddy" / "skills" / "autoresearch",
            "qoder": self.fake_home / ".qoder" / "skills" / "autoresearch",
            "qoder-cn": self.fake_home / ".qoder-cn" / "skills" / "autoresearch",
            "zcode": self.fake_home / ".zcode" / "skills" / "autoresearch",
            "minimax-code": self.fake_home / ".agents" / "skills" / "autoresearch",
            "tokenworks": install_skill._resolve_tokenworks_data_dir(self.fake_home, self.fake_home)
            / "skills"
            / "autoresearch",
        }
        self.assertEqual(len(install_skill.SUPPORTED_HOSTS), 25)  # 24 software targets (incl. tokenworks) + agents

        for host, expected_dir in expected_new_hosts.items():
            res = install_skill.run_installer(
                hosts=[host],
                scope="global",
                home=self.fake_home,
                install_plugin=(host == "minimax-code"),
            )
            self.assertTrue(res["ok"])
            self.assertTrue((expected_dir / "SKILL.md").is_file(), f"Missing SKILL.md for {host}")

            if host == "minimax-code":
                mm_plugin_dir = self.fake_home / ".minimax" / "plugins" / "autoresearch"
                self.assertTrue((mm_plugin_dir / ".minimax-plugin" / "plugin.json").is_file())
                self.assertTrue((mm_plugin_dir / "assets" / "readme" / "logo.png").is_file())
                self.assertTrue((mm_plugin_dir / "skills" / "autoresearch" / "SKILL.md").is_file())

            unres = install_skill.run_installer(
                hosts=[host],
                scope="global",
                home=self.fake_home,
                install_plugin=(host == "minimax-code"),
                uninstall=True,
            )
            self.assertTrue(unres["ok"])
            self.assertFalse(expected_dir.exists(), f"Failed to uninstall {host}")
            if host == "minimax-code":
                self.assertFalse((self.fake_home / ".minimax" / "plugins" / "autoresearch").exists())

        # Verify workspace install/uninstall for CodeBuddy Code CLI, Qoder / Qoder CN, ZCode, MiniMax Code, and USTC TokenWorks
        for ws_host, ws_rel in (
            ("codebuddy", ".codebuddy"),
            ("qoder", ".qoder"),
            ("qoder-cn", ".qoder"),
            ("zcode", ".zcode"),
            ("minimax-code", ".minimax"),
            ("tokenworks", ".dsh"),
        ):
            ws_res = install_skill.run_installer(
                hosts=[ws_host], scope="workspace", workspace=self.fake_ws
            )
            self.assertTrue(ws_res["ok"])
            ws_dir = self.fake_ws / ws_rel / "skills" / "autoresearch"
            self.assertTrue((ws_dir / "SKILL.md").is_file(), f"Missing workspace SKILL.md for {ws_host}")
            ws_un = install_skill.run_installer(
                hosts=[ws_host], scope="workspace", workspace=self.fake_ws, uninstall=True
            )
            self.assertTrue(ws_un["ok"])
            self.assertFalse(ws_dir.exists(), f"Failed to uninstall workspace {ws_host}")

        # Verify short and CLI-binary alias normalization works
        res_alias = install_skill.run_installer(
            hosts=[
                "copilot",
                "droid",
                "grok",
                "cursor-agent",
                "trae-cli",
                "traecli",
                "workbuddy-cli",
                "qodercli",
                "qodercn",
                "qoderclicn",
                "zcode-cli",
                "z-code",
                "minimax",
                "mcode",
                "ustc-tokenworks",
                "token-works",
                "ciyuangongfang",
            ],
            scope="workspace",
            workspace=self.fake_ws,
            dry_run=True,
        )
        self.assertTrue(res_alias["ok"])
        dests = [op["destination"] for op in res_alias["operations"]]
        self.assertTrue(any(".github/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".factory/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".grok/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".cursor/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".trae/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".codebuddy/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".qoder/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".zcode/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".minimax/skills/autoresearch" in d for d in dests))
        self.assertTrue(any(".dsh/skills/autoresearch" in d for d in dests))
        self.assertTrue(any("marketplace add" in n for n in res_alias["notes"]))
        self.assertTrue(any("traecli plugin marketplace add" in n for n in res_alias["notes"]))
        self.assertTrue(any("codebuddy plugin marketplace add" in n for n in res_alias["notes"]))
        self.assertTrue(any("qoder plugins marketplace add" in n for n in res_alias["notes"]))
        self.assertTrue(any("qodercn plugins marketplace add" in n for n in res_alias["notes"]))
        self.assertTrue(any("zcode plugins marketplace add" in n for n in res_alias["notes"]))
        self.assertTrue(any(".minimax-plugin/plugin.json" in n for n in res_alias["notes"]))
        self.assertTrue(any("USTC TokenWorks" in n for n in res_alias["notes"]))
        self.assertTrue(any("--trust" in n for n in res_alias["notes"]))

    def test_cli_accepts_both_software_and_legacy_host_flags(self) -> None:
        rc_sw = install_skill.main(
            ["--software", "qoder-cn", "--scope", "global", "--home", str(self.fake_home), "--dry-run"]
        )
        rc_zcode = install_skill.main(
            ["--software", "zcode", "--scope", "global", "--home", str(self.fake_home), "--dry-run"]
        )
        rc_mcode = install_skill.main(
            ["--software", "mcode", "--scope", "global", "--home", str(self.fake_home), "--install-plugin", "--dry-run"]
        )
        rc_tw = install_skill.main(
            ["--software", "tokenworks", "--scope", "global", "--home", str(self.fake_home), "--dry-run"]
        )
        rc_legacy = install_skill.main(
            ["--host", "claude-code", "--scope", "global", "--home", str(self.fake_home), "--dry-run"]
        )
        self.assertEqual(rc_sw, 0)
        self.assertEqual(rc_zcode, 0)
        self.assertEqual(rc_mcode, 0)
        self.assertEqual(rc_tw, 0)
        self.assertEqual(rc_legacy, 0)

    def test_installer_update_refreshes_installed_copies_and_skips_uninstalled(self) -> None:
        # Install into Claude Code (+ plugin), Qoder, ZCode, MiniMax Code (+ V1 plugin), TokenWorks, plus a symlink in TRAE
        install_skill.run_installer(
            hosts=["claude-code", "qoder", "zcode", "minimax-code", "tokenworks"],
            scope="global",
            home=self.fake_home,
            install_plugin=True,
        )
        install_skill.run_installer(
            hosts=["trae"],
            scope="global",
            home=self.fake_home,
            mode="symlink",
        )
        # Simulate older copied versions by inserting stale marker files
        tw_dir = install_skill._resolve_tokenworks_data_dir(self.fake_home, self.fake_home) / "skills" / "autoresearch"
        stale_file = self.fake_home / ".qoder" / "skills" / "autoresearch" / "STALE_OLD_VERSION.txt"
        stale_file.write_text("old", encoding="utf-8")
        stale_zcode = self.fake_home / ".zcode" / "skills" / "autoresearch" / "STALE_ZCODE.txt"
        stale_zcode.write_text("old", encoding="utf-8")
        stale_mm = self.fake_home / ".minimax" / "plugins" / "autoresearch" / "skills" / "autoresearch" / "STALE_MM.txt"
        stale_mm.write_text("old", encoding="utf-8")
        stale_tw = tw_dir / "STALE_TW.txt"
        stale_tw.write_text("old", encoding="utf-8")

        upd = install_skill.run_updater(
            scope="global",
            home=self.fake_home,
            no_pull=True,
        )
        self.assertTrue(upd["ok"])
        self.assertTrue(upd["update"])
        self.assertGreaterEqual(upd["refreshed_count"], 8)  # claude, qoder, zcode, agents/minimax, tokenworks, trae symlink, claude plugin, minimax plugin
        self.assertFalse(stale_file.exists(), "Stale file should be cleaned during skill update")
        self.assertFalse(stale_zcode.exists(), "Stale ZCode file should be cleaned during skill update")
        self.assertFalse(stale_mm.exists(), "Stale MiniMax V1 plugin file should be cleaned during update")
        self.assertFalse(stale_tw.exists(), "Stale USTC TokenWorks file should be cleaned during update")
        self.assertTrue((self.fake_home / ".qoder" / "skills" / "autoresearch" / "SKILL.md").is_file())
        self.assertTrue((self.fake_home / ".zcode" / "skills" / "autoresearch" / "SKILL.md").is_file())
        self.assertTrue((self.fake_home / ".minimax" / "plugins" / "autoresearch" / ".minimax-plugin" / "plugin.json").is_file())
        self.assertTrue((tw_dir / "SKILL.md").is_file())
        self.assertTrue((self.fake_home / ".trae" / "skills" / "autoresearch").is_symlink())
        # Uninstalled tools (e.g., cursor) must NOT be created by --update
        self.assertFalse((self.fake_home / ".cursor" / "skills" / "autoresearch").exists())

    def test_easyaris_update_cli_offline_zip_atomic_replace_and_zip_slip_guard(self) -> None:
        import json
        import subprocess

        # 1. Create installed standalone copies in fake_home (Claude Code + WorkBuddy + USTC TokenWorks)
        install_skill.run_installer(
            hosts=["claude-code", "workbuddy", "tokenworks"],
            scope="global",
            home=self.fake_home,
        )
        wb_skill = self.fake_home / ".workbuddy" / "skills" / "autoresearch"
        cl_skill = self.fake_home / ".claude" / "skills" / "autoresearch"
        tw_skill = install_skill._resolve_tokenworks_data_dir(self.fake_home, self.fake_home) / "skills" / "autoresearch"
        stale_wb = wb_skill / "OLD_ARTIFACT.txt"
        stale_wb.write_text("stale", encoding="utf-8")
        stale_tw = tw_skill / "OLD_TW_ARTIFACT.txt"
        stale_tw.write_text("stale", encoding="utf-8")

        # 2. Build a fresh upstream zip package from current skill source
        upstream_zip = self.tmp_root / "upstream_easyaris.zip"
        install_skill.export_skill_zip(upstream_zip)

        # 3. Check update via `easyaris update --check --source <zip>`
        p_chk = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "easyaris"),
                "update",
                "--check",
                "--source",
                str(upstream_zip),
                "--home",
                str(self.fake_home),
                "--json",
            ],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(p_chk.returncode, 0, p_chk.stderr)
        chk_data = json.loads(p_chk.stdout)
        self.assertTrue(chk_data["ok"])
        self.assertGreaterEqual(len(chk_data["installed_locations"]), 3)
        self.assertTrue(any(loc["software"] == "tokenworks" for loc in chk_data["installed_locations"]))

        # 4. Run `easyaris update --source <zip> --all-installed --export-zip <out>`
        out_zip = self.tmp_root / "fresh_upload.zip"
        p_upd = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "easyaris"),
                "update",
                "--source",
                str(upstream_zip),
                "--all-installed",
                "--home",
                str(self.fake_home),
                "--export-zip",
                str(out_zip),
                "--json",
            ],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(p_upd.returncode, 0, p_upd.stderr)
        upd_data = json.loads(p_upd.stdout)
        self.assertTrue(upd_data["ok"])
        self.assertFalse(stale_wb.exists(), "Atomic replace must remove stale files from old copy")
        self.assertFalse(stale_tw.exists(), "Atomic replace must remove stale files from TokenWorks copy")
        self.assertTrue((wb_skill / ".easyaris_version.json").is_file())
        self.assertTrue((cl_skill / ".easyaris_version.json").is_file())
        self.assertTrue((tw_skill / ".easyaris_version.json").is_file())
        self.assertFalse(
            (REPO_ROOT / "skills" / "autoresearch" / ".easyaris_version.json").exists(),
            "Local git clone must remain protected from zip overwrite",
        )
        self.assertTrue(out_zip.is_file())

        # 5. Zip-Slip archive must be rejected cleanly
        bad_zip = self.tmp_root / "evil_zip_slip.zip"
        with zipfile.ZipFile(bad_zip, "w") as zf:
            zf.writestr("../../pwned.txt", "nope")
        p_bad = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "easyaris"),
                "update",
                "--source",
                str(bad_zip),
                "--target",
                str(wb_skill),
            ],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(p_bad.returncode, 0)
        self.assertIn("Zip-Slip", p_bad.stderr)


if __name__ == "__main__":
    unittest.main()
