"""Tests for the EasyARIS Project Homepage (site/) assets, data sync, SEO, and Pages workflow."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"


class TestHomepageSite(unittest.TestCase):
    def test_site_files_and_github_pages_workflow_exist(self) -> None:
        required = [
            SITE_DIR / "index.html",
            SITE_DIR / "styles.css",
            SITE_DIR / "app.js",
            SITE_DIR / "data.js",
            SITE_DIR / "build_data.py",
            SITE_DIR / ".nojekyll",
            REPO_ROOT / ".github" / "workflows" / "pages.yml",
        ]
        for p in required:
            self.assertTrue(p.is_file(), f"Missing homepage file: {p.relative_to(REPO_ROOT)}")

        for asset in (
            "logo.svg",
            "logo.png",
            "social-preview.png",
            "walkthrough-en-light.png",
            "walkthrough-en-dark.png",
            "walkthrough-zh-light.png",
            "walkthrough-zh-dark.png",
        ):
            ap = SITE_DIR / "assets" / asset
            self.assertTrue(ap.is_file(), f"Missing site asset: {asset}")
            self.assertGreater(ap.stat().st_size, 0)

    def test_site_data_js_matches_live_registries_and_version(self) -> None:
        raw_js = (SITE_DIR / "data.js").read_text(encoding="utf-8")
        m = re.search(r"window\.EASYARIS_DATA\s*=\s*(\{[\s\S]*\});", raw_js)
        self.assertIsNotNone(m, "site/data.js must assign window.EASYARIS_DATA")
        assert m is not None
        site_data = json.loads(m.group(1))

        domains = json.loads((REPO_ROOT / "skills/autoresearch/registry/domains.json").read_text(encoding="utf-8"))
        venues = json.loads((REPO_ROOT / "skills/autoresearch/registry/venues.json").read_text(encoding="utf-8"))
        pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        ver_m = re.search(r'^version\s*=\s*"([^"]+)"', pyproject, flags=re.MULTILINE)
        assert ver_m is not None

        self.assertEqual(site_data["version"], ver_m.group(1))
        self.assertEqual(site_data["domain_count"], len(domains["domains"]))
        self.assertEqual(site_data["venue_count"], len(venues["venues"]))
        self.assertEqual(site_data["software_count"], 23)
        self.assertEqual(len(site_data["domains"]), 24)
        self.assertEqual(len(site_data["software"]), 23)
        sw_slugs = {s["slug"] for s in site_data["software"]}
        self.assertIn("zcode", sw_slugs)
        self.assertIn("minimax-code", sw_slugs)
        self.assertIn("tokenworks", sw_slugs)

    def test_html_seo_single_h1_and_terminology_integrity(self) -> None:
        html_txt = (SITE_DIR / "index.html").read_text(encoding="utf-8")
        app_txt = (SITE_DIR / "app.js").read_text(encoding="utf-8")

        # Single <h1>, title, meta description, canonical semantic tags
        self.assertEqual(len(re.findall(r"<h1\b", html_txt)), 1, "Homepage should contain exactly one <h1>")
        self.assertIn("<title>EasyARIS — Easy Auto-Research In Sleep</title>", html_txt)
        self.assertIn('name="description"', html_txt)
        self.assertIn("<main>", html_txt)
        self.assertIn("<footer", html_txt)

        # Ensure terminology avoids awkward '宿主'
        self.assertNotIn("宿主", html_txt)
        self.assertNotIn("宿主", app_txt)

        # Verify all local asset paths referenced in index.html exist inside site/
        for ref in re.findall(r'(?:src|href)="(assets/[^"]+)"', html_txt):
            self.assertTrue((SITE_DIR / ref).is_file(), f"Broken site asset ref: {ref}")

    def test_no_sha256_archive_sealing_theater_across_site_readme_docs_and_scripts(self) -> None:
        forbidden_re = re.compile(r"(sha-?256|archive_sealer|seal_manifest|tampered_runs|bundle_sha256)", re.IGNORECASE)
        targets: list[Path] = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "README_ZH.md",
            SITE_DIR / "index.html",
            SITE_DIR / "app.js",
            SITE_DIR / "data.js",
        ]
        targets.extend(sorted((REPO_ROOT / "docs").rglob("*.md")))
        targets.extend(sorted((REPO_ROOT / "skills" / "autoresearch" / "scripts").glob("*.py")))
        for path in targets:
            txt = path.read_text(encoding="utf-8")
            m = forbidden_re.search(txt)
            self.assertIsNone(
                m,
                f"Unexpected SHA-256 / archive sealing token {m.group(0)!r} in {path.relative_to(REPO_ROOT)}"
                if m
                else "",
            )


if __name__ == "__main__":
    unittest.main()
