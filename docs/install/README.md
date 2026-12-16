# Installation Hub: 18 Coding-Agent Hosts & 7 Self-Hosted Channels

**English** | [Chinese](../zh/install/README.md)

EasyARIS (`Ferry1231/EasyARIS`) supports **18 coding-agent hosts** with **zero dependency on official marketplace review**. Every plugin manifest and self-hosted marketplace catalog lives directly in this repository pointing to the single source of truth: `skills/autoresearch/`.

---

## 1. The 7 Supported Installation Channels

Choose whichever method fits your host and environment:

| # | Channel | Command / Mechanism | Best For |
| :-: | :--- | :--- | :--- |
| **1** | **Self-Hosted Marketplace** | Add `Ferry1231/EasyARIS` as a custom GitHub marketplace, then install `autoresearch@easyaris-marketplace` | Claude Code, Codex, GitHub Copilot CLI, Factory Droid, Grok Build CLI |
| **2** | **Native GitHub Plugin / Extension** | Install directly from `https://github.com/Ferry1231/EasyARIS` or a local clone using the host's native plugin manager | Antigravity, Devin CLI, Gemini CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, Muse |
| **3** | **Send Install Prompt to the Agent** | Paste a single prompt instructing your agent to fetch and follow your host's raw GitHub install guide | Zero-memorization setup in any host with web/shell tools |
| **4** | **`npx skills add`** | `npx skills add Ferry1231/EasyARIS --skill autoresearch` | Fast cross-agent installation via the open Agent Skills CLI |
| **5** | **`gh skill install`** | `gh skill install Ferry1231/EasyARIS autoresearch --scope user` (GitHub CLI v2.90+) | Native GitHub CLI users (`--agent` + `--scope user\|repo`) |
| **6** | **ZIP / Skill Archive GUI Import** | `./install.sh --export-zip ./autoresearch-skill.zip` then upload in your app's Skill Upload UI | WorkBuddy, Codex desktop/web uploaders, air-gapped teams |
| **7** | **Manual / Project-Local Install** | `git clone`, `./install.sh --host <host>`, `.\install.ps1 -HostName <host>`, or commit `.agents/skills/autoresearch` inside a repo | Reproducible team repositories, offline machines, custom paths |

---

## 2. 18-Host Installation Index

Click any host for its complete dedicated installation, verification, update, and troubleshooting guide:

| # | Host | Recommended Self-Hosted Install | Dedicated Guide |
| :-: | :--- | :--- | :--- |
| 1 | **Claude Code** | Self-hosted marketplace (`/plugin marketplace add Ferry1231/EasyARIS`) | [claude-code.md](claude-code.md) |
| 2 | **Antigravity** | Direct GitHub plugin (`agy plugin install https://github.com/Ferry1231/EasyARIS`) | [antigravity.md](antigravity.md) |
| 3 | **Codex (App / CLI / IDE)** | Self-hosted marketplace (`codex plugin marketplace add Ferry1231/EasyARIS`) | [codex.md](codex.md) |
| 4 | **Cursor** | `npx skills add` / `gh skill install --agent cursor` / `.cursor/skills/` | [cursor.md](cursor.md) |
| 5 | **Devin CLI** | Direct GitHub plugin (`devin plugins install Ferry1231/EasyARIS`) | [devin.md](devin.md) |
| 6 | **Factory Droid** | Self-hosted marketplace (`droid plugin marketplace add https://github.com/Ferry1231/EasyARIS`) | [factory-droid.md](factory-droid.md) |
| 7 | **Gemini CLI** | Direct GitHub extension (`gemini extensions install https://github.com/Ferry1231/EasyARIS`) | [gemini-cli.md](gemini-cli.md) |
| 8 | **GitHub Copilot CLI** | Self-hosted marketplace (`copilot plugin marketplace add Ferry1231/EasyARIS`) | [github-copilot.md](github-copilot.md) |
| 9 | **Grok Build CLI** | Self-hosted marketplace (`grok plugin marketplace add Ferry1231/EasyARIS`) | [grok-build.md](grok-build.md) |
| 10 | **Kimi Code** | Direct GitHub plugin (`/plugins install https://github.com/Ferry1231/EasyARIS`) | [kimi-code.md](kimi-code.md) |
| 11 | **OpenCode** | Direct GitHub plugin via `opencode.json` (V1 & V2 2.0.4+) | [opencode.md](opencode.md) |
| 12 | **Pi** | Direct GitHub package (`pi install git:github.com/Ferry1231/EasyARIS`) | [pi.md](pi.md) |
| 13 | **Qwen Code** | Direct GitHub extension (`qwen extensions install Ferry1231/EasyARIS`) | [qwen-code.md](qwen-code.md) |
| 14 | **Hermes Agent** | Direct GitHub plugin (`hermes plugins install Ferry1231/EasyARIS --enable`) | [hermes.md](hermes.md) |
| 15 | **Muse** | Local clone native plugin (`muse plugins install ./EasyARIS && muse plugins approve autoresearch`) | [muse.md](muse.md) |
| 16 | **TRAE** | `npx skills add` / `./install.sh --host trae` / `.trae/skills/` | [trae.md](trae.md) |
| 17 | **DeepSeek Harness (`dsh`)** | `./install.sh --host dsh` + optional Cordis wrapper (`plugins/dsh/`) | [dsh.md](dsh.md) |
| 18 | **WorkBuddy** | ZIP GUI upload (`./install.sh --export-zip ./autoresearch-skill.zip`) | [workbuddy.md](workbuddy.md) |

---

## 3. Prerequisites Across All Hosts

- **Python 3.10+** on `PATH` (all 14 toolkit scripts use the Python standard library only; zero `pip install` required).
- Optional enhancements (probed automatically on `init`): `pdflatex`/`latexmk`, `pdftoppm`, `matplotlib`, `numpy`, `sympy`, `pytest`.
- Honest verification status across every host: [docs/compatibility.md](../compatibility.md).
