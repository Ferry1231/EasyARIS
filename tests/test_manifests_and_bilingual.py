"""Tests for root self-hosted plugin/marketplace manifests, 23-software docs, stdlib-only AST, and bilingual purity."""

from __future__ import annotations

import ast
import importlib.util
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

ALL_23_HOST_SLUGS = (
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
    "tokenworks",
    "workbuddy",
    "qoder",
    "qoder-cn",
    "zcode",
    "minimax-code",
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
            ".grok-plugin/plugin-index.json",
            ".kimi-plugin/plugin.json",
            ".minimax-plugin/plugin.json",
            ".muse-plugin/plugin.json",
            ".codebuddy-plugin/plugin.json",
            ".codebuddy-plugin/marketplace.json",
            ".qoder-plugin/plugin.json",
            ".qoder-plugin/marketplace.json",
            ".zcode-plugin/plugin.json",
            "gemini-extension.json",
            "qwen-extension.json",
            "package.json",
        ]
        self.assertEqual(len(json_manifests), 24)
        for rel in json_manifests:
            p = REPO_ROOT / rel
            self.assertTrue(p.is_file(), f"Missing manifest: {rel}")
            data = json.loads(p.read_text(encoding="utf-8"))
            self.assertIsInstance(data, dict)

        # Verify all 7 self-hosted marketplaces reference autoresearch cleanly
        for mp_rel in (
            ".claude-plugin/marketplace.json",
            ".agents/plugins/marketplace.json",
            ".cursor-plugin/marketplace.json",
            ".github/plugin/marketplace.json",
            ".grok-plugin/marketplace.json",
            ".codebuddy-plugin/marketplace.json",
            ".qoder-plugin/marketplace.json",
        ):
            mp = json.loads((REPO_ROOT / mp_rel).read_text(encoding="utf-8"))
            self.assertEqual(mp["name"], "easyaris-marketplace", f"Wrong marketplace name in {mp_rel}")
            self.assertTrue(
                any(pl["name"] == "autoresearch" for pl in mp["plugins"]),
                f"Missing autoresearch entry in {mp_rel}",
            )

        # Verify Grok Build CLI optional plugin-index.json schema
        grok_idx = json.loads((REPO_ROOT / ".grok-plugin/plugin-index.json").read_text(encoding="utf-8"))
        self.assertEqual(grok_idx.get("version"), 1)
        self.assertIn("autoresearch", grok_idx.get("plugins", {}))
        grok_skills = grok_idx["plugins"]["autoresearch"].get("components", {}).get("skills", [])
        self.assertTrue(any(s["name"] == "autoresearch" for s in grok_skills))

        # Verify referenced skill dirs and files exist on disk across plugin/extension manifests
        for pl_rel in (
            ".claude-plugin/plugin.json",
            ".cursor-plugin/plugin.json",
            ".github/plugin/plugin.json",
            ".grok-plugin/plugin.json",
            ".codebuddy-plugin/plugin.json",
            ".qoder-plugin/plugin.json",
            ".zcode-plugin/plugin.json",
            "qwen-extension.json",
        ):
            pl = json.loads((REPO_ROOT / pl_rel).read_text(encoding="utf-8"))
            skills_rel = pl["skills"]
            self.assertTrue(
                (REPO_ROOT / skills_rel).is_dir(),
                f"Missing skills dir {skills_rel!r} referenced in {pl_rel}",
            )

        # Verify ZCode native plugin manifest i18n & naming rules
        zcode_pl = json.loads((REPO_ROOT / ".zcode-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(zcode_pl["name"], "autoresearch")
        self.assertRegex(zcode_pl["name"], r"^[a-z0-9][a-z0-9._-]{0,127}$")
        self.assertIn("en", zcode_pl.get("description_i18n", {}))
        self.assertIn("zh-CN", zcode_pl.get("description_i18n", {}))

        # Verify MiniMax Code Plugin V1 strict schema compliance (plugin-v1.schema.json)
        mm_pl = json.loads((REPO_ROOT / ".minimax-plugin/plugin.json").read_text(encoding="utf-8"))
        allowed_mm_keys = {
            "$schema",
            "schemaVersion",
            "name",
            "version",
            "displayName",
            "description",
            "author",
            "icon",
            "category",
            "exampleQueries",
            "apps",
            "mcpServers",
            "skills",
            "hostBindings",
            "hooks",
        }
        self.assertTrue(set(mm_pl.keys()).issubset(allowed_mm_keys), f"Unexpected MiniMax keys: {set(mm_pl) - allowed_mm_keys}")
        self.assertNotIn("darkIcon", mm_pl)
        self.assertEqual(mm_pl["schemaVersion"], 1)
        self.assertEqual(mm_pl["name"], "autoresearch")
        self.assertIsInstance(mm_pl["author"], str)
        self.assertIn(
            mm_pl["category"],
            {
                "Office",
                "Studio",
                "Design & Sites",
                "Code",
                "Business",
                "Sales",
                "Productivity",
                "Science & Healthcare",
                "Education",
                "Other",
            },
        )
        self.assertLessEqual(len(mm_pl["exampleQueries"]), 3)
        self.assertTrue(all(isinstance(q, str) and q.strip() for q in mm_pl["exampleQueries"]))
        mm_icon = REPO_ROOT / mm_pl["icon"]
        self.assertTrue(mm_icon.is_file(), f"Missing MiniMax icon: {mm_pl['icon']}")
        self.assertTrue(mm_icon.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), "MiniMax icon must be a valid PNG")
        self.assertEqual(mm_pl["skills"], ["skills/autoresearch/SKILL.md"])
        for sk_rel in mm_pl["skills"]:
            self.assertRegex(sk_rel, r"^skills/[A-Za-z0-9._-]+/SKILL\.md$")
            self.assertTrue((REPO_ROOT / sk_rel).is_file(), f"Missing MiniMax skill path: {sk_rel}")

        claude_pl = json.loads((REPO_ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        for ag in claude_pl.get("agents", []):
            self.assertTrue((REPO_ROOT / ag).is_file(), f"Missing referenced agent: {ag}")

        muse_pl = json.loads((REPO_ROOT / ".muse-plugin/plugin.json").read_text(encoding="utf-8"))
        for sk in muse_pl["capabilities"]["skills"]:
            self.assertTrue((REPO_ROOT / sk["path"]).is_file(), f"Missing Muse skill path: {sk['path']}")

        gem_ext = json.loads((REPO_ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertTrue((REPO_ROOT / gem_ext["contextFileName"]).is_file())
        self.assertIn("skills/autoresearch/SKILL.md", (REPO_ROOT / "GEMINI.md").read_text(encoding="utf-8"))

        qwen_ext = json.loads((REPO_ROOT / "qwen-extension.json").read_text(encoding="utf-8"))
        self.assertTrue(bool(qwen_ext.get("displayName")))

        pkg = json.loads((REPO_ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertTrue((REPO_ROOT / pkg["main"]).is_file())
        self.assertIn("pi-package", pkg["keywords"])
        for sk_dir in pkg["pi"]["skills"]:
            self.assertTrue((REPO_ROOT / sk_dir).is_dir())
        self.assertTrue((REPO_ROOT / ".opencode/INSTALL.md").is_file())

        # Verify USTC TokenWorks & DeepSeek Harness (dsh) zero-build Cordis bundle manifest
        self.assertIn("dsh-plugin", pkg["keywords"])
        self.assertIn("tokenworks", pkg["keywords"])
        dsh_patch_rel = pkg["dsh"]["bundle"]["patch"]
        dsh_patch = REPO_ROOT / dsh_patch_rel
        self.assertTrue(dsh_patch.is_file(), f"Missing DSH bundle patch: {dsh_patch_rel}")
        self.assertIn("name: autoresearch/dsh", dsh_patch.read_text(encoding="utf-8"))
        self.assertIn("dsh", pkg.get("engines", {}))
        self.assertNotIn("scripts", pkg, "Root package.json must avoid build scripts so pnpm git install needs no allowBuilds")
        pkg_icon = REPO_ROOT / pkg["icon"]
        self.assertTrue(pkg_icon.is_file(), f"Missing package icon: {pkg['icon']}")
        self.assertLessEqual(pkg_icon.stat().st_size, 256 * 1024)
        self.assertTrue((REPO_ROOT / pkg["exports"]["./dsh"]).is_file())
        for loc_rel in ("locale/en.json", "locale/zh.json"):
            loc_path = REPO_ROOT / loc_rel
            self.assertTrue(loc_path.is_file(), f"Missing locale metadata: {loc_rel}")
            loc_data = json.loads(loc_path.read_text(encoding="utf-8"))
            meta = loc_data.get("meta", {})
            self.assertTrue(bool(meta.get("title")))
            self.assertTrue(bool(meta.get("description")))
            detail_rel = meta.get("detail")
            self.assertTrue(isinstance(detail_rel, str) and "/" in detail_rel and detail_rel.endswith(".md"))
            self.assertTrue((REPO_ROOT / detail_rel).is_file(), f"Missing meta.detail target: {detail_rel}")

    def test_tokenworks_dsh_cordis_plugin_registers_bundled_skill_via_node(self) -> None:
        node_script = r"""
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import * as dshPlugin from './plugins/dsh/index.js';
import openCodePlugin from './.opencode/plugins/autoresearch.js';

assert.equal(dshPlugin.name, 'easyaris-autoresearch');
assert.deepEqual(dshPlugin.inject, ['skills']);

// 1. Test DSH / USTC TokenWorks SkillProvider registration
let registeredProvider = null;
const ctxProvider = {
  skills: {
    registerProvider(factory) {
      registeredProvider = factory({ signal: new AbortController().signal, invalidate() {} });
      return () => {};
    },
  },
};
dshPlugin.apply(ctxProvider);
assert.ok(registeredProvider, 'Expected registerProvider to be called');
assert.equal(registeredProvider.name, 'easyaris-autoresearch');

const candidates = await registeredProvider.list({});
assert.equal(candidates.length, 1);
const cand = candidates[0];
assert.equal(cand.name, 'autoresearch');
assert.equal(cand.rank, 600);
assert.equal(cand.source, 'bundled');
assert.deepEqual(cand.invocation, { modelInvocable: true, userInvocable: true });
assert.equal(cand.resourceBase.kind, 'directory');
assert.ok(fs.existsSync(path.join(cand.resourceBase.path, 'SKILL.md')));
assert.ok(fs.existsSync(path.join(cand.resourceBase.path, 'scripts', 'ar_cli.py')));

const def = await registeredProvider.get(cand, {});
assert.equal(def.name, 'autoresearch');
assert.ok(def.content.includes('# AutoResearch'));
assert.ok(!def.content.startsWith('---'), 'YAML frontmatter should be stripped from body');

// 2. Test fallback ctx.skills.register() path
let fallbackSkill = null;
dshPlugin.apply({
  skills: {
    register(skill) {
      fallbackSkill = skill;
    },
  },
});
assert.ok(fallbackSkill);
assert.equal(fallbackSkill.name, 'autoresearch');
assert.equal(fallbackSkill.source, 'bundled');

// 3. Ensure OpenCode root entrypoint remains unaffected
assert.equal(openCodePlugin.id, 'autoresearch');
assert.equal(typeof openCodePlugin.server, 'function');
assert.equal(typeof openCodePlugin.setup, 'function');
"""
        proc = subprocess.run(
            ["node", "--input-type=module", "-e", node_script],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Node Cordis plugin test failed:\n{proc.stderr}\n{proc.stdout}")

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

    def test_all_23_hosts_have_bilingual_install_guides_and_core_docs(self) -> None:
        self.assertTrue((REPO_ROOT / "docs/install/README.md").is_file())
        self.assertTrue((REPO_ROOT / "docs/zh/install/README.md").is_file())

        expected_method_anchors = [
            "agent-prompt",
            "custom-marketplace",
            "direct-cli",
            "npx-skills",
            "gh-skill",
            "zip-upload",
            "manual-install",
        ]
        anchor_re = re.compile(r'<a\s+id="([a-z0-9_-]+)"\s*></a>')
        for rel in ("docs/install/methods-examples.md", "docs/zh/install/methods-examples.md"):
            ex_path = REPO_ROOT / rel
            self.assertTrue(ex_path.is_file(), f"Missing examples doc: {rel}")
            found_anchors = anchor_re.findall(ex_path.read_text(encoding="utf-8"))
            self.assertEqual(found_anchors, expected_method_anchors, f"Anchor mismatch in {rel}")

        valid_anchor_set = set(expected_method_anchors)
        ex_anchor_ref_re = re.compile(r"methods-examples\.md#([a-z0-9_-]+)")
        for slug in ALL_23_HOST_SLUGS:
            en_path = REPO_ROOT / f"docs/install/{slug}.md"
            zh_path = REPO_ROOT / f"docs/zh/install/{slug}.md"
            self.assertTrue(en_path.is_file(), f"Missing EN guide: {slug}")
            self.assertTrue(zh_path.is_file(), f"Missing ZH guide: {slug}")
            en_txt = en_path.read_text(encoding="utf-8")
            zh_txt = zh_path.read_text(encoding="utf-8")
            self.assertIn("CLI Command / Binary:", en_txt)
            self.assertIn("命令行入口：", zh_txt)
            self.assertRegex(en_txt, r"(?m)^## Option 1:.*Prompt.*\(Most Recommended\)$")
            self.assertRegex(zh_txt, r"(?m)^## 方式 1：.*提示词.*（最推荐）$")
            self.assertIn("methods-examples.md", en_txt)
            self.assertIn("methods-examples.md", zh_txt)
            for label, txt in ((en_path, en_txt), (zh_path, zh_txt)):
                for ref in ex_anchor_ref_re.findall(txt):
                    self.assertIn(ref, valid_anchor_set, f"Invalid example anchor #{ref} in {label}")

        for doc in (
            "cli-guide.md",
            "workspace-organization.md",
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
            # Strip fenced code blocks, inline code, URLs, link targets, HTML comments,
            # and structural HTML tags (keeping visible alt="..." text checked).
            prose = re.sub(r"```[\s\S]*?```", "", md)
            prose = re.sub(r"`[^`]+`", "", prose)
            prose = re.sub(r"\]\([^)]+\)", "]", prose)
            prose = re.sub(r"https?://\S+", "", prose)
            prose = re.sub(r"<!--[\s\S]*?-->", "", prose)
            alt_texts = re.findall(r'\balt="([^"]*)"', prose)
            prose = re.sub(r"<[^>]+>", " ", prose) + " " + " ".join(alt_texts)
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

    def test_readme_bilingual_sync_anchors_assets_and_registry_numbers(self) -> None:
        en_md = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        zh_md = (REPO_ROOT / "README_ZH.md").read_text(encoding="utf-8")

        expected_sections = [
            "hero",
            "news",
            "quickstart",
            "commands",
            "examples",
            "workflow",
            "modes",
            "domains",
            "verification",
            "install",
            "docs",
            "community",
            "contributing",
        ]
        section_re = re.compile(r"<!--\s*section:([a-z0-9_-]+)\s*-->")
        en_sections = section_re.findall(en_md)
        zh_sections = section_re.findall(zh_md)
        self.assertEqual(en_sections, expected_sections)
        self.assertEqual(zh_sections, expected_sections)

        anchor_re = re.compile(r'<a\s+id="([a-z0-9_-]+)"\s*></a>')
        en_anchors = anchor_re.findall(en_md)
        zh_anchors = anchor_re.findall(zh_md)
        self.assertEqual(en_anchors, zh_anchors)
        self.assertEqual(en_anchors, expected_sections[1:])

        for label, text, anchors in (
            ("README.md", en_md, set(en_anchors)),
            ("README_ZH.md", zh_md, set(zh_anchors)),
        ):
            # Internal anchor links (HTML href="#..." and Markdown ](#...)) must resolve
            for target in re.findall(r'href="#([a-z0-9_-]+)"', text):
                self.assertIn(target, anchors, f"Broken HTML anchor #{target} in {label}")
            for target in re.findall(r"\]\(#([a-z0-9_-]+)\)", text):
                self.assertIn(target, anchors, f"Broken Markdown anchor #{target} in {label}")

            # Relative HTML href links must exist on disk
            for href in re.findall(r'href="([^"#]+)"', text):
                if href.startswith(("http://", "https://", "mailto:")):
                    continue
                self.assertTrue(
                    (REPO_ROOT / href).exists(),
                    f"Broken HTML href {href!r} in {label}",
                )

            # All referenced local visual assets (src / srcset) must exist and be non-empty
            img_paths = [
                p
                for p in re.findall(r'(?:src|srcset)="([^"]+)"', text)
                if not p.startswith(("http://", "https://"))
            ]
            theme_imgs = [p for p in img_paths if p.startswith("assets/readme/")]
            qr_imgs = [p for p in img_paths if p.startswith("assets/community/")]
            self.assertEqual(len(theme_imgs), 6, f"Expected 3 light/dark image pairs in {label}")
            self.assertEqual(len(qr_imgs), 3, f"Expected 3 WeChat community QR images in {label}")
            for rel_img in img_paths:
                img_file = REPO_ROOT / rel_img
                self.assertTrue(img_file.is_file(), f"Missing visual asset {rel_img} referenced in {label}")
                self.assertGreater(img_file.stat().st_size, 0, f"Empty visual asset {rel_img}")

        # Standalone brand assets and editable sources must be present
        for asset_rel in (
            "assets/readme/logo.svg",
            "assets/readme/logo.png",
            "assets/readme/social-preview.png",
            "assets/readme/sources/render_assets.py",
            "assets/readme/sources/README.md",
        ):
            p = REPO_ROOT / asset_rel
            self.assertTrue(p.is_file(), f"Missing brand/source file: {asset_rel}")
            self.assertGreater(p.stat().st_size, 0)

        # Key factual metrics must match live registry / state machine / pyproject.toml
        domains = json.loads((REPO_ROOT / "skills/autoresearch/registry/domains.json").read_text(encoding="utf-8"))
        venues = json.loads((REPO_ROOT / "skills/autoresearch/registry/venues.json").read_text(encoding="utf-8"))
        domain_count = len(domains["domains"]) if isinstance(domains, dict) and "domains" in domains else len(domains)
        venue_count = len(venues["venues"]) if isinstance(venues, dict) and "venues" in venues else len(venues)

        scripts_dir = str(REPO_ROOT / "skills/autoresearch/scripts")
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)
        import state_manager  # type: ignore[import-not-found]

        state_count = len(state_manager.STATES)
        pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        ver_match = re.search(r'^version\s*=\s*"([^"]+)"', pyproject, flags=re.MULTILINE)
        assert ver_match is not None
        version_str = ver_match.group(1)

        for label, text in (("README.md", en_md), ("README_ZH.md", zh_md)):
            self.assertIn("EasyARIS: Easy Auto-Research In Sleep", text, f"Missing brand title in {label}")
            for cmd_snippet in (
                "easyaris report",
                "easyaris review ",
                "easyaris peer-review",
                "easyaris revise --mode external",
                "easyaris review-loop start",
                "easyaris config --review-rounds",
                "easyaris tidy --clean-build",
                "easyaris pack --tidy",
                "easyaris update --check",
                "./install.sh --update",
            ):
                self.assertIn(cmd_snippet, text, f"Missing CLI example {cmd_snippet!r} in {label}")
            for token in (
                str(domain_count),
                str(venue_count),
                str(len(ALL_23_HOST_SLUGS)),
                str(state_count),
                version_str,
                "22.20",
            ):
                self.assertIn(token, text, f"Expected live metric {token!r} in {label}")

        self.assertIn("assets/star-history/star-history-light.svg", en_md)
        self.assertIn("assets/star-history/star-history-dark.svg", en_md)
        self.assertNotIn("api.star-history.com/svg", en_md)
        self.assertNotIn("api.star-history.com", zh_md)

    def test_star_history_generator_and_workflow(self) -> None:
        import tempfile

        wf_path = REPO_ROOT / ".github/workflows/star-history.yml"
        script_path = REPO_ROOT / "scripts/update_star_history.py"
        self.assertTrue(wf_path.is_file())
        self.assertTrue(script_path.is_file())

        wf_txt = wf_path.read_text(encoding="utf-8")
        self.assertIn("watch:", wf_txt)
        self.assertIn("schedule:", wf_txt)
        self.assertIn("workflow_dispatch:", wf_txt)
        self.assertIn("contents: write", wf_txt)
        self.assertIn("scripts/update_star_history.py", wf_txt)

        for rel in (
            "assets/star-history/history.json",
            "assets/star-history/star-history-light.svg",
            "assets/star-history/star-history-dark.svg",
        ):
            p = REPO_ROOT / rel
            self.assertTrue(p.is_file(), f"Missing Star History artifact: {rel}")
            self.assertGreater(p.stat().st_size, 0)

        spec = importlib.util.spec_from_file_location("easyaris_star_history", script_path)
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        sys.modules["easyaris_star_history"] = mod
        spec.loader.exec_module(mod)

        # Render tests across 0 stars, multi-wave 24 stars, and high-scale 50k stars
        sample_cases = [
            {
                "repo": "Ferry1231/EasyARIS",
                "created_at": "2026-12-15T16:43:30Z",
                "updated_date": "2026-12-17",
                "updated_at": "2026-12-17T03:55:00Z",
                "stargazers_count": 0,
                "points": [{"t": "2026-12-15T16:43:30Z", "stars": 0}],
            },
            json.loads((REPO_ROOT / "assets/star-history/history.json").read_text(encoding="utf-8")),
            {
                "repo": "Ferry1231/EasyARIS",
                "created_at": "2025-01-01T00:00:00Z",
                "updated_date": "2026-12-17",
                "updated_at": "2026-12-17T03:55:00Z",
                "stargazers_count": 52400,
                "points": [
                    {"t": "2025-01-01T00:00:00Z", "stars": 0},
                    {"t": "2025-06-01T00:00:00Z", "stars": 12000},
                    {"t": "2026-06-01T00:00:00Z", "stars": 38000},
                    {"t": "2026-12-17T03:55:00Z", "stars": 52400},
                ],
            },
        ]
        with tempfile.TemporaryDirectory() as td:
            out_dir = Path(td)
            for idx, hist in enumerate(sample_cases):
                case_dir = out_dir / f"case_{idx}"
                res1 = mod.write_star_history_assets(hist, case_dir)
                self.assertTrue(res1["changed"])
                light = (case_dir / "star-history-light.svg").read_text(encoding="utf-8")
                dark = (case_dir / "star-history-dark.svg").read_text(encoding="utf-8")
                self.assertIn("<svg ", light)
                self.assertIn("</svg>", light)
                self.assertIn("Ferry1231/EasyARIS", light)
                self.assertIn("Ferry1231/EasyARIS", dark)
                self.assertNotEqual(light, dark)
                # Idempotent second write must skip rewrite when nothing changed
                res2 = mod.write_star_history_assets(hist, case_dir)
                self.assertFalse(res2["changed"])

    def test_docs_use_software_terminology_without_host_or_suju(self) -> None:
        doc_files = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "README_ZH.md",
            REPO_ROOT / ".opencode/INSTALL.md",
            REPO_ROOT / "assets/readme/sources/README.md",
            REPO_ROOT / "skills/autoresearch/SKILL.md",
            REPO_ROOT / "skills/autoresearch/assets/templates/disclosure_template.md",
            *sorted((REPO_ROOT / "docs").rglob("*.md")),
            *sorted((REPO_ROOT / "examples").rglob("*.md")),
            *sorted((REPO_ROOT / "plugins").rglob("README.md")),
            *sorted((REPO_ROOT / "skills/autoresearch/references").glob("*.md")),
            *sorted((REPO_ROOT / "skills/autoresearch/references/literature").glob("*.md")),
        ]
        for f in doc_files:
            txt = f.read_text(encoding="utf-8")
            self.assertNotIn("宿主", txt, f"Found awkward term '宿主' in {f.relative_to(REPO_ROOT)}")
            self.assertNotIn("研究粒度", txt, f"Found old term '研究粒度' in {f.relative_to(REPO_ROOT)}")
            self.assertNotIn("入口粒度", txt, f"Found old term '入口粒度' in {f.relative_to(REPO_ROOT)}")
            host_hits = re.findall(r"\bhosts?\b", txt, flags=re.IGNORECASE)
            self.assertEqual(
                host_hits,
                [],
                f"Found 'host' wording in {f.relative_to(REPO_ROOT)}: {host_hits[:5]}",
            )
        self.assertIn("Where can you start?", (REPO_ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn("你可以从哪里开始研究？", (REPO_ROOT / "README_ZH.md").read_text(encoding="utf-8"))

    def test_core_scripts_and_installer_are_stdlib_only(self) -> None:
        allowed_local = {p.stem for p in (REPO_ROOT / "skills/autoresearch/scripts").glob("*.py")}
        stdlib = set(sys.stdlib_module_names)
        py_files = [
            *sorted((REPO_ROOT / "skills/autoresearch/scripts").glob("*.py")),
            REPO_ROOT / "installers/install_skill.py",
            REPO_ROOT / "scripts/update_star_history.py",
            REPO_ROOT / "scripts/eval_literature_retrieval.py",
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
