#!/usr/bin/env python3
"""Assemble the final verified (or honest negative/budget-stop) standardized release bundle.

Standardized `release/` deliverable structure (Layout v2.0):
  release/
  ├── README.md        # Concise deliverable guide & quick-start reproduction
  ├── manifest.json    # Structured inventory grouped by section
  ├── paper/           # Compiled PDF + clean self-contained LaTeX source, figures/, tables/
  ├── code/            # Clean runnable copy of src/ (stripped of caches/.venv/temp)
  ├── proofs/          # Clean copy of proofs/ (included when non-empty)
  ├── results/         # Clean copy of recorded experiment runs (included when non-empty)
  └── reports/         # claim_evidence.md, limitations.md, disclosure.md, reproduction.md
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    LAYOUT_VERSION_STANDARD,
    append_event,
    atomic_write_json,
    atomic_write_text,
    detect_workspace_layout,
    load_json,
    load_yaml_file,
    read_jsonl,
    utc_now,
    ws_path,
    ws_rel,
)
from ledger_validator import validate_workspace  # noqa: E402
from run_recorder import RUN_MANIFEST_FILENAME  # noqa: E402
from state_manager import check_budget_status  # noqa: E402

_PAPER_SKIP_SUFFIXES = frozenset(
    {
        ".aux",
        ".fls",
        ".fdb_latexmk",
        ".synctex.gz",
        ".log",
        ".out",
        ".toc",
        ".lof",
        ".lot",
        ".nav",
        ".snm",
        ".vrb",
        ".blg",
        ".tmp",
        ".bak",
    }
)
_SKIP_DIRNAMES = frozenset({"__pycache__", ".pytest_cache", ".mypy_cache", ".venv", ".git", ".ar_tmp"})
_SKIP_FILENAMES = frozenset({".DS_Store", "Thumbs.db", "claim_evidence.md"})


def _should_skip_paper_file(rel: Path) -> bool:
    if any(part in _SKIP_DIRNAMES for part in rel.parts):
        return True
    if any(re.fullmatch(r"qa_pass\d+", part) for part in rel.parts):
        return True
    name = rel.name
    if name in _SKIP_FILENAMES or name.endswith(".synctex.gz"):
        return True
    return any(name.lower().endswith(suf) for suf in _PAPER_SKIP_SUFFIXES)


def _should_skip_general_file(rel: Path) -> bool:
    if any(part in _SKIP_DIRNAMES for part in rel.parts):
        return True
    name = rel.name
    if name in (".DS_Store", "Thumbs.db") or name.endswith((".pyc", ".pyo", ".tmp", ".bak")):
        return True
    return False


def _copy_clean_tree(src_dir: Path, dst_dir: Path, *, paper_mode: bool = False) -> list[str]:
    """Copy a clean, clutter-free directory tree from src_dir to dst_dir; return relative copied paths."""
    if not src_dir.is_dir():
        return []
    copied: list[str] = []
    for fpath in sorted(src_dir.rglob("*")):
        if not fpath.is_file():
            continue
        rel = fpath.relative_to(src_dir)
        if paper_mode and _should_skip_paper_file(rel):
            continue
        if not paper_mode and _should_skip_general_file(rel):
            continue
        target = dst_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(fpath, target)
        copied.append(rel.as_posix())
    return copied


def classify_bundle_status(
    workspace: Path,
    state: dict[str, Any],
    audit: dict[str, Any],
    claims: list[dict[str, Any]],
) -> tuple[str, list[str]]:
    """Determine honest bundle status: verified_draft | negative_result | incomplete_budget_stop."""
    reasons: list[str] = []
    budget_info = check_budget_status(state)

    if state.get("terminal_outcome") == "negative_result":
        reasons.append("State terminal_outcome explicitly marked negative_result")
        return "negative_result", reasons
    if state.get("terminal_outcome") == "incomplete_budget_stop" or state.get("stop_reason") == "budget_exhausted":
        reasons.append("Stopped due to budget exhaustion or incomplete wrap-up")
        return "incomplete_budget_stop", reasons
    if budget_info["exhausted"] and state.get("current_state") not in ("PACKAGE", "POLISH_WHOLE"):
        reasons.extend(budget_info["reasons"])
        return "incomplete_budget_stop", reasons

    # Check if decisions recorded stop_negative_result or stop_budget
    dec_dir = ws_path(workspace, "decisions")
    if dec_dir.exists():
        for dec_file in sorted(dec_dir.glob("*.json")):
            dec = load_json(dec_file)
            if dec.get("decision_type") == "stop_negative_result":
                reasons.append(f"Decision {dec.get('decision_id')} recorded stop_negative_result")
                return "negative_result", reasons
            if dec.get("decision_type") == "stop_budget":
                reasons.append(f"Decision {dec.get('decision_id')} recorded stop_budget")
                return "incomplete_budget_stop", reasons

    # Check if all non-assumption claims were refuted / negative
    substantive = [c for c in claims if c.get("kind") not in ("assumption", "definition")]
    if substantive and all(
        c.get("theory_status") == "refuted"
        or c.get("experimental_status") == "failed"
        or c.get("allowed_in_manuscript_as") == "negative_result"
        for c in substantive
    ):
        reasons.append("All substantive hypotheses resolved as negative results")
        return "negative_result", reasons

    # Hard prerequisites for verified_draft
    has_blockers = (
        not audit["ok"]
        or bool(audit["reviews"]["open_blockers"])
        or bool(audit["claims"]["stale_claims"])
        or bool(audit["claims"]["unverified_theorem_promotions"])
        or bool(audit["runs"]["invalid_runs"])
    )
    if has_blockers:
        reasons.append("One or more verification gates, stale claims, or blockers remain unresolved")
        return "incomplete_budget_stop", reasons

    if not substantive:
        reasons.append("No substantive verified claims registered yet")
        return "incomplete_budget_stop", reasons

    reasons.append("All hard verification gates passed with zero open blockers and zero stale claims")
    return "verified_draft", reasons


def render_claim_evidence_md(
    claims: list[dict[str, Any]],
    audit: dict[str, Any],
    *,
    claims_rel: str = "process/verification/claims/ledger.jsonl",
    reviews_rel: str = "process/review/reviews/",
) -> str:
    lines = [
        "# Claim-Evidence Audit Table",
        "",
        f"Auto-generated from `{claims_rel}`, `{reviews_rel}`, and recorded experiment runs.",
        "",
        "| Claim ID | Kind | Allowed As | Theory Status | Experimental Status | Stale | Proof Artifacts | Experiment Runs |",
        "| :--- | :--- | :--- | :--- | :--- | :---: | :--- | :--- |",
    ]
    for c in claims:
        proofs = ", ".join(f"`{p}`" for p in (c.get("proof_artifacts") or [])) or "_none_"
        runs = ", ".join(f"`{r}`" for r in (c.get("evidence_runs") or [])) or "_none_"
        lines.append(
            f"| `{c.get('claim_id')}` | `{c.get('kind')}` | `{c.get('allowed_in_manuscript_as')}` "
            f"| `{c.get('theory_status')}` | `{c.get('experimental_status')}` "
            f"| `{c.get('stale', False)}` | {proofs} | {runs} |"
        )
    if not claims:
        lines.append("| _none_ | - | - | - | - | - | - | - |")

    lines.extend(
        [
            "",
            "## Verification Summary",
            f"- Open blocker review issues: `{len(audit['reviews']['open_blockers'])}`",
            f"- Unresolved stale claims: `{len(audit['claims']['stale_claims'])}`",
            f"- Unverified theorem promotions: `{len(audit['claims']['unverified_theorem_promotions'])}`",
            f"- Incomplete or broken runs: `{len(audit['runs']['invalid_runs'])}`",
            f"- Literature audit errors: `{len(audit['literature']['errors'])}`",
            "",
        ]
    )
    return "\n".join(lines)


def build_release_bundle(workspace: str | Path, host_model: str = "unspecified") -> dict[str, Any]:
    """Assemble standardized release/ deliverables (`paper/`, `code/`, `proofs/`, `results/`, `reports/`) and manifest."""
    ws = Path(workspace).resolve()
    layout = detect_workspace_layout(ws)
    state = load_json(ws_path(ws, "state", layout=layout))
    cfg = load_yaml_file(ws / "research.yaml") if (ws / "research.yaml").exists() else {}
    claims_path = ws_path(ws, "claims", layout=layout) / "ledger.jsonl"
    claims = read_jsonl(claims_path)
    audit = validate_workspace(ws, propagate_stale=False)

    bundle_status, status_reasons = classify_bundle_status(ws, state, audit, claims)

    release_dir = ws_path(ws, "release", layout=layout)
    release_dir.mkdir(parents=True, exist_ok=True)

    # Clean previous managed release sections and legacy flat release files (keep user-exported .zip archives)
    for sec in ("paper", "code", "proofs", "results", "reports"):
        sec_dir = release_dir / sec
        if sec_dir.exists():
            shutil.rmtree(sec_dir)
    for legacy_flat in (
        "claim_evidence.md",
        "limitations.md",
        "disclosure.md",
        "reproduction.md",
        "main.tex",
        "main.pdf",
    ):
        lp = release_dir / legacy_flat
        if lp.is_file():
            lp.unlink(missing_ok=True)

    reports_dir = release_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    claims_rel = ws_rel(ws, "claims", layout=layout) + "/ledger.jsonl"
    lit_rel = ws_rel(ws, "literature", layout=layout) + "/ledger.jsonl"
    reviews_rel = ws_rel(ws, "reviews", layout=layout) + "/"
    runs_rel = ws_rel(ws, "runs", layout=layout)
    env_rel = ws_rel(ws, "environment", layout=layout)

    # 1. reports/claim_evidence.md (also synced into manuscript/claim_evidence.md if manuscript/ exists)
    ce_md = render_claim_evidence_md(claims, audit, claims_rel=claims_rel, reviews_rel=reviews_rel)
    atomic_write_text(reports_dir / "claim_evidence.md", ce_md)
    manuscript_dir = ws_path(ws, "manuscript", layout=layout)
    if manuscript_dir.exists():
        atomic_write_text(manuscript_dir / "claim_evidence.md", ce_md)

    # 2. reports/limitations.md
    neg_claims = [
        c
        for c in claims
        if c.get("theory_status") in ("refuted", "unresolved", "withdrawn")
        or c.get("experimental_status") in ("failed", "blocked")
        or c.get("allowed_in_manuscript_as") in ("negative_result", "conjecture")
    ]
    lim_lines = [
        "# Limitations, Negative Findings & Scope Boundaries",
        "",
        f"- **Bundle Classification:** `{bundle_status}`",
        f"- **Classification Rationale:** {'; '.join(status_reasons)}",
        "",
        "## Preserved Negative Results, Conjectures & Narrowed Claims",
    ]
    if neg_claims:
        for c in neg_claims:
            lim_lines.append(
                f"- **`{c.get('claim_id')}`** (`{c.get('allowed_in_manuscript_as')}`, "
                f"theory=`{c.get('theory_status')}`, exp=`{c.get('experimental_status')}`): "
                f"{c.get('statement')} — _{c.get('notes') or 'No extra notes'}_"
            )
    else:
        lim_lines.append(f"- No refuted or failed hypotheses recorded in `{claims_rel}`.")

    lim_lines.extend(["", "## Open Blockers / Validation Findings"])
    if audit["reviews"]["open_blockers"]:
        for blk in audit["reviews"]["open_blockers"]:
            lim_lines.append(f"- Blocker `{blk['review_id']}/{blk['issue_id']}`: {blk['summary']}")
    elif audit["errors"]:
        for err in audit["errors"]:
            lim_lines.append(f"- Validation error: {err}")
    else:
        lim_lines.append("- None.")

    # Preserve pruned/parked idea tracks honestly if tracks.json exists
    tracks_file = ws_path(ws, "tracks", layout=layout) / "tracks.json"
    if tracks_file.exists():
        treg = load_json(tracks_file)
        pruned_or_parked = [
            t for t in treg.get("tracks", []) if t.get("status") in ("pruned", "parked", "failed")
        ]
        if pruned_or_parked:
            lim_lines.extend(["", "## Pruned or Parked Idea Tracks"])
            for t in pruned_or_parked:
                lim_lines.append(
                    f"- **`{t.get('track_id')}`** (`{t.get('status')}`): {t.get('title')} — "
                    f"_{t.get('prune_reason') or t.get('early_evidence', {}).get('evidence_notes') or 'Deprioritized during progression'}_"
                )

    lim_lines.extend(
        [
            "",
            "## Budget & Telemetry Accounting",
            f"- Rounds used: `{state['budget']['rounds_used']} / {state['budget']['max_rounds']}`",
            f"- Execution runs used: `{state['budget']['execution_runs_used']} / {state['budget']['max_execution_runs']}`",
            f"- Wall-clock seconds recorded: `{state['budget']['wall_seconds_used']} / {state['budget']['max_wall_seconds']}`",
            f"- Tokens / USD cost: `{state['budget'].get('tokens_used', 'unknown')}` / `{state['budget'].get('cost_usd', 'unknown')}`",
            "",
        ]
    )
    atomic_write_text(reports_dir / "limitations.md", "\n".join(lim_lines))

    # 3. reports/disclosure.md
    dom_label = state.get("domain_id") or state.get("domain_profile") or "unspecified"
    venue_label = state.get("venue_id") or cfg.get("target_venue", "generic-preprint")
    custom_note = []
    if state.get("custom_domain_auto_created"):
        custom_note.append("auto-customized domain")
    if state.get("custom_venue_auto_created"):
        custom_note.append("auto-customized venue")
    custom_line = (
        f"- **Custom Mode Provenance:** {', '.join(custom_note)} (`{state.get('custom_registry_dir')}`)"
        if custom_note
        else "- **Custom Mode Provenance:** Built-in or user-registered catalog mode"
    )
    disclosure_lines = [
        "# AI Assistance & Scientific Integrity Disclosure",
        "",
        f"- **Project:** `{state.get('project_id')}` — {cfg.get('title', state.get('title', ''))}",
        f"- **Domain / Venue:** `{dom_label}` / `{venue_label}`",
        f"- **Modes:** entry=`{state.get('entry_mode', 'domain-driven')}` | oversight=`{state.get('mode')}` | progression=`{state.get('progression_mode', 'adaptive')}`",
        custom_line,
        f"- **Software / Model:** `{host_model}`",
        f"- **Bundle Status:** `{bundle_status}`",
        "",
        "## Safeguards Enforced",
        f"1. Zero fabricated citations, proofs, or solver outputs; bibliography audited against `{lit_rel}`.",
        "2. No simulated reviewer scores were allowed to waive hard verification gates `G0`–`G7`.",
        f"3. Experimental runs were logged with reproducible run manifests (`{runs_rel}/*/run_manifest.json`) capturing commands, seeds, and raw metrics.",
        "4. Negative results, narrowed assumptions, and unresolved conjectures are explicitly documented in `reports/limitations.md`.",
        "5. No automated submission to conferences, journals, or arXiv was performed.",
        "",
    ]
    atomic_write_text(reports_dir / "disclosure.md", "\n".join(disclosure_lines))

    # 4. reports/reproduction.md
    recorded_list: list[str] = []
    runs_dir = ws_path(ws, "runs", layout=layout)
    if runs_dir.exists():
        for rdir in sorted(runs_dir.iterdir()):
            if not rdir.is_dir():
                continue
            manifest_p = rdir / RUN_MANIFEST_FILENAME
            if manifest_p.exists():
                rmeta = load_json(manifest_p)
                cmd_info = f", command=`{rmeta.get('command')}`" if rmeta.get("command") else ""
                seeds_info = f", seeds=`{rmeta.get('seeds')}`" if rmeta.get("seeds") else ""
                recorded_list.append(
                    f"- `{runs_rel}/{rdir.name}` (status=`{rmeta.get('status', 'completed')}`, files=`{rmeta.get('file_count')}`{seeds_info}{cmd_info})"
                )

    repro_lines = [
        "# Reproduction & Verification Guide",
        "",
        "## 1. Verify Workspace Ledgers & Experiment Runs",
        "```bash",
        "easyaris check",
    ]
    if runs_dir.exists():
        for rdir in sorted(runs_dir.iterdir()):
            if rdir.is_dir() and (rdir / RUN_MANIFEST_FILENAME).exists():
                repro_lines.append(f"easyaris run check --run-dir {runs_rel}/{rdir.name}")
    repro_lines.extend(
        [
            "```",
            "",
            "## 2. Recorded Experiment Runs",
        ]
    )
    repro_lines.extend(recorded_list or ["- _No recorded runs present._"])
    repro_lines.extend(
        [
            "",
            "## 3. Environment Probe",
            f"- See `{env_rel}` in the research workspace for exact OS, Python version, CPU/GPU, and TeX/package availability.",
            "",
        ]
    )
    atomic_write_text(reports_dir / "reproduction.md", "\n".join(repro_lines))

    # Optional: include latest peer-review summary report if present
    reviews_dir = ws_path(ws, "reviews", layout=layout)
    if reviews_dir.is_dir():
        loop_summaries = sorted(reviews_dir.glob("LOOP-*_FINAL_SUMMARY.md"))
        peer_reports = sorted(reviews_dir.glob("PEER_REV-*_report.md"))
        latest_rev_report = loop_summaries[-1] if loop_summaries else (peer_reports[-1] if peer_reports else None)
        if latest_rev_report is not None:
            shutil.copy2(latest_rev_report, reports_dir / "peer_review_summary.md")

    # 5. Standardized deliverable folders: paper/, code/, proofs/, results/
    paper_files = _copy_clean_tree(manuscript_dir, release_dir / "paper", paper_mode=True)
    if not paper_files and (release_dir / "paper").exists():
        shutil.rmtree(release_dir / "paper")

    code_files = _copy_clean_tree(ws_path(ws, "src", layout=layout), release_dir / "code", paper_mode=False)
    if not code_files and (release_dir / "code").exists():
        shutil.rmtree(release_dir / "code")

    proof_files = _copy_clean_tree(ws_path(ws, "proofs", layout=layout), release_dir / "proofs", paper_mode=False)
    if not proof_files and (release_dir / "proofs").exists():
        shutil.rmtree(release_dir / "proofs")

    result_files = _copy_clean_tree(runs_dir, release_dir / "results", paper_mode=False)
    if not result_files and (release_dir / "results").exists():
        shutil.rmtree(release_dir / "results")

    report_files = sorted(
        f.relative_to(reports_dir).as_posix() for f in reports_dir.rglob("*") if f.is_file()
    )

    sections: dict[str, int] = {}
    if paper_files:
        sections["paper"] = len(paper_files)
    if code_files:
        sections["code"] = len(code_files)
    if proof_files:
        sections["proofs"] = len(proof_files)
    if result_files:
        sections["results"] = len(result_files)
    sections["reports"] = len(report_files)

    # 6. release/README.md
    readme_lines = [
        f"# Release Bundle: {cfg.get('title', state.get('project_id'))}",
        "",
        f"- **Bundle Status:** `{bundle_status}`",
        f"- **Generated At:** `{utc_now()}`",
        f"- **Domain / Venue:** `{dom_label}` / `{venue_label}` | **Mode:** `{state.get('mode')}`",
        "",
        "## Deliverable Structure",
        "",
        "| Folder / File | Contents | Files |",
        "| :--- | :--- | :---: |",
    ]
    if paper_files:
        readme_lines.append(f"| `paper/` | Compiled PDF and clean LaTeX source (`main.tex`, `figures/`, `tables/`, `references.bib`) | `{len(paper_files)}` |")
    if code_files:
        readme_lines.append(f"| `code/` | Clean runnable source code (stripped of caches and `.venv`) | `{len(code_files)}` |")
    if proof_files:
        readme_lines.append(f"| `proofs/` | Verified mathematical proofs and formal derivations | `{len(proof_files)}` |")
    if result_files:
        readme_lines.append(f"| `results/` | Recorded experiment runs (`run_manifest.json`, `metrics.json`, `plot_data/`) | `{len(result_files)}` |")
    readme_lines.append(
        f"| `reports/` | `claim_evidence.md`, `limitations.md`, `disclosure.md`, `reproduction.md` | `{len(report_files)}` |"
    )
    readme_lines.append("| `manifest.json` | Complete structured inventory of every bundled deliverable | `1` |")
    readme_lines.append("")
    atomic_write_text(release_dir / "README.md", "\n".join(readme_lines))

    # 7. release/manifest.json (inventory of every deliverable file inside release/ except manifest.json and *.zip)
    manifest_files: list[dict[str, Any]] = []
    for fpath in sorted(release_dir.rglob("*")):
        if (
            not fpath.is_file()
            or fpath.name == "manifest.json"
            or fpath.name.endswith(".tmp")
            or fpath.suffix.lower() == ".zip"
        ):
            continue
        rel = fpath.relative_to(release_dir).as_posix()
        st = fpath.stat()
        modified_at = _dt.datetime.fromtimestamp(
            st.st_mtime, tz=_dt.timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ")
        manifest_files.append(
            {
                "path": rel,
                "section": rel.split("/", 1)[0] if "/" in rel else "root",
                "size_bytes": st.st_size,
                "modified_at": modified_at,
            }
        )

    manifest: dict[str, Any] = {
        "schema_version": "2.0",
        "layout_version": LAYOUT_VERSION_STANDARD,
        "workspace_layout": layout,
        "project_id": state.get("project_id"),
        "bundle_status": bundle_status,
        "status_reasons": status_reasons,
        "generated_at": utc_now(),
        "sections": sections,
        "file_count": len(manifest_files),
        "files": manifest_files,
    }
    atomic_write_json(release_dir / "manifest.json", manifest)

    append_event(
        ws,
        "release_bundle_built",
        {
            "bundle_status": bundle_status,
            "sections": sections,
            "file_count": len(manifest_files),
        },
    )
    return manifest


def main(argv: list[str] | None = None) -> int:
    from _common import resolve_workspace

    parser = argparse.ArgumentParser(description="Build standardized reproducible release bundle for an autoresearch workspace.")
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    parser.add_argument("--model", "--host-model", dest="host_model", default="unspecified")
    parser.add_argument("--zip", dest="export_zip", action="store_true", help="Also export a clean portable .zip archive")
    parser.add_argument("--include-process", action="store_true", help="With --zip, include process/ trail in process_archive/")
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.export_zip:
        from workspace_manager import pack_workspace

        res = pack_workspace(
            ws,
            tidy=False,
            create_zip=True,
            include_process=args.include_process,
            host_model=args.host_model,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    manifest = build_release_bundle(ws, host_model=args.host_model)
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
