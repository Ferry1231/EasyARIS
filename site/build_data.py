#!/usr/bin/env python3
"""Build site/data.js and sync static visual assets for the EasyARIS Project Homepage.

Reads live registry metadata directly from:
  - skills/autoresearch/registry/domains.json (24 first-level disciplines)
  - skills/autoresearch/registry/venues.json (97 conferences & journals)
  - pyproject.toml (current release version)

Python 3.10+ standard library only.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"
SITE_ASSETS_DIR = SITE_DIR / "assets"

DOMAIN_CLUSTERS: dict[str, str] = {
    "mathematics": "math-theory",
    "algorithms-learning-theory": "math-theory",
    "operations-research": "math-theory",
    "statistics-causal-inference": "math-theory",
    "numerical-analysis": "math-theory",
    "artificial-intelligence": "ai-systems",
    "computer-systems": "ai-systems",
    "data-mining-databases": "ai-systems",
    "information-theory-communications": "ai-systems",
    "pl-software-engineering": "ai-systems",
    "formal-methods": "ai-systems",
    "cryptography-security": "ai-systems",
    "computer-graphics": "ai-systems",
    "eda-architecture": "ai-systems",
    "physics": "physics-eng",
    "control-theory": "physics-eng",
    "robotics-engineering": "physics-eng",
    "chemistry-materials": "life-earth",
    "computational-biology-medicine": "life-earth",
    "computational-neuroscience": "life-earth",
    "earth-space-sciences": "life-earth",
    "computational-economics": "econ-social",
    "computational-finance": "econ-social",
    "computational-social-science": "econ-social",
}

SOFTWARE_CATALOG: list[dict[str, Any]] = [
    {
        "slug": "claude-code",
        "name": "Claude Code",
        "cli": "claude",
        "channel_en": "Self-hosted Marketplace CLI",
        "channel_zh": "自建市场命令行",
        "install_cmd": "claude plugin marketplace add Ferry1231/EasyARIS\nclaude plugin install autoresearch@easyaris-marketplace",
        "update_cmd": "claude plugin update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.claude/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "codex",
        "name": "Codex (App / CLI / IDE)",
        "cli": "codex",
        "channel_en": "Self-hosted Marketplace CLI",
        "channel_zh": "自建市场命令行",
        "install_cmd": "codex plugin marketplace add Ferry1231/EasyARIS\n# Then enable `autoresearch` in `/plugins`",
        "update_cmd": "easyaris update --all-installed",
        "skill_dir": "~/.agents/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "antigravity",
        "name": "Antigravity",
        "cli": "agy",
        "channel_en": "Direct GitHub Plugin CLI",
        "channel_zh": "直连 GitHub 插件命令行",
        "install_cmd": "agy plugin install https://github.com/Ferry1231/EasyARIS",
        "update_cmd": "agy plugin install https://github.com/Ferry1231/EasyARIS",
        "skill_dir": "~/.gemini/config/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "workbuddy",
        "name": "WorkBuddy / CodeBuddy",
        "cli": "codebuddy",
        "channel_en": "Marketplace CLI / Desktop ZIP",
        "channel_zh": "自建市场 CLI / 桌面端压缩包",
        "install_cmd": "codebuddy plugin marketplace add Ferry1231/EasyARIS\ncodebuddy plugin install autoresearch@easyaris-marketplace",
        "update_cmd": "easyaris update --all-installed --export-zip ./autoresearch-skill.zip",
        "skill_dir": "~/.workbuddy/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "cursor",
        "name": "Cursor / Grok Build Desktop",
        "cli": "cursor-agent",
        "channel_en": "Cursor Plugin / Marketplace",
        "channel_zh": "Cursor 插件与自建市场",
        "install_cmd": "npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor -g",
        "update_cmd": "npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor -g",
        "skill_dir": "~/.cursor/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "qoder",
        "name": "Qoder (International)",
        "cli": "qoder",
        "channel_en": "Self-hosted Marketplace CLI",
        "channel_zh": "自建市场命令行",
        "install_cmd": "qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git\nqoder plugins install autoresearch@easyaris-marketplace",
        "update_cmd": "qoder plugins update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.qoder/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "qoder-cn",
        "name": "Qoder CN (China Edition)",
        "cli": "qodercn",
        "channel_en": "Self-hosted Marketplace CLI",
        "channel_zh": "自建市场命令行",
        "install_cmd": "qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git\nqodercn plugins install autoresearch@easyaris-marketplace",
        "update_cmd": "qodercn plugins update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.qoder-cn/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "gemini-cli",
        "name": "Gemini CLI",
        "cli": "gemini",
        "channel_en": "Direct GitHub Extension CLI",
        "channel_zh": "直连 GitHub 扩展命令行",
        "install_cmd": "gemini extensions install https://github.com/Ferry1231/EasyARIS --ref=main",
        "update_cmd": "gemini extensions update autoresearch",
        "skill_dir": "~/.gemini/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "github-copilot",
        "name": "GitHub Copilot CLI",
        "cli": "copilot",
        "channel_en": "Marketplace / Direct Plugin",
        "channel_zh": "自建市场 / 直连插件",
        "install_cmd": "copilot plugin marketplace add Ferry1231/EasyARIS\ncopilot plugin install autoresearch@easyaris-marketplace",
        "update_cmd": "copilot plugin update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.copilot/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "grok-build",
        "name": "Grok Build CLI",
        "cli": "grok",
        "channel_en": "Self-hosted Marketplace CLI",
        "channel_zh": "自建市场命令行（需 --trust）",
        "install_cmd": "grok plugin marketplace add Ferry1231/EasyARIS\ngrok plugin install autoresearch@easyaris-marketplace --trust",
        "update_cmd": "grok plugin update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.grok/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "qwen-code",
        "name": "Qwen Code",
        "cli": "qwen",
        "channel_en": "Direct GitHub Extension CLI",
        "channel_zh": "直连 GitHub 扩展命令行",
        "install_cmd": "qwen extensions install https://github.com/Ferry1231/EasyARIS",
        "update_cmd": "qwen extensions update autoresearch",
        "skill_dir": "~/.qwen/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "trae",
        "name": "TRAE / TRAE CLI",
        "cli": "traecli",
        "channel_en": "Self-hosted Marketplace CLI",
        "channel_zh": "自建市场命令行",
        "install_cmd": "traecli plugin marketplace add Ferry1231/EasyARIS\ntraecli plugin install autoresearch@easyaris-marketplace",
        "update_cmd": "traecli plugin update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.trae/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "opencode",
        "name": "OpenCode",
        "cli": "opencode",
        "channel_en": "Direct GitHub Plugin Config",
        "channel_zh": "直连 GitHub 插件配置",
        "install_cmd": "# Add to opencode.json:\n# \"plugins\": [\"autoresearch@git+https://github.com/Ferry1231/EasyARIS.git\"]",
        "update_cmd": "easyaris update --all-installed",
        "skill_dir": "~/.config/opencode/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "devin",
        "name": "Devin CLI",
        "cli": "devin",
        "channel_en": "Direct GitHub Plugin CLI",
        "channel_zh": "直连 GitHub 插件命令行",
        "install_cmd": "devin plugins install Ferry1231/EasyARIS",
        "update_cmd": "devin plugins update autoresearch",
        "skill_dir": "~/.config/devin/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "factory-droid",
        "name": "Factory Droid",
        "cli": "droid",
        "channel_en": "Self-hosted Marketplace CLI",
        "channel_zh": "自建市场命令行",
        "install_cmd": "droid plugin marketplace add https://github.com/Ferry1231/EasyARIS\ndroid plugin install autoresearch@easyaris-marketplace --scope user",
        "update_cmd": "droid plugin update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.factory/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "kimi-code",
        "name": "Kimi Code",
        "cli": "kimi",
        "channel_en": "Direct GitHub Plugin CLI",
        "channel_zh": "直连 GitHub 插件命令行",
        "install_cmd": "kimi plugin install https://github.com/Ferry1231/EasyARIS",
        "update_cmd": "kimi plugin update autoresearch",
        "skill_dir": "~/.kimi/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "pi",
        "name": "Pi",
        "cli": "pi",
        "channel_en": "Direct Git Package CLI",
        "channel_zh": "直连 Git 扩展包命令行",
        "install_cmd": "pi install git:github.com/Ferry1231/EasyARIS",
        "update_cmd": "pi update",
        "skill_dir": "~/.pi/agent/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "hermes",
        "name": "Hermes Agent",
        "cli": "hermes",
        "channel_en": "Direct GitHub Plugin CLI",
        "channel_zh": "直连 GitHub 插件命令行",
        "install_cmd": "hermes plugins install Ferry1231/EasyARIS --enable",
        "update_cmd": "hermes plugins update autoresearch",
        "skill_dir": "~/.hermes/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "muse",
        "name": "Muse",
        "cli": "muse",
        "channel_en": "Local Native Plugin CLI",
        "channel_zh": "本地原生插件命令行",
        "install_cmd": "git clone https://github.com/Ferry1231/EasyARIS.git\nmuse plugins install ./EasyARIS && muse plugins approve autoresearch",
        "update_cmd": "cd EasyARIS && git pull && ./install.sh --update --no-pull",
        "skill_dir": "~/.muse/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "dsh",
        "name": "DeepSeek Harness",
        "cli": "dsh",
        "channel_en": "Native Cordis Bundle Plugin",
        "channel_zh": "原生零构建 Cordis 插件",
        "install_cmd": "dsh plugin add github:Ferry1231/EasyARIS\n# Or standalone skill copy:\n./install.sh --software dsh --target-dir ~/.dsh/skills",
        "update_cmd": "./install.sh --update --software dsh --target-dir ~/.dsh/skills",
        "skill_dir": "~/.dsh/skills/autoresearch",
        "featured": False,
    },
    {
        "slug": "zcode",
        "name": "ZCode (Desktop / CLI)",
        "cli": "zcode",
        "channel_en": "Self-hosted Marketplace (UI & CLI)",
        "channel_zh": "自建插件市场（桌面端 / 命令行）",
        "install_cmd": "zcode plugins marketplace add Ferry1231/EasyARIS\nzcode plugins install autoresearch@easyaris-marketplace --scope user\nzcode plugins enable autoresearch@easyaris-marketplace",
        "update_cmd": "zcode plugins marketplace update easyaris-marketplace\nzcode plugins update autoresearch@easyaris-marketplace",
        "skill_dir": "~/.zcode/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "minimax-code",
        "name": "MiniMax Code (Desktop / mcode)",
        "cli": "mcode",
        "channel_en": "Plugin V1 (Desktop Market / Local CLI)",
        "channel_zh": "原生 Plugin V1（桌面市场 / 本地 CLI）",
        "install_cmd": "git clone https://github.com/Ferry1231/EasyARIS.git && cd EasyARIS\n./install.sh --software minimax-code --scope global --install-plugin\nmcode plugin enable autoresearch@local",
        "update_cmd": "./install.sh --update --software minimax-code --install-plugin",
        "skill_dir": "~/.agents/skills/autoresearch",
        "featured": True,
    },
    {
        "slug": "tokenworks",
        "name": "USTC TokenWorks (词元工坊)",
        "cli": "tokenworks",
        "channel_en": "Native Cordis Plugin (Plugins UI / Skills)",
        "channel_zh": "原生零构建 Cordis 插件（插件页 / 技能）",
        "install_cmd": "# USTC TokenWorks GUI: Plugins -> Add Plugin -> paste:\nhttps://github.com/Ferry1231/EasyARIS\n# (Keep default npm/mirror registry; or standalone copy:)\n./install.sh --software tokenworks --scope global",
        "update_cmd": "./install.sh --update --software tokenworks",
        "skill_dir": "tokenworks-desktop-harness/skills/autoresearch",
        "featured": True,
    },
]


def _read_version() -> str:
    txt = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    m = re.search(r'^version\s*=\s*"([^"]+)"', txt, flags=re.MULTILINE)
    return m.group(1) if m else "0.3.0"


def build_site_data() -> dict[str, Any]:
    raw_domains = json.loads((REPO_ROOT / "skills/autoresearch/registry/domains.json").read_text(encoding="utf-8"))
    raw_venues = json.loads((REPO_ROOT / "skills/autoresearch/registry/venues.json").read_text(encoding="utf-8"))

    venues_by_id: dict[str, dict[str, Any]] = {}
    for v in raw_venues["venues"]:
        venues_by_id[v["id"]] = {
            "id": v["id"],
            "name": v["name"],
            "short": v["short_name"],
            "type": v["venue_type"],
            "pages": v.get("typical_page_limit"),
            "aliases": v.get("aliases", []),
            "focus": v.get("focus", ""),
            "guide": v["guide_path"],
            "domain_id": v["domain_id"],
        }

    domains_out: list[dict[str, Any]] = []
    for d in sorted(raw_domains["domains"], key=lambda x: x["number"]):
        dom_venues = [venues_by_id[vid] for vid in d.get("venue_ids", []) if vid in venues_by_id]
        domains_out.append(
            {
                "number": d["number"],
                "id": d["id"],
                "cluster": DOMAIN_CLUSTERS.get(d["id"], "ai-systems"),
                "name_en": d["name_en"],
                "name_zh": d["name_zh"],
                "aliases": d.get("aliases", []),
                "directions": d.get("example_directions", []),
                "paradigm": d.get("research_paradigm", ""),
                "guide": d["guide_path"],
                "venues": dom_venues,
            }
        )

    return {
        "version": _read_version(),
        "repo": "Ferry1231/EasyARIS",
        "domain_count": len(domains_out),
        "venue_count": len(venues_by_id),
        "software_count": len(SOFTWARE_CATALOG),
        "script_count": len(list((REPO_ROOT / "skills/autoresearch/scripts").glob("*.py"))),
        "domains": domains_out,
        "software": SOFTWARE_CATALOG,
    }


def sync_assets() -> list[str]:
    SITE_ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    src_dir = REPO_ROOT / "assets" / "readme"
    files = [
        "logo.svg",
        "logo.png",
        "social-preview.png",
        "walkthrough-en-light.png",
        "walkthrough-en-dark.png",
        "walkthrough-zh-light.png",
        "walkthrough-zh-dark.png",
    ]
    copied: list[str] = []
    for name in files:
        src = src_dir / name
        if src.is_file():
            shutil.copy2(src, SITE_ASSETS_DIR / name)
            copied.append(name)
    return copied


def main() -> int:
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    payload = build_site_data()
    js_out = (
        "// Auto-generated by site/build_data.py from live EasyARIS registries.\n"
        "window.EASYARIS_DATA = "
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + ";\n"
    )
    (SITE_DIR / "data.js").write_text(js_out, encoding="utf-8")
    copied = sync_assets()
    print(
        f"Built site/data.js (v{payload['version']}, {payload['domain_count']} domains, "
        f"{payload['venue_count']} venues, {payload['software_count']} software tools) "
        f"and synced {len(copied)} assets."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
