"""Tests for root self-hosted plugin/marketplace manifests, 18-host docs, stdlib-only AST, and bilingual purity."""

from __future__ import annotations

import ast
import importlib.util
import json
import re
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

ALL_18_HOST_SLUGS = (
    "claude-code",
    "antigravity",
    "codex",
    "cursor",
    "devin",
    "factory-droid",
    "gemini-cli",
    "github-copilot",
    "grok-build",
    "kimi-code",
    "opencode",
    "pi",
    "qwen-code",
    "hermes",
    "muse",
    "trae",
    "dsh",
    "workbuddy",
)

COMMON_ENGLISH_PROSE_WORDS = {
    "the",
    "and",
    "for",
    "with",
    "from",
    "that",
    "this",
    "your",
    "into",
    "when",
    "where",
    "which",
    "install",
    "follow",
    "instructions",
    "option",
    "recommended",
    "manual",
    "global",
    "workspace",
    "verify",
    "update",
    "uninstall",
    "requires",
    "supports",
}


class TestManifestsAndBilingual(unittest.TestCase):
    def test_all_root_plugin_and_self_hosted_marketplace_manifests_valid(self) -> None:
        json_manifests = [
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".antigravity-plugin/plugin.json",
            ".agents/plugins/marketplace.json",
            ".codex-plugin/plugin.json",
            ".cursor-plugin/plugin.json",
            ".cursor-plugin/marketplace.json",
            ".devin-plugin/plugin.json",
            ".github/plugin/plugin.json",
            ".github/plugin/marketplace.json",
            ".grok-plugin/plugin.json",
            ".grok-plugin/marketplace.json",
            ".kimi-plugin/plugin.json",
            ".muse-plugin/plugin.json",
            ".codebuddy-plugin/plugin.json",
            ".codebuddy-plugin/marketplace.json",
            "gemini-extension.json",
            "qwen-extension.json",
            "package.json",
        ]
        self.assertEqual(len(json_manifests), 19)
        for rel in json_manifests:
            p = REPO_ROOT / rel
            self.assertTrue(p.is_file(), f"Missing manifest: {rel}")
            data = json.loads(p.read_text(encoding="utf-8"))
            self.assertIsInstance(data, dict)

        # Verify all 6 self-hosted marketplaces reference autoresearch cleanly
        for mp_rel in (
            ".claude-plugin/marketplace.json",
            ".agents/plugins/marketplace.json",
            ".cursor-plugin/marketplace.json",
            ".github/plugin/marketplace.json",
            ".grok-plugin/marketplace.json",
            ".codebuddy-plugin/marketplace.json",
        ):
            mp = json.loads((REPO_ROOT / mp_rel).read_text(encoding="utf-8"))
            self.assertEqual(mp["name"], "easyaris-marketplace", f"Wrong marketplace name in {mp_rel}")
            self.assertTrue(
                any(pl["name"] == "autoresearch" for pl in mp["plugins"]),
                f"Missing autoresearch entry in {mp_rel}",
            )

        # Verify referenced skill dirs and files exist on disk across plugin/extension manifests
        for pl_rel in (
            ".claude-plugin/plugin.json",
            ".github/plugin/plugin.json",
            ".codebuddy-plugin/plugin.json",
            "qwen-extension.json",
        ):
            pl = json.loads((REPO_ROOT / pl_rel).read_text(encoding="utf-8"))
            skills_rel = pl["skills"]
            self.assertTrue(
                (REPO_ROOT / skills_rel).is_dir(),
                f"Missing skills dir {skills_rel!r} referenced in {pl_rel}",
            )

        claude_pl = json.loads((REPO_ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        for ag in claude_pl.get("agents", []):
            self.assertTrue((REPO_ROOT / ag).is_file(), f"Missing referenced agent: {ag}")

        muse_pl = json.loads((REPO_ROOT / ".muse-plugin/plugin.json").read_text(encoding="utf-8"))
        for sk in muse_pl["capabilities"]["skills"]:
            self.assertTrue((REPO_ROOT / sk["path"]).is_file(), f"Missing Muse skill path: {sk['path']}")

        gem_ext = json.loads((REPO_ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertTrue((REPO_ROOT / gem_ext["contextFileName"]).is_file())
        self.assertIn("skills/autoresearch/SKILL.md", (REPO_ROOT / "GEMINI.md").read_text(encoding="utf-8"))

        pkg = json.loads((REPO_ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertTrue((REPO_ROOT / pkg["main"]).is_file())
        self.assertIn("pi-package", pkg["keywords"])
        for sk_dir in pkg["pi"]["skills"]:
            self.assertTrue((REPO_ROOT / sk_dir).is_dir())
        self.assertTrue((REPO_ROOT / ".opencode/INSTALL.md").is_file())

    def test_hermes_plugin_registers_skill_with_pathlib_path(self) -> None:
        yaml_path = REPO_ROOT / ".hermes-plugin/plugin.yaml"
        init_path = REPO_ROOT / ".hermes-plugin/__init__.py"
        self.assertTrue(yaml_path.is_file())
        self.assertTrue(init_path.is_file())
        self.assertIn("name: autoresearch", yaml_path.read_text(encoding="utf-8"))

        spec = importlib.util.spec_from_file_location("easyaris_hermes_plugin", init_path)
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

        registered_skills: list[tuple[str, object, str]] = []
        registered_hooks: dict[str, object] = {}

        class FakeCtx:
            def register_skill(self, name: str, path: object, description: str = "") -> None:
                registered_skills.append((name, path, description))

            def register_hook(self, event: str, fn: object) -> None:
                registered_hooks[event] = fn

        mod.register(FakeCtx())
        self.assertEqual(len(registered_skills), 1)
        sk_name, sk_path, sk_desc = registered_skills[0]
        self.assertEqual(sk_name, "autoresearch")
        self.assertIsInstance(sk_path, Path, "Hermes requires pathlib.Path, not str")
        self.assertTrue(sk_path.is_file())
        self.assertGreater(len(sk_desc), 40)

        self.assertIn("pre_llm_call", registered_hooks)
        hook = registered_hooks["pre_llm_call"]
        self.assertIsNotNone(hook(is_first_turn=True, platform="cli"))
        self.assertIsNone(hook(is_first_turn=True, platform="subagent"))
        self.assertIsNone(hook(is_first_turn=False, platform="cli"))

    def test_all_18_hosts_have_bilingual_install_guides_and_core_docs(self) -> None:
        self.assertTrue((REPO_ROOT / "docs/install/README.md").is_file())
        self.assertTrue((REPO_ROOT / "docs/zh/install/README.md").is_file())
        for slug in ALL_18_HOST_SLUGS:
            en_path = REPO_ROOT / f"docs/install/{slug}.md"
            zh_path = REPO_ROOT / f"docs/zh/install/{slug}.md"
            self.assertTrue(en_path.is_file(), f"Missing EN guide: {slug}")
            self.assertTrue(zh_path.is_file(), f"Missing ZH guide: {slug}")
            self.assertIn("CLI Command / Binary:", en_path.read_text(encoding="utf-8"))
            self.assertIn("命令行入口：", zh_path.read_text(encoding="utf-8"))

        for doc in (
            "compatibility.md",
            "modes-and-domains.md",
            "figure-aesthetics-guide.md",
            "section-by-section-writing.md",
            "research-integrity.md",
        ):
            self.assertTrue((REPO_ROOT / "docs" / doc).is_file())
            self.assertTrue((REPO_ROOT / "docs/zh" / doc).is_file())

    def test_strict_bilingual_purity_en_no_cjk_zh_no_english_prose(self) -> None:
        en_files = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "examples/README.md",
            REPO_ROOT / "examples/quickstart_prompts.md",
            REPO_ROOT / "examples/custom_mode_example/README.md",
            REPO_ROOT / "skills/autoresearch/SKILL.md",
            REPO_ROOT / "skills/autoresearch/references/usage-modes.md",
            REPO_ROOT / ".opencode/INSTALL.md",
            *sorted((REPO_ROOT / "docs").glob("*.md")),
            *sorted((REPO_ROOT / "docs/install").glob("*.md")),
        ]
        for f in en_files:
            txt = f.read_text(encoding="utf-8")
            cjk = re.findall(r"[\u4e00-\u9fff]+", txt)
            self.assertEqual(cjk, [], f"English doc {f.relative_to(REPO_ROOT)} contains CJK: {cjk[:5]}")

        zh_files = [
            REPO_ROOT / "README_ZH.md",
            REPO_ROOT / "examples/README_ZH.md",
            REPO_ROOT / "examples/quickstart_prompts_zh.md",
            REPO_ROOT / "examples/custom_mode_example/README_ZH.md",
            *sorted((REPO_ROOT / "docs/zh").rglob("*.md")),
        ]
        for f in zh_files:
            md = f.read_text(encoding="utf-8")
            # Strip fenced code blocks, inline code, URLs, and link targets
            prose = re.sub(r"```[\s\S]*?```", "", md)
            prose = re.sub(r"`[^`]+`", "", prose)
            prose = re.sub(r"\]\([^)]+\)", "]", prose)
            prose = re.sub(r"https?://\S+", "", prose)
            # Check for any English prose word (common English function/instruction words outside proper names)
            tokens = [w.lower() for w in re.findall(r"\b[A-Za-z]{2,}\b", prose)]
            bad_words = [w for w in tokens if w in COMMON_ENGLISH_PROSE_WORDS]
            self.assertEqual(
                bad_words,
                [],
                f"Chinese doc {f.relative_to(REPO_ROOT)} contains English prose words: {bad_words[:10]}",
            )

    def test_zero_broken_relative_markdown_links_repo_wide(self) -> None:
        link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)\)")
        for md in sorted(p for p in REPO_ROOT.rglob("*.md") if ".git" not in p.parts):
            content = md.read_text(encoding="utf-8")
            for target in link_re.findall(content):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (md.parent / target).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken relative link {target!r} in {md.relative_to(REPO_ROOT)}",
                )

    def test_docs_use_software_terminology_without_host_or_suju(self) -> None:
        doc_files = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "README_ZH.md",
            REPO_ROOT / ".opencode/INSTALL.md",
            REPO_ROOT / "skills/autoresearch/SKILL.md",
            REPO_ROOT / "skills/autoresearch/assets/templates/disclosure_template.md",
            *sorted((REPO_ROOT / "docs").rglob("*.md")),
            *sorted((REPO_ROOT / "examples").rglob("*.md")),
            *sorted((REPO_ROOT / "plugins").rglob("README.md")),
            *sorted((REPO_ROOT / "skills/autoresearch/references").glob("*.md")),
        ]
        for f in doc_files:
            txt = f.read_text(encoding="utf-8")
            self.assertNotIn("宿主", txt, f"Found awkward term '宿主' in {f.relative_to(REPO_ROOT)}")
            host_hits = re.findall(r"\bhosts?\b", txt, flags=re.IGNORECASE)
            self.assertEqual(
                host_hits,
                [],
                f"Found 'host' wording in {f.relative_to(REPO_ROOT)}: {host_hits[:5]}",
            )

    def test_core_scripts_and_installer_are_stdlib_only(self) -> None:
        allowed_local = {p.stem for p in (REPO_ROOT / "skills/autoresearch/scripts").glob("*.py")}
        stdlib = set(sys.stdlib_module_names)
        py_files = [
            *sorted((REPO_ROOT / "skills/autoresearch/scripts").glob("*.py")),
            REPO_ROOT / "installers/install_skill.py",
            REPO_ROOT / ".hermes-plugin/__init__.py",
        ]
        for py in py_files:
            tree = ast.parse(py.read_text(encoding="utf-8"), filename=str(py))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        top = alias.name.split(".")[0]
                        self.assertIn(top, stdlib | allowed_local, f"Non-stdlib import {top!r} in {py}")
                elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                    top = node.module.split(".")[0]
                    self.assertIn(top, stdlib | allowed_local, f"Non-stdlib import {top!r} in {py}")


if __name__ == "__main__":
    unittest.main()
