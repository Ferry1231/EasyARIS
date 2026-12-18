#!/usr/bin/env python3
"""Assemble the final verified (or honest negative/budget-stop) reproducible release bundle."""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import shutil
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    append_event,
    atomic_write_json,
    atomic_write_text,
    load_json,
    load_yaml_file,
    read_jsonl,
    utc_now,
)
from ledger_validator import validate_workspace  # noqa: E402
from run_recorder import RUN_MANIFEST_FILENAME  # noqa: E402
from state_manager import check_budget_status  # noqa: E402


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
    dec_dir = workspace / "decisions"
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
) -> str:
    lines = [
        "# Claim-Evidence Audit Table",
        "",
        "Auto-generated from `claims/ledger.jsonl`, `reviews/`, and recorded experiment runs.",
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
    """Assemble release/ deliverables and write a structured release manifest."""
    ws = Path(workspace).resolve()
    state = load_json(ws / "state.json")
    cfg = load_yaml_file(ws / "research.yaml") if (ws / "research.yaml").exists() else {}
    claims = read_jsonl(ws / "claims" / "ledger.jsonl")
    audit = validate_workspace(ws, propagate_stale=False)

    bundle_status, status_reasons = classify_bundle_status(ws, state, audit, claims)

    release_dir = ws / "release"
    release_dir.mkdir(parents=True, exist_ok=True)

    # 1. claim_evidence.md (also synced into manuscript/claim_evidence.md if manuscript/ exists)
    ce_md = render_claim_evidence_md(claims, audit)
    atomic_write_text(release_dir / "claim_evidence.md", ce_md)
    if (ws / "manuscript").exists():
        atomic_write_text(ws / "manuscript" / "claim_evidence.md", ce_md)

    # 2. limitations.md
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
        lim_lines.append("- No refuted or failed hypotheses recorded in `claims/ledger.jsonl`.")

    lim_lines.extend(["", "## Open Blockers / Validation Findings"])
    if audit["reviews"]["open_blockers"]:
        for blk in audit["reviews"]["open_blockers"]:
            lim_lines.append(f"- Blocker `{blk['review_id']}/{blk['issue_id']}`: {blk['summary']}")
    elif audit["errors"]:
        for err in audit["errors"]:
            lim_lines.append(f"- Validation error: {err}")
    else:
        lim_lines.append("- None.")

    # Preserve pruned/parked idea tracks honestly if tracks/tracks.json exists
    tracks_file = ws / "tracks" / "tracks.json"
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
    atomic_write_text(release_dir / "limitations.md", "\n".join(lim_lines))

    # 3. disclosure.md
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
        "1. Zero fabricated citations, proofs, or solver outputs; bibliography audited against `literature/ledger.jsonl`.",
        "2. No simulated reviewer scores were allowed to waive hard verification gates `G0`–`G7`.",
        "3. Experimental runs were logged with reproducible run manifests (`runs/*/run_manifest.json`) capturing commands, seeds, and raw metrics.",
        "4. Negative results, narrowed assumptions, and unresolved conjectures are explicitly documented in `limitations.md`.",
        "5. No automated submission to conferences, journals, or arXiv was performed.",
        "",
    ]
    atomic_write_text(release_dir / "disclosure.md", "\n".join(disclosure_lines))

    # 4. reproduction.md
    recorded_list: list[str] = []
    runs_dir = ws / "runs"
    if runs_dir.exists():
        for rdir in sorted(runs_dir.iterdir()):
            manifest_p = rdir / RUN_MANIFEST_FILENAME
            if manifest_p.exists():
                rmeta = load_json(manifest_p)
                cmd_info = f", command=`{rmeta.get('command')}`" if rmeta.get("command") else ""
                seeds_info = f", seeds=`{rmeta.get('seeds')}`" if rmeta.get("seeds") else ""
                recorded_list.append(
                    f"- `runs/{rdir.name}` (status=`{rmeta.get('status', 'completed')}`, files=`{rmeta.get('file_count')}`{seeds_info}{cmd_info})"
                )

    repro_lines = [
        "# Reproduction & Verification Guide",
        "",
        "## 1. Verify Workspace Ledgers & Experiment Runs",
        "```bash",
        "python3 <skill_dir>/scripts/ar_cli.py validate --workspace .",
    ]
    if runs_dir.exists():
        for rdir in sorted(runs_dir.iterdir()):
            if (rdir / RUN_MANIFEST_FILENAME).exists():
                repro_lines.append(
                    f"python3 <skill_dir>/scripts/ar_cli.py run check --run-dir runs/{rdir.name}"
                )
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
            "- See `environment_capabilities.json` at the workspace root for exact OS, Python version, CPU/GPU, and TeX/package availability.",
            "",
        ]
    )
    atomic_write_text(release_dir / "reproduction.md", "\n".join(repro_lines))

    # Copy manuscript PDF/TeX if present
    copied_extras: list[str] = []
    for rel_src in ("manuscript/main.pdf", "manuscript/main.tex"):
        src_p = ws / rel_src
        if src_p.exists():
            dst_p = release_dir / src_p.name
            shutil.copy2(src_p, dst_p)
            copied_extras.append(src_p.name)

    # 5. README.md
    readme_lines = [
        f"# Release Bundle: {cfg.get('title', state.get('project_id'))}",
        "",
        f"- **Bundle Status:** `{bundle_status}`",
        f"- **Generated At:** `{utc_now()}`",
        f"- **Domain / Venue:** `{dom_label}` / `{venue_label}` | **Mode:** `{state.get('mode')}`",
        "",
        "## Included Files",
        "- `claim_evidence.md` — 1-to-1 claim-to-evidence ledger audit table",
        "- `limitations.md` — negative findings, scope boundaries, and budget telemetry",
        "- `disclosure.md` — AI assistance and scientific-integrity disclosure",
        "- `reproduction.md` — reproducible experiment commands and verification checks",
        "- `manifest.json` — structured deliverable inventory for the release bundle",
    ]
    for extra in copied_extras:
        readme_lines.append(f"- `{extra}` — exported manuscript artifact")
    readme_lines.append("")
    atomic_write_text(release_dir / "README.md", "\n".join(readme_lines))

    # 6. manifest.json (structured inventory of every file inside release/ except manifest.json)
    manifest_files: list[dict[str, Any]] = []
    for fpath in sorted(release_dir.rglob("*")):
        if not fpath.is_file() or fpath.name == "manifest.json" or fpath.name.endswith(".tmp"):
            continue
        rel = fpath.relative_to(release_dir).as_posix()
        st = fpath.stat()
        modified_at = _dt.datetime.fromtimestamp(
            st.st_mtime, tz=_dt.timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ")
        manifest_files.append(
            {
                "path": rel,
                "size_bytes": st.st_size,
                "modified_at": modified_at,
            }
        )

    manifest: dict[str, Any] = {
        "schema_version": "1.0",
        "project_id": state.get("project_id"),
        "bundle_status": bundle_status,
        "status_reasons": status_reasons,
        "generated_at": utc_now(),
        "file_count": len(manifest_files),
        "files": manifest_files,
    }
    atomic_write_json(release_dir / "manifest.json", manifest)

    append_event(
        ws,
        "release_bundle_built",
        {
            "bundle_status": bundle_status,
            "file_count": len(manifest_files),
        },
    )
    return manifest


def main(argv: list[str] | None = None) -> int:
    from _common import resolve_workspace

    parser = argparse.ArgumentParser(description="Build reproducible release bundle for an autoresearch workspace.")
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    parser.add_argument("--model", "--host-model", dest="host_model", default="unspecified")
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    manifest = build_release_bundle(ws, host_model=args.host_model)
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
