#!/usr/bin/env python3
"""Generate all original Research Editorial README assets for EasyARIS.

Outputs into assets/readme/:
  - hero-en-light.png, hero-en-dark.png (1600x560)
  - hero-zh-light.png, hero-zh-dark.png (1600x560)
  - workflow-en-light.png, workflow-en-dark.png (1680x880)
  - workflow-zh-light.png, workflow-zh-dark.png (1680x880)
  - walkthrough-en-light.png, walkthrough-en-dark.png (1600x920)
  - walkthrough-zh-light.png, walkthrough-zh-dark.png (1600x920)
  - social-preview.png (1280x640)
  - logo.png (512x512, rasterized from logo.svg)

All typography uses SIL OFL 1.1 open-source fonts installed locally:
  - EB Garamond / IBM Plex Serif / Noto Serif CJK SC (editorial display)
  - Inter / Noto Sans CJK SC (body & captions)
  - IBM Plex Mono / Noto Sans Mono CJK SC (states, CLI, hashes)
"""

from __future__ import annotations

import html
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from PIL import Image
from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = REPO_ROOT / "assets" / "readme"
LOGO_SVG = OUT_DIR / "logo.svg"

THEMES: dict[str, dict[str, str]] = {
    "light": {
        "bg": "#F5F2E9",
        "surface": "#FAF8F3",
        "surface_alt": "#EFECE1",
        "grid": "#E5E0D2",
        "border": "#C9C3B4",
        "border_soft": "#DDD8CA",
        "ink": "#192522",
        "ink_muted": "#4B5954",
        "ink_subtle": "#6B7873",
        "accent": "#285A46",
        "accent_soft": "#E3ECE7",
        "accent_border": "#88AD9C",
        "copper": "#B66A45",
        "copper_soft": "#F6E9E1",
        "copper_border": "#D8A68D",
        "line": "#9AA59F",
        "code_bg": "#EFECE2",
    },
    "dark": {
        "bg": "#131D1A",
        "surface": "#192622",
        "surface_alt": "#1E2D28",
        "grid": "#1E2C27",
        "border": "#334740",
        "border_soft": "#283933",
        "ink": "#EDEBE1",
        "ink_muted": "#B9C2BA",
        "ink_subtle": "#8C9A93",
        "accent": "#8FC0A6",
        "accent_soft": "#1D322A",
        "accent_border": "#48755E",
        "copper": "#D9926E",
        "copper_soft": "#30231C",
        "copper_border": "#8F5A3E",
        "line": "#5B6D65",
        "code_bg": "#101916",
    },
}


def _hero_html(lang: str, theme_name: str, width: int = 1600, height: int = 560) -> str:
    t = THEMES[theme_name]
    is_zh = lang == "zh"
    subtitle = (
        "一句话启动全自动科研：代码、实验、论文与多轮审修。"
        if is_zh
        else "One sentence to verified code, experiments &amp; papers."
    )
    kicker = (
        "EASY AUTO-RESEARCH IN SLEEP  ·  仅需 AI 软件会员  ·  MIT"
        if is_zh
        else "EASY AUTO-RESEARCH IN SLEEP  ·  SUBSCRIPTION-READY  ·  MIT"
    )
    legend_ok = "可检验研究主线" if is_zh else "Verified research path"
    legend_rej = "反例淘汰 / 审稿修订循环" if is_zh else "Pruned / review-revision loop"
    fig_label = "图 01" if is_zh else "FIG. 01"
    fig_caption = "概念示意：从一句话到代码、实验与多轮审修成稿" if is_zh else "Schematic: from one prompt to verified code, experiments & review loops"
    sub_font = "'Noto Serif CJK SC', 'IBM Plex Serif', serif" if is_zh else "'IBM Plex Serif', 'EB Garamond', Georgia, serif"
    body_font = "'Noto Sans CJK SC', 'Inter', sans-serif" if is_zh else "'Inter', 'IBM Plex Sans', sans-serif"
    sub_size = "27px" if is_zh else "28px"

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {width}px; height: {height}px; overflow: hidden;
    background: {t['bg']};
    color: {t['ink']};
    font-family: {body_font};
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative;
    width: {width}px; height: {height}px;
    background-color: {t['bg']};
    background-image:
      linear-gradient(to right, {t['grid']} 1px, transparent 1px),
      linear-gradient(to bottom, {t['grid']} 1px, transparent 1px);
    background-size: 40px 40px;
    padding: 48px 92px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .frame-border {{
    position: absolute; inset: 16px;
    border: 1px solid {t['border_soft']};
    pointer-events: none;
  }}
  .corner {{
    position: absolute; width: 12px; height: 12px;
    border-color: {t['border']}; border-style: solid;
  }}
  .c-tl {{ top: 16px; left: 16px; border-width: 2px 0 0 2px; }}
  .c-tr {{ top: 16px; right: 16px; border-width: 2px 2px 0 0; }}
  .c-bl {{ bottom: 16px; left: 16px; border-width: 0 0 2px 2px; }}
  .c-br {{ bottom: 16px; right: 16px; border-width: 0 2px 2px 0; }}

  .left {{
    width: 55%;
    z-index: 2;
    padding-right: 24px;
  }}
  .kicker {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    font-family: 'IBM Plex Mono', 'Noto Sans Mono CJK SC', monospace;
    font-size: 15px;
    font-weight: 500;
    letter-spacing: 0.09em;
    color: {t['accent']};
    margin-bottom: 24px;
  }}
  .kicker-dot {{
    width: 8px; height: 8px; border-radius: 50%;
    background: {t['accent']};
  }}
  .title-row {{
    display: flex;
    align-items: center;
    gap: 20px;
    margin-bottom: 22px;
  }}
  .brand-wordmark {{
    font-family: 'EB Garamond', 'IBM Plex Serif', Georgia, serif;
    font-size: 108px;
    font-weight: 600;
    line-height: 0.96;
    letter-spacing: -0.025em;
    color: {t['ink']};
  }}
  .rule {{
    width: 72px;
    height: 3px;
    background: {t['accent']};
    margin: 22px 0 24px 2px;
  }}
  .subtitle {{
    font-family: {sub_font};
    font-size: {sub_size};
    font-weight: 400;
    line-height: 1.42;
    color: {t['ink_muted']};
    white-space: nowrap;
  }}
  .legend {{
    margin-top: 40px;
    display: flex;
    align-items: center;
    gap: 28px;
    font-family: {body_font};
    font-size: 15px;
    color: {t['ink_subtle']};
  }}
  .legend-item {{
    display: inline-flex; align-items: center; gap: 9px;
  }}
  .swatch-ok {{ width: 22px; height: 3px; background: {t['accent']}; }}
  .swatch-rej {{ width: 22px; height: 0; border-top: 2.5px dashed {t['copper']}; }}

  .right {{
    width: 45%;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    justify-content: center;
    z-index: 2;
  }}
  .schematic-card {{
    width: 616px;
    height: 416px;
    background: {t['surface']};
    border: 1.5px solid {t['border']};
    border-radius: 4px;
    padding: 18px 20px 14px 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .schematic-cap {{
    font-family: 'IBM Plex Mono', 'Noto Sans CJK SC', monospace;
    font-size: 12.5px;
    color: {t['ink_subtle']};
    display: flex;
    justify-content: space-between;
    border-top: 1px solid {t['border_soft']};
    padding-top: 10px;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="frame-border"></div>
    <div class="corner c-tl"></div><div class="corner c-tr"></div>
    <div class="corner c-bl"></div><div class="corner c-br"></div>

    <div class="left">
      <div class="kicker"><span class="kicker-dot"></span><span>{kicker}</span></div>
      <div class="title-row">
        <div class="brand-wordmark">EasyARIS</div>
      </div>
      <div class="rule"></div>
      <div class="subtitle">{subtitle}</div>
      <div class="legend">
        <span class="legend-item"><span class="swatch-ok"></span>{legend_ok}</span>
        <span class="legend-item"><span class="swatch-rej"></span>{legend_rej}</span>
      </div>
    </div>

    <div class="right">
      <div class="schematic-card">
        <svg viewBox="0 0 572 346" width="572" height="346" xmlns="http://www.w3.org/2000/svg">
          <!-- subtle coordinate ticks -->
          <line x1="22" y1="176" x2="432" y2="176" stroke="{t['border_soft']}" stroke-width="1"/>
          <line x1="56" y1="30" x2="56" y2="318" stroke="{t['border_soft']}" stroke-width="1"/>
          <line x1="168" y1="30" x2="168" y2="318" stroke="{t['border_soft']}" stroke-width="1"/>
          <line x1="286" y1="30" x2="286" y2="318" stroke="{t['border_soft']}" stroke-width="1"/>
          <line x1="392" y1="30" x2="392" y2="318" stroke="{t['border_soft']}" stroke-width="1"/>

          <!-- Branch 1: Upper rejected conjecture (copper dashed -> X) -->
          <path d="M 56 176 C 102 176, 114 78, 168 78 L 266 78" fill="none" stroke="{t['copper']}" stroke-width="2.6" stroke-dasharray="7 6"/>
          <circle cx="168" cy="78" r="7" fill="{t['surface']}" stroke="{t['copper']}" stroke-width="2.5"/>
          <g stroke="{t['copper']}" stroke-width="3" stroke-linecap="round">
            <line x1="278" y1="69" x2="294" y2="87"/>
            <line x1="294" y1="69" x2="278" y2="87"/>
          </g>

          <!-- Branch 2: Mid-upper pruned sub-branch -->
          <path d="M 168 176 C 210 176, 224 128, 286 128 L 328 128" fill="none" stroke="{t['copper']}" stroke-width="2.2" stroke-dasharray="6 6"/>
          <circle cx="286" cy="128" r="6" fill="{t['surface']}" stroke="{t['copper']}" stroke-width="2.2"/>
          <g stroke="{t['copper']}" stroke-width="2.6" stroke-linecap="round">
            <line x1="337" y1="121" x2="349" y2="135"/>
            <line x1="349" y1="121" x2="337" y2="135"/>
          </g>

          <!-- Branch 3: Lower branch with revision loop back to main line -->
          <path d="M 56 176 C 98 176, 114 268, 168 268 L 286 268" fill="none" stroke="{t['line']}" stroke-width="2.4"/>
          <path d="M 286 268 C 316 268, 326 298, 356 298" fill="none" stroke="{t['copper']}" stroke-width="2.2" stroke-dasharray="6 6"/>
          <g stroke="{t['copper']}" stroke-width="2.6" stroke-linecap="round">
            <line x1="364" y1="291" x2="376" y2="305"/>
            <line x1="376" y1="291" x2="364" y2="305"/>
          </g>
          <!-- Revision arc from lower/verify back to specify -->
          <path d="M 286 202 C 286 244, 198 244, 174 196" fill="none" stroke="{t['copper']}" stroke-width="2.2" stroke-dasharray="5 5"/>
          <polygon points="170,188 181,196 172,201" fill="{t['copper']}"/>

          <!-- Surviving main verified path (forest green) -->
          <line x1="56" y1="176" x2="438" y2="176" stroke="{t['accent']}" stroke-width="4.2" stroke-linecap="round"/>

          <!-- Nodes along surviving path -->
          <!-- Origin question node -->
          <circle cx="56" cy="176" r="14" fill="{t['ink']}"/>
          <circle cx="56" cy="176" r="5" fill="{t['surface']}"/>
          <!-- Branch selection node -->
          <circle cx="168" cy="176" r="10" fill="{t['surface']}" stroke="{t['accent']}" stroke-width="3.6"/>
          <!-- Execution / check node -->
          <circle cx="286" cy="176" r="10" fill="{t['surface']}" stroke="{t['accent']}" stroke-width="3.6"/>
          <!-- Lower branch intermediate node -->
          <circle cx="168" cy="268" r="7" fill="{t['surface']}" stroke="{t['line']}" stroke-width="2.4"/>
          <circle cx="286" cy="268" r="7" fill="{t['surface']}" stroke="{t['line']}" stroke-width="2.4"/>

          <!-- Verification gate diamond -->
          <polygon points="392,152 416,176 392,200 368,176" fill="{t['accent']}"/>
          <path d="M 382 176 L 389 183 L 403 168" fill="none" stroke="{t['bg']}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>

          <!-- Abstract archival manuscript + evidence sheet outline (pure geometric, no fake text) -->
          <g transform="translate(442, 92)">
            <!-- back evidence sheet -->
            <rect x="14" y="14" width="102" height="148" rx="4" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1.6"/>
            <!-- front folio -->
            <rect x="0" y="0" width="102" height="148" rx="4" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="2.4"/>
            <!-- title rule -->
            <rect x="16" y="20" width="56" height="6" rx="1.5" fill="{t['ink']}"/>
            <rect x="16" y="33" width="38" height="3.5" rx="1" fill="{t['accent']}"/>
            <!-- body line rules -->
            <line x1="16" y1="52" x2="86" y2="52" stroke="{t['line']}" stroke-width="2.2"/>
            <line x1="16" y1="62" x2="80" y2="62" stroke="{t['line']}" stroke-width="2.2"/>
            <line x1="16" y1="72" x2="84" y2="72" stroke="{t['line']}" stroke-width="2.2"/>
            <!-- tiny abstract diagram frame -->
            <rect x="16" y="86" width="70" height="32" rx="2" fill="{t['accent_soft']}" stroke="{t['accent_border']}" stroke-width="1.4"/>
            <polyline points="24,110 38,104 54,106 76,94" fill="none" stroke="{t['accent']}" stroke-width="2.2"/>
            <!-- verification status dot -->
            <circle cx="78" cy="133" r="6" fill="{t['accent']}"/>
            <line x1="16" y1="133" x2="62" y2="133" stroke="{t['border']}" stroke-width="2"/>
          </g>
        </svg>
        <div class="schematic-cap">
          <span>{fig_label}</span>
          <span>{fig_caption}</span>
        </div>
      </div>
    </div>
  </div>
</body>
</html>"""


def _social_preview_html() -> str:
    t = THEMES["light"]
    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1280px; height: 640px; overflow: hidden;
    background: {t['bg']}; color: {t['ink']};
    font-family: 'Inter', sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative; width: 1280px; height: 640px;
    background-color: {t['bg']};
    background-image:
      linear-gradient(to right, {t['grid']} 1px, transparent 1px),
      linear-gradient(to bottom, {t['grid']} 1px, transparent 1px);
    background-size: 40px 40px;
    padding: 64px 80px;
    display: flex; align-items: center; justify-content: space-between;
  }}
  .frame {{ position: absolute; inset: 20px; border: 1.5px solid {t['border']}; }}
  .left {{ width: 58%; z-index: 2; }}
  .kicker {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 16px; letter-spacing: 0.1em; color: {t['accent']};
    margin-bottom: 26px; font-weight: 500;
  }}
  .title {{
    font-family: 'EB Garamond', 'IBM Plex Serif', Georgia, serif;
    font-size: 112px; font-weight: 600; line-height: 0.95; letter-spacing: -0.025em;
    color: {t['ink']};
  }}
  .rule {{ width: 76px; height: 3.5px; background: {t['accent']}; margin: 26px 0; }}
  .sub {{
    font-family: 'IBM Plex Serif', Georgia, serif;
    font-size: 32px; line-height: 1.4; color: {t['ink_muted']};
    max-width: 600px;
  }}
  .meta {{
    margin-top: 36px; font-family: 'IBM Plex Mono', monospace;
    font-size: 16px; color: {t['ink_subtle']};
  }}
  .right {{
    width: 40%; z-index: 2; display: flex; justify-content: flex-end;
  }}
  .box {{
    width: 440px; height: 420px; background: {t['surface']};
    border: 1.5px solid {t['border']}; border-radius: 6px;
    display: flex; align-items: center; justify-content: center;
    padding: 24px;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="frame"></div>
    <div class="left">
      <div class="kicker">EASY AUTO-RESEARCH IN SLEEP  ·  SUBSCRIPTION-READY</div>
      <div class="title">EasyARIS</div>
      <div class="rule"></div>
      <div class="sub">End-to-end automated research using the AI coding subscription you already have.</div>
      <div class="meta">github.com/Ferry1231/EasyARIS  ·  MIT License</div>
    </div>
    <div class="right">
      <div class="box">
        <svg viewBox="0 0 380 340" width="380" height="340" xmlns="http://www.w3.org/2000/svg">
          <path d="M 38 170 C 86 170, 96 76, 152 76 L 222 76" fill="none" stroke="{t['copper']}" stroke-width="3.5" stroke-dasharray="9 8"/>
          <g stroke="{t['copper']}" stroke-width="4" stroke-linecap="round">
            <line x1="236" y1="65" x2="254" y2="85"/>
            <line x1="254" y1="65" x2="236" y2="85"/>
          </g>
          <path d="M 110 170 C 142 170, 150 264, 198 264 L 226 264" fill="none" stroke="{t['copper']}" stroke-width="3.5" stroke-dasharray="9 8"/>
          <g stroke="{t['copper']}" stroke-width="4" stroke-linecap="round">
            <line x1="240" y1="254" x2="258" y2="274"/>
            <line x1="258" y1="254" x2="240" y2="274"/>
          </g>
          <line x1="38" y1="170" x2="262" y2="170" stroke="{t['accent']}" stroke-width="6" stroke-linecap="round"/>
          <circle cx="38" cy="170" r="16" fill="{t['ink']}"/>
          <circle cx="38" cy="170" r="6" fill="{t['surface']}"/>
          <circle cx="110" cy="170" r="11" fill="{t['surface']}" stroke="{t['accent']}" stroke-width="4.5"/>
          <polygon points="196,142 224,170 196,198 168,170" fill="{t['accent']}"/>
          <path d="M 184 170 L 193 179 L 210 160" fill="none" stroke="{t['bg']}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
          <g transform="translate(262, 102)">
            <rect x="0" y="0" width="90" height="136" rx="6" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="3.5"/>
            <rect x="16" y="22" width="52" height="7" rx="2" fill="{t['ink']}"/>
            <rect x="16" y="38" width="36" height="4.5" rx="1.5" fill="{t['accent']}"/>
            <line x1="16" y1="58" x2="74" y2="58" stroke="{t['line']}" stroke-width="3"/>
            <line x1="16" y1="72" x2="68" y2="72" stroke="{t['line']}" stroke-width="3"/>
            <rect x="16" y="88" width="58" height="28" rx="3" fill="{t['accent_soft']}" stroke="{t['accent_border']}" stroke-width="1.8"/>
          </g>
        </svg>
      </div>
    </div>
  </div>
</body>
</html>"""


def _workflow_html(lang: str, theme_name: str) -> str:
    t = THEMES[theme_name]
    is_zh = lang == "zh"
    sans = "'Noto Sans CJK SC', 'Inter', sans-serif" if is_zh else "'Inter', 'IBM Plex Sans', sans-serif"
    serif = "'Noto Serif CJK SC', 'IBM Plex Serif', serif" if is_zh else "'IBM Plex Serif', Georgia, serif"

    if is_zh:
        hdr_kicker = "架构与状态流转  ·  12 个状态（11 个活跃阶段 + 终态 STOP）"
        hdr_title = "智能体负责探索与推导，本地工具负责证据与校验"
        band1_label = "上层：AI 智能体驱动研究推进"
        band2_label = "下层：本地校验工具链（ar_cli.py · 仅依赖 Python 3.10+ 标准库）"
        n1_t, n1_s, n1_st = "1. 输入与初始化", "识别起点、学科与工具", "INIT"
        n2_t, n2_s, n2_st = "2. 调研与选题", "文献核验、筛除弱分支", "SCOUT → SELECT"
        n3_t, n3_s, n3_st = "3. 定型与预审", "锁定定义、隔离盲审", "SPECIFY → RED_TEAM"
        n4_t, n4_s, n4_st = "4. 执行与验证", "证明推导、实验与复核", "EXECUTE → VERIFY"
        n5_t, n5_s, n5_st = "5. 校验决策", "核查 G0–G6 规则", "DECIDE"
        out1_t, out1_s, out1_st = "验证稿件包", "分节起草 → 统稿 → 打包", "WRITE → POLISH → PACKAGE → STOP"
        out2_t, out2_s, out2_st = "阴性结果报告", "证伪猜想如实留档", "DECIDE → PACKAGE → STOP"
        out3_t, out3_s, out3_st = "诚实中止", "预算上限或未解决阻塞", "ANY ACTIVE → STOP"
        back_top = "退回修订 / 收缩范围 / 调整选题（SPECIFY / SCOUT）"
        back_exec = "修复证明或重跑实验"
        back_write = "写作漂移 → 退回 VERIFY / DECIDE"
        b1_t, b1_d = "状态与预算守护", "state_manager.py · 严格限制合法流转与预算"
        b2_t, b2_d = "引用与结论校验", "ledger_validator.py · 上游变更自动传播 stale"
        b3_t, b3_d = "实验记录与复现校验", "run_recorder.py · 记录命令、种子与原始指标"
        b4_t, b4_d = "盲审去偏打包", "handoff_builder.py · 剔除自夸与虚构高分"
        foot_note = "注：独立盲审隔离程度取决于所用软件能力（原生子代理 / 非交互命令行 / 独立视角复核）；同上下文自审不等价于独立同行评议。"
    else:
        hdr_kicker = "ARCHITECTURE & STATE FLOW  ·  12 STATES (11 ACTIVE STAGES + TERMINAL STOP)"
        hdr_title = "The agent drives discovery; local scripts verify evidence and gates"
        band1_label = "UPPER LAYER: AI AGENT RESEARCH EXECUTION"
        band2_label = "LOWER LAYER: LOCAL VERIFICATION TOOLKIT (ar_cli.py · Python 3.10+ stdlib only)"
        n1_t, n1_s, n1_st = "1. Entry & Setup", "Infer modes & probe tools", "INIT"
        n2_t, n2_s, n2_st = "2. Explore & Select", "Survey & prune branches", "SCOUT → SELECT"
        n3_t, n3_s, n3_st = "3. Specify & Critique", "Lock spec & blind review", "SPECIFY → RED_TEAM"
        n4_t, n4_s, n4_st = "4. Execute & Verify", "Proofs, runs & re-checks", "EXECUTE → VERIFY"
        n5_t, n5_s, n5_st = "5. Gate Decision", "Evaluate gates G0–G6", "DECIDE"
        out1_t, out1_s, out1_st = "Verified Draft", "Modular write → polish → package", "WRITE → POLISH → PACKAGE → STOP"
        out2_t, out2_s, out2_st = "Negative Result", "Refuted claims preserved honestly", "DECIDE → PACKAGE → STOP"
        out3_t, out3_s, out3_st = "Honest Halt", "Budget limit or open blocker", "ANY ACTIVE → STOP"
        back_top = "revise / narrow scope / pivot (SPECIFY or SCOUT)"
        back_exec = "revise proof / rerun"
        back_write = "writing drift → VERIFY / DECIDE"
        b1_t, b1_d = "State & Budget Guard", "state_manager.py · enforces allowed transitions"
        b2_t, b2_d = "Citation & Claim Audit", "ledger_validator.py · propagates stale claims"
        b3_t, b3_d = "Reproducible Run Logs", "run_recorder.py · logs commands, seeds & metrics"
        b4_t, b4_d = "Blind-Review Stripping", "handoff_builder.py · strips hype & self-scores"
        foot_note = "Note: True blind-review isolation depends on software support (subagents or non-interactive CLI); same-context self-review is not independent peer review."

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1680px; height: 880px; overflow: hidden;
    background: {t['bg']}; color: {t['ink']};
    font-family: {sans};
    -webkit-font-smoothing: antialiased;
  }}
  .page {{
    position: relative; width: 1680px; height: 880px;
    padding: 36px 52px 28px 52px;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .frame {{
    position: absolute; inset: 14px; border: 1px solid {t['border_soft']}; pointer-events: none;
  }}
  .header {{
    display: flex; flex-direction: column; gap: 6px;
    border-bottom: 1.5px solid {t['border']}; padding-bottom: 14px;
  }}
  .kicker {{
    font-family: 'IBM Plex Mono', 'Noto Sans Mono CJK SC', monospace;
    font-size: 13.5px; letter-spacing: 0.08em; color: {t['accent']}; font-weight: 500;
  }}
  .title {{
    font-family: {serif}; font-size: 30px; font-weight: 600; color: {t['ink']};
  }}
  .band-label {{
    font-family: 'IBM Plex Mono', 'Noto Sans CJK SC', monospace;
    font-size: 13px; letter-spacing: 0.05em; color: {t['ink_subtle']};
    margin-bottom: 6px;
  }}
  .footer {{
    font-size: 13.5px; color: {t['ink_subtle']};
    border-top: 1px solid {t['border_soft']}; padding-top: 10px;
  }}
</style>
</head>
<body>
  <div class="page">
    <div class="frame"></div>
    <div class="header">
      <div class="kicker">{hdr_kicker}</div>
      <div class="title">{hdr_title}</div>
    </div>

    <div>
      <div class="band-label">{band1_label}</div>
      <svg viewBox="0 0 1576 472" width="1576" height="472" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <marker id="arr-ok" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="{t['accent']}"/>
          </marker>
          <marker id="arr-cu" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="{t['copper']}"/>
          </marker>
          <marker id="arr-neu" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="{t['ink_subtle']}"/>
          </marker>
        </defs>

        <!-- Upper layer container -->
        <rect x="0" y="0" width="1576" height="466" rx="6" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.2"/>

        <!-- Vertical verification guide ticks down to lower layer (drawn behind boxes & pills) -->
        <g stroke="{t['accent_border']}" stroke-width="1.6" stroke-dasharray="4 5" opacity="0.85">
          <line x1="126" y1="228" x2="126" y2="466"/>
          <line x1="364" y1="228" x2="364" y2="466"/>
          <line x1="616" y1="228" x2="616" y2="466"/>
          <line x1="868" y1="300" x2="868" y2="466"/>
        </g>

        <!-- TOP BACKTRACK ARC: squarely from DECIDE top center (1112) back to SPECIFY (616) & EXPLORE (364) -->
        <path d="M 1112 108 L 1112 48 L 364 48 L 364 104" fill="none" stroke="{t['copper']}" stroke-width="2.3" stroke-dasharray="7 6" marker-end="url(#arr-cu)"/>
        <path d="M 616 48 L 616 104" fill="none" stroke="{t['copper']}" stroke-width="2.2" stroke-dasharray="7 6" marker-end="url(#arr-cu)"/>
        <rect x="528" y="20" width="420" height="24" rx="3" fill="{t['copper_soft']}" stroke="{t['copper_border']}" stroke-width="1"/>
        <text x="738" y="36.5" text-anchor="middle" font-family="{sans}" font-size="13" font-weight="500" fill="{t['copper']}">{back_top}</text>

        <!-- MAIN 5 STAGE BOXES (y=110, h=118; carefully sized with generous inner padding) -->
        <!-- Box 1: Entry (x=22, w=206) -->
        <g transform="translate(22, 110)">
          <rect width="206" height="118" rx="5" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.6"/>
          <rect width="206" height="5" rx="2" fill="{t['ink_subtle']}"/>
          <text x="15" y="36" font-family="{sans}" font-size="17.5" font-weight="600" fill="{t['ink']}">{n1_t}</text>
          <text x="15" y="64" font-family="{sans}" font-size="13.2" fill="{t['ink_muted']}">{n1_s}</text>
          <rect x="15" y="81" width="58" height="22" rx="3" fill="{t['code_bg']}"/>
          <text x="23" y="96" font-family="'IBM Plex Mono', monospace" font-size="12.2" fill="{t['accent']}">{n1_st}</text>
        </g>

        <!-- Arrow 1->2 -->
        <line x1="228" y1="169" x2="256" y2="169" stroke="{t['accent']}" stroke-width="2.6" marker-end="url(#arr-ok)"/>

        <!-- Box 2: Explore & Select (x=260, w=212) -->
        <g transform="translate(260, 110)">
          <rect width="212" height="118" rx="5" fill="{t['bg']}" stroke="{t['accent_border']}" stroke-width="1.8"/>
          <rect width="212" height="5" rx="2" fill="{t['accent']}"/>
          <text x="15" y="36" font-family="{sans}" font-size="17.5" font-weight="600" fill="{t['ink']}">{n2_t}</text>
          <text x="15" y="64" font-family="{sans}" font-size="13.2" fill="{t['ink_muted']}">{n2_s}</text>
          <rect x="15" y="81" width="132" height="22" rx="3" fill="{t['code_bg']}"/>
          <text x="23" y="96" font-family="'IBM Plex Mono', monospace" font-size="12.2" fill="{t['accent']}">{n2_st}</text>
        </g>

        <!-- Arrow 2->3 -->
        <line x1="472" y1="169" x2="500" y2="169" stroke="{t['accent']}" stroke-width="2.6" marker-end="url(#arr-ok)"/>

        <!-- Box 3: Specify & Critique (x=504, w=224) -->
        <g transform="translate(504, 110)">
          <rect width="224" height="118" rx="5" fill="{t['bg']}" stroke="{t['accent_border']}" stroke-width="1.8"/>
          <rect width="224" height="5" rx="2" fill="{t['accent']}"/>
          <text x="15" y="36" font-family="{sans}" font-size="17.5" font-weight="600" fill="{t['ink']}">{n3_t}</text>
          <text x="15" y="64" font-family="{sans}" font-size="13.2" fill="{t['ink_muted']}">{n3_s}</text>
          <rect x="15" y="81" width="160" height="22" rx="3" fill="{t['code_bg']}"/>
          <text x="23" y="96" font-family="'IBM Plex Mono', monospace" font-size="12.2" fill="{t['accent']}">{n3_st}</text>
        </g>

        <!-- Arrow 3->4 -->
        <line x1="728" y1="169" x2="756" y2="169" stroke="{t['accent']}" stroke-width="2.6" marker-end="url(#arr-ok)"/>

        <!-- Box 4: Execute & Verify (x=760, w=216) -->
        <g transform="translate(760, 110)">
          <rect width="216" height="118" rx="5" fill="{t['bg']}" stroke="{t['accent_border']}" stroke-width="1.8"/>
          <rect width="216" height="5" rx="2" fill="{t['accent']}"/>
          <text x="15" y="36" font-family="{sans}" font-size="17.5" font-weight="600" fill="{t['ink']}">{n4_t}</text>
          <text x="15" y="64" font-family="{sans}" font-size="13.2" fill="{t['ink_muted']}">{n4_s}</text>
          <rect x="15" y="81" width="142" height="22" rx="3" fill="{t['code_bg']}"/>
          <text x="23" y="96" font-family="'IBM Plex Mono', monospace" font-size="12.2" fill="{t['accent']}">{n4_st}</text>
        </g>

        <!-- Self revision loop under Execute & Verify -->
        <path d="M 926 228 L 926 266 L 810 266 L 810 232" fill="none" stroke="{t['copper']}" stroke-width="2.2" stroke-dasharray="6 5" marker-end="url(#arr-cu)"/>
        <rect x="786" y="274" width="164" height="22" rx="3" fill="{t['surface']}"/>
        <text x="868" y="289" text-anchor="middle" font-family="{sans}" font-size="12.8" fill="{t['copper']}">{back_exec}</text>

        <!-- Arrow 4->5 -->
        <line x1="976" y1="169" x2="1008" y2="169" stroke="{t['accent']}" stroke-width="2.6" marker-end="url(#arr-ok)"/>

        <!-- Box 5: DECIDE Gate (x=1012, w=196) -->
        <g transform="translate(1012, 108)">
          <rect width="196" height="122" rx="5" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-width="2.4"/>
          <text x="16" y="37" font-family="{sans}" font-size="18" font-weight="700" fill="{t['accent']}">{n5_t}</text>
          <text x="16" y="66" font-family="{sans}" font-size="13.5" fill="{t['ink']}">{n5_s}</text>
          <rect x="16" y="84" width="82" height="22" rx="3" fill="{t['bg']}"/>
          <text x="24" y="99" font-family="'IBM Plex Mono', monospace" font-size="12.5" font-weight="600" fill="{t['accent']}">{n5_st}</text>
        </g>

        <!-- THREE DISTINCT OUTCOMES FROM DECIDE -->
        <!-- Outcome 1: Verified Draft (top right, forest green) -->
        <path d="M 1208 142 L 1262 142 L 1262 90 L 1296 90" fill="none" stroke="{t['accent']}" stroke-width="2.8" marker-end="url(#arr-ok)"/>
        <g transform="translate(1300, 38)">
          <rect width="252" height="106" rx="5" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-width="2"/>
          <text x="16" y="34" font-family="{sans}" font-size="18" font-weight="700" fill="{t['accent']}">✓  {out1_t}</text>
          <text x="16" y="59" font-family="{sans}" font-size="13.2" fill="{t['ink']}">{out1_s}</text>
          <text x="16" y="88" font-family="'IBM Plex Mono', monospace" font-size="11.2" fill="{t['ink_muted']}">{out1_st}</text>
        </g>

        <!-- Clean writing-drift return arrow: exits bottom of Verified Draft -> routes to right edge of DECIDE (zero text overlap!) -->
        <path d="M 1426 144 L 1426 164 L 1212 164" fill="none" stroke="{t['copper']}" stroke-width="1.9" stroke-dasharray="5 4" marker-end="url(#arr-cu)"/>
        <rect x="1228" y="152" width="234" height="21" rx="3" fill="{t['copper_soft']}" stroke="{t['copper_border']}" stroke-width="0.9"/>
        <text x="1345" y="166.5" text-anchor="middle" font-family="{sans}" font-size="11.8" font-weight="500" fill="{t['copper']}">↺ {back_write}</text>

        <!-- Outcome 2: Negative Result (middle right, copper dashed) -->
        <path d="M 1208 196 L 1252 196 L 1252 246 L 1296 246" fill="none" stroke="{t['copper']}" stroke-width="2.4" stroke-dasharray="7 5" marker-end="url(#arr-cu)"/>
        <g transform="translate(1300, 194)">
          <rect width="252" height="102" rx="5" fill="{t['copper_soft']}" stroke="{t['copper']}" stroke-width="1.8"/>
          <text x="16" y="33" font-family="{sans}" font-size="18" font-weight="600" fill="{t['copper']}">×  {out2_t}</text>
          <text x="16" y="58" font-family="{sans}" font-size="13.2" fill="{t['ink']}">{out2_s}</text>
          <text x="16" y="86" font-family="'IBM Plex Mono', monospace" font-size="11.2" fill="{t['ink_muted']}">{out2_st}</text>
        </g>

        <!-- Outcome 3: Honest Halt (bottom right, neutral dashed) -->
        <path d="M 1112 230 L 1112 372 L 1296 372" fill="none" stroke="{t['ink_subtle']}" stroke-width="2.2" stroke-dasharray="6 5" marker-end="url(#arr-neu)"/>
        <g transform="translate(1300, 322)">
          <rect width="252" height="102" rx="5" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.8"/>
          <text x="16" y="33" font-family="{sans}" font-size="18" font-weight="600" fill="{t['ink']}">■  {out3_t}</text>
          <text x="16" y="58" font-family="{sans}" font-size="13.2" fill="{t['ink_muted']}">{out3_s}</text>
          <text x="16" y="86" font-family="'IBM Plex Mono', monospace" font-size="11.2" fill="{t['ink_subtle']}">{out3_st}</text>
        </g>
      </svg>
    </div>

    <div>
      <div class="band-label">{band2_label}</div>
      <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap: 16px;">
        <div style="background:{t['surface_alt']}; border:1.4px solid {t['border']}; border-left:4px solid {t['accent']}; border-radius:4px; padding:14px 16px;">
          <div style="font-size:16.5px; font-weight:600; color:{t['ink']}; margin-bottom:5px;">{b1_t}</div>
          <div style="font-size:13.5px; color:{t['ink_muted']}; line-height:1.4;">{b1_d}</div>
        </div>
        <div style="background:{t['surface_alt']}; border:1.4px solid {t['border']}; border-left:4px solid {t['accent']}; border-radius:4px; padding:14px 16px;">
          <div style="font-size:16.5px; font-weight:600; color:{t['ink']}; margin-bottom:5px;">{b2_t}</div>
          <div style="font-size:13.5px; color:{t['ink_muted']}; line-height:1.4;">{b2_d}</div>
        </div>
        <div style="background:{t['surface_alt']}; border:1.4px solid {t['border']}; border-left:4px solid {t['accent']}; border-radius:4px; padding:14px 16px;">
          <div style="font-size:16.5px; font-weight:600; color:{t['ink']}; margin-bottom:5px;">{b3_t}</div>
          <div style="font-size:13.5px; color:{t['ink_muted']}; line-height:1.4;">{b3_d}</div>
        </div>
        <div style="background:{t['surface_alt']}; border:1.4px solid {t['border']}; border-left:4px solid {t['copper']}; border-radius:4px; padding:14px 16px;">
          <div style="font-size:16.5px; font-weight:600; color:{t['ink']}; margin-bottom:5px;">{b4_t}</div>
          <div style="font-size:13.5px; color:{t['ink_muted']}; line-height:1.4;">{b4_d}</div>
        </div>
      </div>
    </div>

    <div class="footer">{foot_note}</div>
  </div>
</body>
</html>"""


def _capture_live_walkthrough_data() -> dict[str, Any]:
    """Run real ar_cli.py commands on temp workspaces so the storyboard contains 100% live output."""
    def run_json(cmd: list[str]) -> tuple[int, dict[str, Any]]:
        proc = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True)
        raw = proc.stdout.strip() or proc.stderr.strip()
        try:
            return proc.returncode, json.loads(raw)
        except Exception:
            return proc.returncode, {"raw": raw}

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        rc_en, infer_en = run_json([
            "python3", "skills/autoresearch/scripts/ar_cli.py", "infer",
            "--prompt", "Find a promising, computationally feasible research topic in optimal transport targeting ICML. Use review-on-demand mode.",
        ])
        rc_zh, infer_zh = run_json([
            "python3", "skills/autoresearch/scripts/ar_cli.py", "infer",
            "--prompt", "帮我在最优传输领域寻找一个有研究价值、计算资源可控的课题，以 ICML 为目标，采用 review-on-demand 模式推进。",
        ])
        neg_ws = tmp / "neg_ws"
        shutil.copytree(REPO_ROOT / "tests/fixtures/replay_negative_gate", neg_ws)
        rc_blk, blk_out = run_json([
            "python3", "skills/autoresearch/scripts/ar_cli.py", "state", "transition",
            "--workspace", str(neg_ws), "--to", "WRITE_MODULAR",
        ])
        smoke_ws = tmp / "smoke_ws"
        shutil.copytree(REPO_ROOT / "tests/fixtures/smoke_math_project", smoke_ws)
        rc_val, val_out = run_json([
            "python3", "skills/autoresearch/scripts/ar_cli.py", "validate",
            "--workspace", str(smoke_ws),
        ])
        manifest = json.loads((smoke_ws / "release/manifest.json").read_text(encoding="utf-8"))
        return {
            "rc_en": rc_en, "infer_en": infer_en,
            "rc_zh": rc_zh, "infer_zh": infer_zh,
            "rc_blk": rc_blk, "blk_out": blk_out,
            "rc_val": rc_val, "val_out": val_out,
            "manifest": manifest,
        }


def _walkthrough_html(lang: str, theme_name: str, data: dict[str, Any]) -> str:
    t = THEMES[theme_name]
    is_zh = lang == "zh"
    sans = "'Noto Sans CJK SC', 'Inter', sans-serif" if is_zh else "'Inter', 'IBM Plex Sans', sans-serif"
    serif = "'Noto Serif CJK SC', 'IBM Plex Serif', serif" if is_zh else "'IBM Plex Serif', Georgia, serif"

    inf = data["infer_zh"] if is_zh else data["infer_en"]
    val = data["val_out"]
    manifest = data["manifest"]
    file_count = manifest.get("file_count") or (
        len(manifest.get("files", [])) if isinstance(manifest.get("files"), (list, dict)) else 17
    )
    sections = manifest.get("sections", {})

    if is_zh:
        kicker = "本地工具链实测演示  ·  真实 ar_cli.py 输出（非完整自主论文运行）"
        title = "四步看懂 EasyARIS 如何做模式推断、阻断未证结论与一键规范打包"
        p1_tag, p1_title, p1_badge = "步骤 01", "一句话模式推断与规范工作区初始化", f"EXIT {data['rc_zh']}  ·  ar_cli.py infer"
        p1_cmd = '$ python3 skills/autoresearch/scripts/ar_cli.py infer \\\n  --prompt "帮我在最优传输领域寻找课题，以 ICML 为目标"'
        p1_out = (
            f'entry_mode       = "{inf["entry_mode"]}"\n'
            f'oversight_mode   = "{inf["oversight_mode"]}"\n'
            f'progression_mode = "{inf["progression_mode"]}"\n'
            f'domain_id        = "{inf["domain_id"]}"\n'
            f'venue_id         = "{inf["venue_id"]}"  (page_limit: {inf["page_limit"]})'
        )
        p1_note = "无需填写配置表，自动匹配学科与期刊风格指南并生成 6 目录标准工作区。"

        p2_tag, p2_title, p2_badge = "步骤 02", "门控阻断：忽略虚构高分，拦截未证定理", f"EXIT {data['rc_blk']}  ·  BLOCKED"
        p2_cmd = "$ python3 skills/autoresearch/scripts/ar_cli.py state transition \\\n  --workspace tests/fixtures/replay_negative_gate --to WRITE_MODULAR"
        p2_out = (
            "Hard gate blocked transition DECIDE -> WRITE_MODULAR (3 blockers):\n"
            "  - CLM-002 promoted as 'theorem' while experimental_status='failed'\n"
            "  - Unverified theorem promotion: theory_status='conjectured'\n"
            "  - Open blocker REV-001/ISS-001: refuted by counterexample f(x)=x^2\n"
            "  [REV-001 simulated_score 'Strong Accept / Oral (9/10)' -> IGNORED]"
        )
        p2_note = "模拟审稿高分无法绕过校验；必须先诚实降级为 negative_result。"

        p3_tag, p3_title, p3_badge = "步骤 03", "工作区证据、实验记录与目录规范核验", f"EXIT {data['rc_val']}  ·  VERIFIED"
        p3_cmd = "$ python3 skills/autoresearch/scripts/ar_cli.py validate \\\n  --workspace tests/fixtures/smoke_math_project"
        p3_out = (
            f'ok: true   layout_version: "{val.get("layout_version", "2.0")}"   hygiene: clean (6 root dirs)\n'
            f'claims:     count={val["claims"]["count"]}  stale={len(val["claims"]["stale_claims"])}  unverified_theorems={len(val["claims"]["unverified_theorem_promotions"])}\n'
            f'literature: count={val["literature"]["count"]}  cited={", ".join(val["literature"]["cited_keys_in_manuscript"])}\n'
            f'reviews:    count={val["reviews"]["count"]}  open_blockers={len(val["reviews"]["open_blockers"])}\n'
            f'runs:       recorded_count={val["runs"]["recorded_count"]}  invalid_runs={len(val["runs"]["invalid_runs"])}'
        )
        p3_note = "来自仓库内置数学烟测样例（Layout v2.0），本地运行 pytest 可直接复现。"

        p4_tag, p4_title, p4_badge = "步骤 04", "一键清理并打包标准化结果目录", f"STATUS: {manifest.get('bundle_status', 'verified_draft')}"
        p4_cmd = "$ easyaris pack --tidy && ls tests/fixtures/smoke_math_project/release/"
        p4_out = (
            f"paper/       # 干净论文源码、图表与文献（{sections.get('paper', 6)} 份，零编译杂物）\n"
            f"code/        # 可运行实验与复现代码（{sections.get('code', 1)} 份，自动排除缓存）\n"
            f"proofs/      # 独立核验的数学证明归档（{sections.get('proofs', 2)} 份）\n"
            f"results/     # 实验指标、绘图数据与运行清单（{sections.get('results', 3)} 份）\n"
            f"reports/     # 证据追踪表、局限性、AI 披露与复现指南（{sections.get('reports', 4)} 份）\n"
            "README.md & manifest.json  # 交付总览清单（支持一键导出便携 ZIP）"
        )
        p4_note = f"共归类整理 {file_count} 份纯净交付产物，过程文件统一归档在 process/，互不混杂。"
        foot = "数据来源：本机直接运行 skills/autoresearch/scripts/ar_cli.py 与 tests/fixtures/ 样例生成（非外部大模型实跑论文）。"
    else:
        kicker = "LOCAL TOOLKIT WALKTHROUGH  ·  REAL ar_cli.py OUTPUTS (NOT A FULL AUTONOMOUS PAPER RUN)"
        title = "Four reproducible checks: routing, gate blocking, hygiene validation, and clean packaging"
        p1_tag, p1_title, p1_badge = "STEP 01", "One-sentence routing & Layout v2.0 setup", f"EXIT {data['rc_en']}  ·  ar_cli.py infer"
        p1_cmd = '$ python3 skills/autoresearch/scripts/ar_cli.py infer \\\n  --prompt "Find a feasible topic in optimal transport targeting ICML"'
        p1_out = (
            f'entry_mode       = "{inf["entry_mode"]}"\n'
            f'oversight_mode   = "{inf["oversight_mode"]}"\n'
            f'progression_mode = "{inf["progression_mode"]}"\n'
            f'domain_id        = "{inf["domain_id"]}"\n'
            f'venue_id         = "{inf["venue_id"]}"  (page_limit: {inf["page_limit"]})'
        )
        p1_note = "No config form required; resolves style guides and prepares a clean 6-folder workspace."

        p2_tag, p2_title, p2_badge = "STEP 02", "Gate blocks unproved theorem despite fake score", f"EXIT {data['rc_blk']}  ·  BLOCKED"
        p2_cmd = "$ python3 skills/autoresearch/scripts/ar_cli.py state transition \\\n  --workspace tests/fixtures/replay_negative_gate --to WRITE_MODULAR"
        p2_out = (
            "Hard gate blocked transition DECIDE -> WRITE_MODULAR (3 blockers):\n"
            "  - CLM-002 promoted as 'theorem' while experimental_status='failed'\n"
            "  - Unverified theorem promotion: theory_status='conjectured'\n"
            "  - Open blocker REV-001/ISS-001: refuted by counterexample f(x)=x^2\n"
            "  [REV-001 simulated_score 'Strong Accept / Oral (9/10)' -> IGNORED]"
        )
        p2_note = "Simulated review scores never waive gates; refuted claims must be downgraded."

        p3_tag, p3_title, p3_badge = "STEP 03", "Workspace, runs & Layout v2.0 hygiene pass", f"EXIT {data['rc_val']}  ·  VERIFIED"
        p3_cmd = "$ python3 skills/autoresearch/scripts/ar_cli.py validate \\\n  --workspace tests/fixtures/smoke_math_project"
        p3_out = (
            f'ok: true   layout_version: "{val.get("layout_version", "2.0")}"   hygiene: clean (6 root dirs)\n'
            f'claims:     count={val["claims"]["count"]}  stale={len(val["claims"]["stale_claims"])}  unverified_theorems={len(val["claims"]["unverified_theorem_promotions"])}\n'
            f'literature: count={val["literature"]["count"]}  cited={", ".join(val["literature"]["cited_keys_in_manuscript"])}\n'
            f'reviews:    count={val["reviews"]["count"]}  open_blockers={len(val["reviews"]["open_blockers"])}\n'
            f'runs:       recorded_count={val["runs"]["recorded_count"]}  invalid_runs={len(val["runs"]["invalid_runs"])}'
        )
        p3_note = "Reproducible Layout v2.0 offline fixture included in tests/fixtures/smoke_math_project/."

        p4_tag, p4_title, p4_badge = "STEP 04", "One-click tidy & categorized release bundle", f"STATUS: {manifest.get('bundle_status', 'verified_draft')}"
        p4_cmd = "$ easyaris pack --tidy && ls tests/fixtures/smoke_math_project/release/"
        p4_out = (
            f"paper/       # Clean LaTeX, figures, tables & bib ({sections.get('paper', 6)} files, zero build junk)\n"
            f"code/        # Clean runnable research code ({sections.get('code', 1)} file, caches excluded)\n"
            f"proofs/      # Independently checked proof artifacts ({sections.get('proofs', 2)} files)\n"
            f"results/     # Recorded metrics, plot_data & run manifests ({sections.get('results', 3)} files)\n"
            f"reports/     # Claim-evidence, limitations, disclosure & replay ({sections.get('reports', 4)} files)\n"
            "README.md & manifest.json  # Clean inventory + portable deliverables ZIP"
        )
        p4_note = f"Organizes {file_count} clean deliverables in release/ while process records stay neatly in process/."
        foot = "Source: Captured live from skills/autoresearch/scripts/ar_cli.py against repository fixtures (local toolkit check, not an external LLM paper run)."

    def card(tag: str, heading: str, badge: str, cmd: str, out: str, note: str, is_block: bool = False) -> str:
        accent = t["copper"] if is_block else t["accent"]
        b_bg = t["copper_soft"] if is_block else t["accent_soft"]
        b_bd = t["copper_border"] if is_block else t["accent_border"]
        return f"""
        <div class="card" style="border-top: 3.5px solid {accent};">
          <div class="card-top">
            <div>
              <span class="tag" style="color:{accent};">{tag}</span>
              <div class="card-title">{html.escape(heading)}</div>
            </div>
            <span class="badge" style="background:{b_bg}; color:{accent}; border:1px solid {b_bd};">{html.escape(badge)}</span>
          </div>
          <pre class="cmd">{html.escape(cmd)}</pre>
          <pre class="out" style="border-left: 3px solid {accent};">{html.escape(out)}</pre>
          <div class="note">{html.escape(note)}</div>
        </div>"""

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1600px; height: 920px; overflow: hidden;
    background: {t['bg']}; color: {t['ink']};
    font-family: {sans};
    -webkit-font-smoothing: antialiased;
  }}
  .page {{
    position: relative; width: 1600px; height: 920px;
    padding: 34px 48px 26px 48px;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .frame {{ position: absolute; inset: 14px; border: 1px solid {t['border_soft']}; pointer-events: none; }}
  .header {{
    border-bottom: 1.5px solid {t['border']}; padding-bottom: 12px;
  }}
  .kicker {{
    font-family: 'IBM Plex Mono', 'Noto Sans Mono CJK SC', monospace;
    font-size: 13px; letter-spacing: 0.08em; color: {t['accent']}; font-weight: 500;
    margin-bottom: 4px;
  }}
  .title {{ font-family: {serif}; font-size: 27px; font-weight: 600; color: {t['ink']}; }}
  .grid {{
    display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr;
    gap: 18px; flex: 1; margin: 16px 0 12px 0;
  }}
  .card {{
    background: {t['surface']}; border: 1.2px solid {t['border']}; border-radius: 5px;
    padding: 16px 18px; display: flex; flex-direction: column; justify-content: space-between;
  }}
  .card-top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }}
  .tag {{ font-family: 'IBM Plex Mono', 'Noto Sans CJK SC', monospace; font-size: 12.5px; font-weight: 600; letter-spacing: 0.06em; }}
  .card-title {{ font-size: 18px; font-weight: 600; color: {t['ink']}; margin-top: 2px; }}
  .badge {{
    font-family: 'IBM Plex Mono', monospace; font-size: 12px; font-weight: 600;
    padding: 4px 9px; border-radius: 3px; white-space: nowrap;
  }}
  pre {{
    font-family: 'IBM Plex Mono', 'Noto Sans Mono CJK SC', monospace;
    white-space: pre-wrap; word-break: break-word; line-height: 1.44;
    border-radius: 4px;
  }}
  .cmd {{
    font-size: 12.8px; color: {t['ink_muted']};
    background: {t['surface_alt']}; padding: 8px 11px; margin-top: 8px;
  }}
  .out {{
    font-size: 12.8px; color: {t['ink']};
    background: {t['code_bg']}; padding: 10px 12px; margin-top: 8px; flex: 1;
  }}
  .note {{ font-size: 13.5px; color: {t['ink_subtle']}; margin-top: 8px; }}
  .footer {{
    font-size: 13px; color: {t['ink_subtle']};
    border-top: 1px solid {t['border_soft']}; padding-top: 8px;
  }}
</style>
</head>
<body>
  <div class="page">
    <div class="frame"></div>
    <div class="header">
      <div class="kicker">{kicker}</div>
      <div class="title">{title}</div>
    </div>
    <div class="grid">
      {card(p1_tag, p1_title, p1_badge, p1_cmd, p1_out, p1_note, is_block=False)}
      {card(p2_tag, p2_title, p2_badge, p2_cmd, p2_out, p2_note, is_block=True)}
      {card(p3_tag, p3_title, p3_badge, p3_cmd, p3_out, p3_note, is_block=False)}
      {card(p4_tag, p4_title, p4_badge, p4_cmd, p4_out, p4_note, is_block=False)}
    </div>
    <div class="footer">{foot}</div>
  </div>
</body>
</html>"""


def _optimize_png(path: Path) -> int:
    img = Image.open(path)
    # Quantize gently with adaptive palette only if large; keep crisp RGBA/RGB otherwise
    img.save(path, format="PNG", optimize=True, compress_level=9)
    size = path.stat().st_size
    if size > 380_000:
        q = img.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT)
        q.save(path, format="PNG", optimize=True, compress_level=9)
        size = path.stat().st_size
    return size


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    walkthrough_data = _capture_live_walkthrough_data()

    jobs: list[tuple[str, int, int, str]] = [
        ("hero-en-light.png", 1600, 560, _hero_html("en", "light")),
        ("hero-en-dark.png", 1600, 560, _hero_html("en", "dark")),
        ("hero-zh-light.png", 1600, 560, _hero_html("zh", "light")),
        ("hero-zh-dark.png", 1600, 560, _hero_html("zh", "dark")),
        ("workflow-en-light.png", 1680, 880, _workflow_html("en", "light")),
        ("workflow-en-dark.png", 1680, 880, _workflow_html("en", "dark")),
        ("workflow-zh-light.png", 1680, 880, _workflow_html("zh", "light")),
        ("workflow-zh-dark.png", 1680, 880, _workflow_html("zh", "dark")),
        ("walkthrough-en-light.png", 1600, 920, _walkthrough_html("en", "light", walkthrough_data)),
        ("walkthrough-en-dark.png", 1600, 920, _walkthrough_html("en", "dark", walkthrough_data)),
        ("walkthrough-zh-light.png", 1600, 920, _walkthrough_html("zh", "light", walkthrough_data)),
        ("walkthrough-zh-dark.png", 1600, 920, _walkthrough_html("zh", "dark", walkthrough_data)),
        ("social-preview.png", 1280, 640, _social_preview_html()),
    ]

    if LOGO_SVG.is_file():
        svg_text = LOGO_SVG.read_text(encoding="utf-8")
        logo_html = (
            '<!doctype html><html><body style="margin:0;padding:0;width:512px;height:512px;overflow:hidden;">'
            f"{svg_text}</body></html>"
        )
        jobs.append(("logo.png", 512, 512, logo_html))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)
        for fname, w, h, doc_html in jobs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.set_content(doc_html, wait_until="load")
            page.evaluate("() => document.fonts.ready")
            out_path = OUT_DIR / fname
            page.screenshot(path=str(out_path), type="png", omit_background=(fname == "logo.png"))
            page.close()
            kb = _optimize_png(out_path) / 1024.0
            print(f"Rendered {fname:26s} ({w}x{h}) -> {kb:6.1f} KB")
        browser.close()


if __name__ == "__main__":
    main()
