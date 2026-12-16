# EasyARIS README Visual Assets — Sources & Attribution

All visual assets in `assets/readme/` are original artwork created specifically for **EasyARIS** in a calm **Research Editorial** aesthetic and rendered deterministically from editable HTML/SVG source code.

## Palette

| Role | Light Theme | Dark Theme |
| :--- | :--- | :--- |
| Canvas | `#F5F2E9` (warm ivory) | `#131D1A` (deep ink) |
| Surface | `#FAF8F3` | `#192622` |
| Primary Ink | `#192522` | `#EDEBE1` |
| Verified / Primary Accent | `#285A46` (forest green) | `#8FC0A6` (muted sage) |
| Counterexample / Revision Accent | `#B66A45` (muted copper) | `#D9926E` (warm terracotta) |

## Fonts & Licenses

Every typeface used during rasterization is open-source under the **SIL Open Font License 1.1 (OFL-1.1)**:

- **EB Garamond** (`fonts-ebgaramond`) — English display wordmark
- **IBM Plex Serif / Sans / Mono** (`fonts-ibm-plex`) — editorial headings, diagrams, and code/state tokens
- **Inter** (`fonts-inter`) — UI and English diagram body text
- **Noto Serif CJK SC / Noto Sans CJK SC / Noto Sans Mono CJK SC** — Chinese display headings, body copy, and terminal annotations

No third-party illustrations, university/conference logos, or images from other repositories are used.

## Reproducing All Assets

Requires Python 3.10+, Playwright (`playwright`), Pillow (`PIL`), Chromium/Chrome, and the SIL OFL fonts above:

```bash
python3 assets/readme/sources/render_assets.py
```

The walkthrough storyboards (`walkthrough-*.png`) capture live output directly from `skills/autoresearch/scripts/ar_cli.py` against repository fixtures (`tests/fixtures/replay_negative_gate/` and `tests/fixtures/smoke_math_project/`) during generation — no fabricated metrics or simulated paper outputs are used.
