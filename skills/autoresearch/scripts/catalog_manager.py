#!/usr/bin/env python3
"""Discipline & Venue Catalog Manager with first-class custom mode registration & guide generation.

Manages the 24 built-in first-level disciplines, 97 flagship conferences/journals,
and user-defined custom disciplines & venues (with automatic mode-guidance Markdown generation).
Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    REGISTRY_DIR,
    SKILL_DIR,
    VALID_PROFILES,
    atomic_write_json,
    atomic_write_text,
    load_json,
)

BUILTIN_DISCIPLINES_PATH = REGISTRY_DIR / "disciplines.json"
BUILTIN_VENUES_PATH = REGISTRY_DIR / "venues.json"
DEFAULT_CUSTOM_DIR = REGISTRY_DIR / "custom"

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,63}$")


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")
    s = re.sub(r"-{2,}", "-", s)
    if not s or not SLUG_RE.match(s):
        raise ValueError(
            f"Invalid identifier {text!r}; use lowercase ASCII letters, digits, and hyphens (2-64 chars)."
        )
    return s


def _resolve_custom_paths(custom_dir: Path | None = None) -> tuple[Path, Path, Path]:
    """Return (custom_registry_dir, custom_disciplines_json, custom_venues_json)."""
    cdir = custom_dir.expanduser().resolve() if custom_dir else DEFAULT_CUSTOM_DIR
    return cdir, cdir / "disciplines.json", cdir / "venues.json"


def _load_list_file(path: Path, key: str) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    data = load_json(path)
    items = data.get(key, [])
    return items if isinstance(items, list) else []


def load_catalog(custom_dir: Path | None = None) -> dict[str, Any]:
    """Load merged built-in + custom disciplines and venues."""
    disciplines: dict[str, dict[str, Any]] = {}
    venues: dict[str, dict[str, Any]] = {}

    for d in _load_list_file(BUILTIN_DISCIPLINES_PATH, "disciplines"):
        item = dict(d)
        item["venue_ids"] = list(d.get("venue_ids", []))
        item["guide_root"] = str(SKILL_DIR)
        disciplines[item["id"]] = item

    for v in _load_list_file(BUILTIN_VENUES_PATH, "venues"):
        item = dict(v)
        item["guide_root"] = str(SKILL_DIR)
        venues[item["id"]] = item

    # Always merge default repo custom registry first, then optional extra overlay dir
    overlay_dirs: list[Path] = [DEFAULT_CUSTOM_DIR]
    if custom_dir is not None and custom_dir.expanduser().resolve() != DEFAULT_CUSTOM_DIR:
        overlay_dirs.append(custom_dir.expanduser().resolve())

    for cdir in overlay_dirs:
        _, d_path, v_path = _resolve_custom_paths(cdir)
        guide_root = str(SKILL_DIR if cdir == DEFAULT_CUSTOM_DIR else cdir)
        for d in _load_list_file(d_path, "disciplines"):
            item = dict(d)
            item["venue_ids"] = list(d.get("venue_ids", []))
            item["source"] = "custom"
            item["guide_root"] = guide_root
            disciplines[item["id"]] = item
        for v in _load_list_file(v_path, "venues"):
            item = dict(v)
            item["source"] = "custom"
            item["guide_root"] = guide_root
            venues[item["id"]] = item
            did = item["discipline_id"]
            if did in disciplines and item["id"] not in disciplines[did]["venue_ids"]:
                disciplines[did]["venue_ids"].append(item["id"])

    return {
        "disciplines": disciplines,
        "venues": venues,
    }


def resolve_guide_file(entry: dict[str, Any]) -> Path:
    root = Path(entry.get("guide_root", str(SKILL_DIR)))
    return root / entry["guide_path"]


def render_discipline_guide_md(
    discipline: dict[str, Any],
    venues: list[dict[str, Any]],
) -> str:
    """Render a complete, high-craft discipline mode guidance Markdown playbook."""
    num_tag = f"#{discipline['number']} · " if discipline.get("number") else "Custom · "
    source_label = "Built-in First-Level Discipline" if discipline.get("source", "builtin") == "builtin" else "User-Defined Custom Discipline"

    lines = [
        f"# Discipline Mode Guide: {discipline['name_en']} ({discipline['name_zh']})",
        "",
        f"> **{num_tag}`{discipline['id']}`** | **Origin:** {source_label} | **Base Integrity Profile:** `{discipline.get('legacy_profile', 'cs-ai-systems')}`",
        "",
        "Load this playbook when operating in this discipline. Pair it with the selected target venue guide below for venue-calibrated research design, page budget, and writing tone.",
        "",
        "---",
        "",
        "## 1. Research Paradigm & Primary Artifacts",
        f"- **Core Paradigm:** {discipline['research_paradigm']}",
        "- **Expected Verification Artifacts:**",
    ]
    for art in discipline.get("primary_artifacts", []):
        lines.append(f"  - {art}")

    lines.extend(["", "## 2. Mandatory Domain Verification Gates (Non-Negotiable)"])
    for idx, gate in enumerate(discipline.get("mandatory_gates", []), start=1):
        lines.append(f"{idx}. {gate}")

    lines.extend(["", "## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)"])
    for rule in discipline.get("baseline_and_falsification_rules", []):
        lines.append(f"- {rule}")

    lines.extend(["", "## 4. Writing & Figure Conventions"])
    for norm in discipline.get("writing_and_figure_norms", []):
        lines.append(f"- {norm}")

    lines.extend(
        [
            "",
            "## 5. Explicit Scope Boundaries",
            f"- {discipline['scope_boundaries']}",
            "",
            "---",
            "",
            "## 6. Supported Target Venue Modes (Conferences & Journals)",
            "",
            "Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, proof/experiment balance, and manuscript structure:",
            "",
            "| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |",
            "| :--- | :--- | :--- | :---: | :--- | :--- |",
        ]
    )
    for v in sorted(venues, key=lambda x: (x.get("source") == "custom", x["id"])):
        pages = str(v["typical_page_limit"]) if v.get("typical_page_limit") else "Flexible / Archival"
        rel_link = f"../venues/{discipline['id']}/{v['id']}.md"
        default_mark = " *(default)*" if v["id"] == discipline.get("default_venue") else ""
        lines.append(
            f"| `{v['id']}` | {v['name']}{default_mark} | `{v['venue_type']}` | {pages} | `{v['review_style']}` | [{v['short_name']} Guide]({rel_link}) |"
        )
    if not venues:
        lines.append("| _none yet_ | Add via `ar_cli.py catalog add-venue` | - | - | - | - |")

    lines.append("")
    return "\n".join(lines)


def render_venue_guide_md(
    venue: dict[str, Any],
    discipline: dict[str, Any],
) -> str:
    """Render a complete, venue-calibrated research & writing mode guidance Markdown file."""
    pages = (
        f"{venue['typical_page_limit']} main-body pages"
        if venue.get("typical_page_limit")
        else "Flexible / Archival journal length"
    )
    source_label = "Built-in Venue Mode" if venue.get("source", "builtin") == "builtin" else "User-Defined Custom Venue Mode"

    lines = [
        f"# Venue Mode Guide: {venue['name']} (`{venue['short_name']}`)",
        "",
        f"> **Venue ID:** `{venue['id']}` | **Discipline:** [{discipline['name_en']} ({discipline['name_zh']})](../../disciplines/{discipline['id']}.md) | **Origin:** {source_label}",
        "",
        "---",
        "",
        "## 1. Venue Profile",
        "",
        "| Dimension | Specification |",
        "| :--- | :--- |",
        f"| **Venue Type** | `{venue['venue_type']}` |",
        f"| **Typical Main Page Budget** | {pages} |",
        f"| **Review Model** | `{venue['review_style']}` |",
        f"| **Parent Discipline** | `{discipline['id']}` ({discipline['name_en']}) |",
        f"| **Core Editorial Focus** | {venue['focus']} |",
        "",
        "---",
        "",
        "## 2. Research Design & Acceptance Bar",
        f"- **What Wins Acceptance:** {venue['acceptance_bar']}",
        f"- **Evidence & Verification Emphasis:** {venue['research_emphasis']}",
        f"- **Artifact & Reproducibility Expectations:** {venue['artifact_policy']}",
        "",
        "## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)",
        f"- **Manuscript Structure & Pacing:** {venue['writing_style']}",
        "- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\\vspace` hacks).",
        "",
        "## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`",
    ]
    for rej in venue.get("common_rejections", []):
        lines.append(f"- **Risk:** {rej}")

    lines.extend(
        [
            "",
            "## 5. Venue-Specific Pre-Release Gate Checklist",
            f"- [ ] All mandatory gates of `{discipline['id']}` verified with zero open `blocker` review issues and zero `stale` claims.",
            f"- [ ] Evidence balance matches `{venue['short_name']}` standards ({venue['research_emphasis']}).",
            f"- [ ] Manuscript respects `{venue['short_name']}` length/structure conventions ({pages}) without layout hacks.",
            "- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.",
            "- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.",
            "",
        ]
    )
    return "\n".join(lines)


def sync_all_guides(custom_dir: Path | None = None, include_builtin: bool = True) -> dict[str, Any]:
    """Deterministically generate/sync Markdown mode guides for built-in and custom catalog entries."""
    cat = load_catalog(custom_dir=custom_dir)
    disciplines = cat["disciplines"]
    venues = cat["venues"]

    written_disciplines = 0
    written_venues = 0

    for did, disc in sorted(disciplines.items()):
        if not include_builtin and disc.get("source") == "builtin":
            continue
        disc_venues = [v for v in venues.values() if v["discipline_id"] == did]
        guide_file = resolve_guide_file(disc)
        atomic_write_text(guide_file, render_discipline_guide_md(disc, disc_venues))
        written_disciplines += 1

    for vid, venue in sorted(venues.items()):
        if not include_builtin and venue.get("source") == "builtin":
            continue
        disc = disciplines[venue["discipline_id"]]
        guide_file = resolve_guide_file(venue)
        atomic_write_text(guide_file, render_venue_guide_md(venue, disc))
        written_venues += 1

    return {
        "ok": True,
        "disciplines_written": written_disciplines,
        "venues_written": written_venues,
    }


def add_custom_discipline(
    *,
    discipline_id: str,
    name_en: str,
    name_zh: str = "",
    legacy_profile: str = "cs-ai-systems",
    aliases: list[str] | None = None,
    research_paradigm: str = "",
    primary_artifacts: list[str] | None = None,
    mandatory_gates: list[str] | None = None,
    baseline_and_falsification_rules: list[str] | None = None,
    writing_and_figure_norms: list[str] | None = None,
    scope_boundaries: str = "",
    default_venue: str | None = None,
    custom_dir: Path | None = None,
    overwrite: bool = False,
) -> dict[str, Any]:
    """Register a user-defined custom discipline and generate its complete mode guidance Markdown."""
    did = slugify(discipline_id)
    if legacy_profile not in VALID_PROFILES:
        raise ValueError(f"legacy_profile must be one of {VALID_PROFILES}, got {legacy_profile!r}")

    cat = load_catalog(custom_dir=custom_dir)
    if did in cat["disciplines"] and cat["disciplines"][did].get("source") == "builtin":
        raise ValueError(f"Cannot overwrite built-in discipline {did!r}; choose a distinct custom ID.")
    if did in cat["disciplines"] and not overwrite:
        raise FileExistsError(f"Custom discipline {did!r} already exists (pass --overwrite to update).")

    cdir, d_path, _ = _resolve_custom_paths(custom_dir)
    existing = _load_list_file(d_path, "disciplines")
    existing = [d for d in existing if d.get("id") != did]

    clean_zh = name_zh.strip() or name_en.strip()
    computed_aliases = list(dict.fromkeys([did, name_en.lower(), clean_zh.lower()] + [a.strip() for a in (aliases or []) if a.strip()]))

    entry: dict[str, Any] = {
        "schema_version": "1.0",
        "id": did,
        "number": None,
        "name_en": name_en.strip(),
        "name_zh": clean_zh,
        "legacy_profile": legacy_profile,
        "aliases": computed_aliases,
        "research_paradigm": research_paradigm.strip() or f"Principled analytical, computational, and empirical investigation in {name_en.strip()} grounded in deterministic verification.",
        "primary_artifacts": primary_artifacts or [
            "Formal problem specification & explicit assumptions (plans/PLAN-*.json)",
            "Reproducible verification/experiment scripts with sealed runs/*/seal_manifest.json",
            "Claim-evidence audit table (manuscript/claim_evidence.md)",
        ],
        "mandatory_gates": mandatory_gates or [
            "State exact definitions, quantifiers, units, and assumptions before execution.",
            "Compare against strong, fairly tuned baselines under matched compute/resource budgets.",
            "Seal all completed numerical runs with SHA-256 manifests and verify zero tampering.",
            "Keep deductive/theoretical status strictly separated from finite empirical observations.",
        ],
        "baseline_and_falsification_rules": baseline_and_falsification_rules or [
            "Evaluate simple/static analytical or standard baselines in SCOUT and RED_TEAM before deep investment.",
            "Formulate explicit falsification criteria and preserve negative results transparently.",
        ],
        "writing_and_figure_norms": writing_and_figure_norms or [
            "Use native TikZ for conceptual/architecture diagrams and decoupled Matplotlib for sealed quantitative data.",
            "Follow two-tier modular writing (proofs -> tables/figures -> section-by-section -> Title & Abstract last).",
        ],
        "scope_boundaries": scope_boundaries.strip() or f"Theoretical, algorithmic, and reproducible computational research in {name_en.strip()} within probed local environment capabilities.",
        "default_venue": default_venue,
        "venue_ids": [],
        "guide_path": f"references/disciplines/{did}.md",
        "source": "custom",
    }

    existing.append(entry)
    atomic_write_json(d_path, {"schema_version": "1.0", "count": len(existing), "disciplines": existing})

    # Generate its complete mode guidance Markdown immediately
    guide_root = SKILL_DIR if cdir == DEFAULT_CUSTOM_DIR else cdir
    entry_with_root = dict(entry, guide_root=str(guide_root))
    disc_venues = [v for v in cat["venues"].values() if v["discipline_id"] == did]
    guide_file = resolve_guide_file(entry_with_root)
    atomic_write_text(guide_file, render_discipline_guide_md(entry_with_root, disc_venues))

    return {
        "ok": True,
        "discipline": entry,
        "registry_file": str(d_path),
        "guide_file": str(guide_file),
    }


def add_custom_venue(
    *,
    venue_id: str,
    discipline_id: str,
    name: str,
    short_name: str = "",
    venue_type: str = "conference",
    typical_page_limit: int | None = 9,
    review_style: str = "double-blind",
    aliases: list[str] | None = None,
    focus: str = "",
    acceptance_bar: str = "",
    research_emphasis: str = "",
    writing_style: str = "",
    common_rejections: list[str] | None = None,
    artifact_policy: str = "",
    custom_dir: Path | None = None,
    overwrite: bool = False,
) -> dict[str, Any]:
    """Register a user-defined custom venue (conference/journal) and generate its mode guide."""
    vid = slugify(venue_id)
    did = slugify(discipline_id)
    if venue_type not in ("conference", "journal", "workshop", "preprint"):
        raise ValueError(f"Unsupported venue_type {venue_type!r}; choose conference|journal|workshop|preprint")

    cat = load_catalog(custom_dir=custom_dir)
    if did not in cat["disciplines"]:
        raise ValueError(
            f"Parent discipline {did!r} does not exist. Add it first with `catalog add-discipline` "
            "or choose one of the 24 built-in disciplines."
        )
    if vid in cat["venues"] and cat["venues"][vid].get("source") == "builtin":
        raise ValueError(f"Cannot overwrite built-in venue {vid!r}; choose a distinct custom ID.")
    if vid in cat["venues"] and not overwrite:
        raise FileExistsError(f"Custom venue {vid!r} already exists (pass --overwrite to update).")

    cdir, d_path, v_path = _resolve_custom_paths(custom_dir)
    existing_venues = _load_list_file(v_path, "venues")
    existing_venues = [v for v in existing_venues if v.get("id") != vid]

    sname = short_name.strip() or name.strip()
    computed_aliases = list(dict.fromkeys([vid, sname.lower(), name.lower()] + [a.strip() for a in (aliases or []) if a.strip()]))
    disc = cat["disciplines"][did]

    entry: dict[str, Any] = {
        "schema_version": "1.0",
        "id": vid,
        "discipline_id": did,
        "name": name.strip(),
        "short_name": sname,
        "venue_type": venue_type,
        "typical_page_limit": typical_page_limit,
        "review_style": review_style.strip() or "double-blind",
        "aliases": computed_aliases,
        "focus": focus.strip() or f"Targeted {venue_type} contributions in {disc['name_en']} ({sname}).",
        "acceptance_bar": acceptance_bar.strip() or f"Original, technically rigorous contribution meeting {sname} novelty, baseline, and verification expectations.",
        "research_emphasis": research_emphasis.strip() or "Tight theoretical or empirical grounding, strong matched baselines, ablations, and transparent limitations.",
        "writing_style": writing_style.strip() or (
            f"{typical_page_limit}-page main body adhering to {sname} conventions; clean problem framing, synchronized proofs/tables, and explicit limitations."
            if typical_page_limit
            else f"Archival {venue_type} structure adhering to {sname} conventions with full proofs, thorough empirical validation, and explicit limitations."
        ),
        "common_rejections": common_rejections or [
            "Claims unsupported by audited proofs or sealed reproducible experiments",
            "Missing comparison against strong domain-standard baselines",
            "Hidden assumptions, data leakage, or omitted limitations",
        ],
        "artifact_policy": artifact_policy.strip() or "Reproducible code, deterministic seeds, and SHA-256 sealed run archives.",
        "guide_path": f"references/venues/{did}/{vid}.md",
        "source": "custom",
    }

    existing_venues.append(entry)
    atomic_write_json(v_path, {"schema_version": "1.0", "count": len(existing_venues), "venues": existing_venues})

    # If parent discipline is custom and had no default_venue, set it cleanly
    if disc.get("source") == "custom":
        custom_discs = _load_list_file(d_path, "disciplines")
        changed = False
        for cd in custom_discs:
            if cd.get("id") == did:
                if vid not in cd.setdefault("venue_ids", []):
                    cd["venue_ids"].append(vid)
                    changed = True
                if not cd.get("default_venue"):
                    cd["default_venue"] = vid
                    changed = True
        if changed:
            atomic_write_json(d_path, {"schema_version": "1.0", "count": len(custom_discs), "disciplines": custom_discs})

    # Generate venue guide Markdown AND refresh custom parent discipline guide if applicable
    guide_root = SKILL_DIR if cdir == DEFAULT_CUSTOM_DIR else cdir
    entry_with_root = dict(entry, guide_root=str(guide_root))
    guide_file = resolve_guide_file(entry_with_root)
    atomic_write_text(guide_file, render_venue_guide_md(entry_with_root, disc))

    # Refresh parent discipline's guide if custom (or if writing into default repo custom dir)
    refreshed_cat = load_catalog(custom_dir=custom_dir)
    parent_disc = refreshed_cat["disciplines"][did]
    if parent_disc.get("source") == "custom":
        parent_venues = [v for v in refreshed_cat["venues"].values() if v["discipline_id"] == did]
        atomic_write_text(resolve_guide_file(parent_disc), render_discipline_guide_md(parent_disc, parent_venues))

    return {
        "ok": True,
        "venue": entry,
        "registry_file": str(v_path),
        "guide_file": str(guide_file),
    }


def remove_custom_entry(
    *,
    discipline_id: str | None = None,
    venue_id: str | None = None,
    custom_dir: Path | None = None,
) -> dict[str, Any]:
    """Remove a user-defined custom discipline or venue and its generated guide."""
    cdir, d_path, v_path = _resolve_custom_paths(custom_dir)
    guide_root = SKILL_DIR if cdir == DEFAULT_CUSTOM_DIR else cdir
    removed: list[str] = []

    if venue_id:
        vid = slugify(venue_id)
        existing_v = _load_list_file(v_path, "venues")
        kept_v = []
        for v in existing_v:
            if v.get("id") == vid:
                g = guide_root / v["guide_path"]
                if g.exists():
                    g.unlink()
                removed.append(f"venue:{vid}")
            else:
                kept_v.append(v)
        if len(kept_v) != len(existing_v):
            atomic_write_json(v_path, {"schema_version": "1.0", "count": len(kept_v), "venues": kept_v})

    if discipline_id:
        did = slugify(discipline_id)
        existing_d = _load_list_file(d_path, "disciplines")
        kept_d = []
        for d in existing_d:
            if d.get("id") == did:
                g = guide_root / d["guide_path"]
                if g.exists():
                    g.unlink()
                removed.append(f"discipline:{did}")
            else:
                kept_d.append(d)
        if len(kept_d) != len(existing_d):
            atomic_write_json(d_path, {"schema_version": "1.0", "count": len(kept_d), "disciplines": kept_d})
        # Also remove any custom venues attached strictly to that removed custom discipline
        existing_v = _load_list_file(v_path, "venues")
        kept_v = []
        for v in existing_v:
            if v.get("discipline_id") == did:
                g = guide_root / v["guide_path"]
                if g.exists():
                    g.unlink()
                removed.append(f"venue:{v['id']}")
            else:
                kept_v.append(v)
        if len(kept_v) != len(existing_v):
            atomic_write_json(v_path, {"schema_version": "1.0", "count": len(kept_v), "venues": kept_v})

    return {"ok": True, "removed": removed}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Inspect or extend the 24-discipline and venue mode catalog."
    )
    parser.add_argument(
        "--custom-dir",
        type=Path,
        default=None,
        help="Optional custom registry directory (defaults to skills/autoresearch/registry/custom)",
    )
    sub = parser.add_subparsers(dest="action", required=True)

    sub.add_parser("list-disciplines", help="List all built-in and custom disciplines")

    p_lv = sub.add_parser("list-venues", help="List venues (optionally filtered by discipline)")
    p_lv.add_argument("--discipline", default=None)

    p_show = sub.add_parser("show", help="Show detailed metadata and guide paths for a discipline/venue")
    p_show.add_argument("--discipline", default=None)
    p_show.add_argument("--venue", default=None)

    p_sync = sub.add_parser("sync-guides", help="Generate/refresh Markdown mode guidance files")
    p_sync.add_argument("--custom-only", action="store_true")

    p_ad = sub.add_parser("add-discipline", help="Register a custom discipline and generate its mode guide")
    p_ad.add_argument("--from-json", type=Path, default=None, help="Load discipline specification from a JSON file")
    p_ad.add_argument("--id", dest="discipline_id", default=None)
    p_ad.add_argument("--name-en", default=None)
    p_ad.add_argument("--name-zh", default="")
    p_ad.add_argument("--legacy-profile", default="cs-ai-systems", choices=VALID_PROFILES)
    p_ad.add_argument("--alias", action="append", default=[])
    p_ad.add_argument("--paradigm", default="")
    p_ad.add_argument("--artifact", action="append", default=[])
    p_ad.add_argument("--gate", action="append", default=[])
    p_ad.add_argument("--baseline-rule", action="append", default=[])
    p_ad.add_argument("--writing-norm", action="append", default=[])
    p_ad.add_argument("--scope-boundaries", default="")
    p_ad.add_argument("--overwrite", action="store_true")

    p_av = sub.add_parser("add-venue", help="Register a custom conference/journal venue and generate its mode guide")
    p_av.add_argument("--from-json", type=Path, default=None, help="Load venue specification from a JSON file")
    p_av.add_argument("--id", dest="venue_id", default=None)
    p_av.add_argument("--discipline", dest="discipline_id", default=None)
    p_av.add_argument("--name", default=None)
    p_av.add_argument("--short-name", default="")
    p_av.add_argument("--type", dest="venue_type", default="conference", choices=("conference", "journal", "workshop", "preprint"))
    p_av.add_argument("--page-limit", type=int, default=None)
    p_av.add_argument("--review-style", default="double-blind")
    p_av.add_argument("--alias", action="append", default=[])
    p_av.add_argument("--focus", default="")
    p_av.add_argument("--acceptance-bar", default="")
    p_av.add_argument("--research-emphasis", default="")
    p_av.add_argument("--writing-style", default="")
    p_av.add_argument("--common-rejection", action="append", default=[])
    p_av.add_argument("--artifact-policy", default="")
    p_av.add_argument("--overwrite", action="store_true")

    p_rm = sub.add_parser("remove-custom", help="Remove a user-defined custom discipline or venue")
    p_rm.add_argument("--discipline", default=None)
    p_rm.add_argument("--venue", default=None)

    args = parser.parse_args(argv)
    cat = load_catalog(custom_dir=args.custom_dir)

    if args.action == "list-disciplines":
        items = sorted(
            cat["disciplines"].values(),
            key=lambda d: (d.get("source") == "custom", d.get("number") or 999, d["id"]),
        )
        summary = [
            {
                "number": d.get("number"),
                "id": d["id"],
                "name_en": d["name_en"],
                "name_zh": d["name_zh"],
                "source": d.get("source", "builtin"),
                "default_venue": d.get("default_venue"),
                "venue_ids": d.get("venue_ids", []),
                "guide_path": d["guide_path"],
            }
            for d in items
        ]
        print(json.dumps({"count": len(summary), "disciplines": summary}, indent=2, ensure_ascii=False))
        return 0

    if args.action == "list-venues":
        items = list(cat["venues"].values())
        if args.discipline:
            items = [v for v in items if v["discipline_id"] == args.discipline]
        items.sort(key=lambda v: (v["discipline_id"], v.get("source") == "custom", v["id"]))
        summary = [
            {
                "id": v["id"],
                "discipline_id": v["discipline_id"],
                "name": v["name"],
                "short_name": v["short_name"],
                "venue_type": v["venue_type"],
                "typical_page_limit": v.get("typical_page_limit"),
                "source": v.get("source", "builtin"),
                "guide_path": v["guide_path"],
            }
            for v in items
        ]
        print(json.dumps({"count": len(summary), "venues": summary}, indent=2, ensure_ascii=False))
        return 0

    if args.action == "show":
        out: dict[str, Any] = {}
        if args.venue:
            if args.venue not in cat["venues"]:
                print(f"Unknown venue: {args.venue!r}", file=sys.stderr)
                return 1
            v = cat["venues"][args.venue]
            out["venue"] = v
            out["venue_guide_abs"] = str(resolve_guide_file(v))
            did = args.discipline or v["discipline_id"]
            d = cat["disciplines"][did]
            out["discipline"] = d
            out["discipline_guide_abs"] = str(resolve_guide_file(d))
        elif args.discipline:
            if args.discipline not in cat["disciplines"]:
                print(f"Unknown discipline: {args.discipline!r}", file=sys.stderr)
                return 1
            d = cat["disciplines"][args.discipline]
            out["discipline"] = d
            out["discipline_guide_abs"] = str(resolve_guide_file(d))
            out["venues"] = [v for v in cat["venues"].values() if v["discipline_id"] == args.discipline]
        else:
            print("Provide --discipline and/or --venue", file=sys.stderr)
            return 2
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    if args.action == "sync-guides":
        res = sync_all_guides(custom_dir=args.custom_dir, include_builtin=not args.custom_only)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "add-discipline":
        if args.from_json:
            spec = load_json(args.from_json)
            res = add_custom_discipline(
                discipline_id=spec["id"],
                name_en=spec["name_en"],
                name_zh=spec.get("name_zh", ""),
                legacy_profile=spec.get("legacy_profile", "cs-ai-systems"),
                aliases=spec.get("aliases"),
                research_paradigm=spec.get("research_paradigm", ""),
                primary_artifacts=spec.get("primary_artifacts"),
                mandatory_gates=spec.get("mandatory_gates"),
                baseline_and_falsification_rules=spec.get("baseline_and_falsification_rules"),
                writing_and_figure_norms=spec.get("writing_and_figure_norms"),
                scope_boundaries=spec.get("scope_boundaries", ""),
                default_venue=spec.get("default_venue"),
                custom_dir=args.custom_dir,
                overwrite=args.overwrite,
            )
        else:
            if not args.discipline_id or not args.name_en:
                print("--id and --name-en are required (or pass --from-json)", file=sys.stderr)
                return 2
            res = add_custom_discipline(
                discipline_id=args.discipline_id,
                name_en=args.name_en,
                name_zh=args.name_zh,
                legacy_profile=args.legacy_profile,
                aliases=args.alias or None,
                research_paradigm=args.paradigm,
                primary_artifacts=args.artifact or None,
                mandatory_gates=args.gate or None,
                baseline_and_falsification_rules=args.baseline_rule or None,
                writing_and_figure_norms=args.writing_norm or None,
                scope_boundaries=args.scope_boundaries,
                custom_dir=args.custom_dir,
                overwrite=args.overwrite,
            )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "add-venue":
        if args.from_json:
            spec = load_json(args.from_json)
            res = add_custom_venue(
                venue_id=spec["id"],
                discipline_id=spec["discipline_id"],
                name=spec["name"],
                short_name=spec.get("short_name", ""),
                venue_type=spec.get("venue_type", "conference"),
                typical_page_limit=spec.get("typical_page_limit"),
                review_style=spec.get("review_style", "double-blind"),
                aliases=spec.get("aliases"),
                focus=spec.get("focus", ""),
                acceptance_bar=spec.get("acceptance_bar", ""),
                research_emphasis=spec.get("research_emphasis", ""),
                writing_style=spec.get("writing_style", ""),
                common_rejections=spec.get("common_rejections"),
                artifact_policy=spec.get("artifact_policy", ""),
                custom_dir=args.custom_dir,
                overwrite=args.overwrite,
            )
        else:
            if not args.venue_id or not args.discipline_id or not args.name:
                print("--id, --discipline, and --name are required (or pass --from-json)", file=sys.stderr)
                return 2
            res = add_custom_venue(
                venue_id=args.venue_id,
                discipline_id=args.discipline_id,
                name=args.name,
                short_name=args.short_name,
                venue_type=args.venue_type,
                typical_page_limit=args.page_limit,
                review_style=args.review_style,
                aliases=args.alias or None,
                focus=args.focus,
                acceptance_bar=args.acceptance_bar,
                research_emphasis=args.research_emphasis,
                writing_style=args.writing_style,
                common_rejections=args.common_rejection or None,
                artifact_policy=args.artifact_policy,
                custom_dir=args.custom_dir,
                overwrite=args.overwrite,
            )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "remove-custom":
        res = remove_custom_entry(
            discipline_id=args.discipline,
            venue_id=args.venue,
            custom_dir=args.custom_dir,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
