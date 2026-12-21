#!/usr/bin/env python3
"""Validate workspace ledgers, schemas, literature citations, and propagate claim staleness."""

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
    append_event,
    detect_workspace_layout,
    load_json,
    load_yaml_file,
    read_jsonl,
    utc_now,
    write_jsonl_atomic,
    ws_path,
)
from run_recorder import RUN_MANIFEST_FILENAME, verify_run  # noqa: E402
from workspace_manager import audit_workspace_hygiene  # noqa: E402

VALID_CLAIM_KINDS = {
    "assumption",
    "definition",
    "lemma",
    "proposition",
    "theorem",
    "corollary",
    "empirical_finding",
    "negative_result",
    "conjecture",
}

VALID_THEORY_STATUSES = {
    "not_applicable",
    "conjectured",
    "draft_proof",
    "argument_reviewed",
    "formally_checked",
    "refuted",
    "withdrawn",
    "unresolved",
}

VALID_EXPERIMENTAL_STATUSES = {
    "not_applicable",
    "untested",
    "smoke_passed",
    "supported_finite",
    "failed",
    "blocked",
}

VALID_MANUSCRIPT_PROMOTIONS = {
    "theorem",
    "proposition",
    "lemma",
    "corollary",
    "conjecture",
    "empirical_observation",
    "negative_result",
    "assumption",
    "definition",
    "excluded",
}

DEDUCTIVE_PROMOTIONS = {"theorem", "proposition", "lemma", "corollary"}
VERIFIED_THEORY_STATUSES = {"argument_reviewed", "formally_checked"}

VALID_LIT_STATUSES = {
    "verified_full_text",
    "verified_metadata_only",
    "abstract_only",
    "unverified",
}

VALID_ISSUE_SEVERITIES = {"blocker", "major", "minor"}
VALID_ISSUE_STATUSES = {"open", "resolved", "wontfix_downgraded"}
VALID_REVIEW_VERDICTS = {"pass", "revise", "pivot", "reject", "pending_panel_review"}
VALID_DECISION_TYPES = {
    "proceed",
    "revise",
    "narrow_scope",
    "pivot_topic",
    "stop_negative_result",
    "stop_budget",
}

CITE_CMD_RE = re.compile(r"\\cite[a-zA-Z*]*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}")
THEOREM_COMPARE_HINTS = re.compile(
    r"\b(theorem|proposition|lemma|corollary|bound|minimax|rate|improves|outperforms|sharp|tight|matches|comparison|versus|vs\.)\b",
    re.IGNORECASE,
)


def _extract_dependencies(claim: dict[str, Any]) -> list[str]:
    deps: list[str] = []
    for field in ("depends_on", "assumptions"):
        val = claim.get(field) or []
        if isinstance(val, list):
            for cid in val:
                if isinstance(cid, str) and cid != claim.get("claim_id") and cid not in deps:
                    deps.append(cid)
    return deps


def _detect_cycle(graph: dict[str, list[str]]) -> list[str] | None:
    color: dict[str, int] = {}  # 0=unvisited, 1=visiting, 2=done
    parent: dict[str, str | None] = {}

    def dfs(node: str) -> list[str] | None:
        color[node] = 1
        for dep in graph.get(node, []):
            if dep not in graph:
                continue
            state = color.get(dep, 0)
            if state == 1:
                cycle = [dep, node]
                cur = parent.get(node)
                while cur is not None and cur != dep:
                    cycle.append(cur)
                    cur = parent.get(cur)
                cycle.append(dep)
                cycle.reverse()
                return cycle
            if state == 0:
                parent[dep] = node
                found = dfs(dep)
                if found:
                    return found
        color[node] = 2
        return None

    for n in graph:
        if color.get(n, 0) == 0:
            parent[n] = None
            cyc = dfs(n)
            if cyc:
                return cyc
    return None


def propagate_stale_claims(
    claims: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    """Propagate staleness transitively across the claim dependency DAG.

    Returns (updated_claims, newly_marked_stale_events).
    """
    by_id: dict[str, dict[str, Any]] = {}
    for c in claims:
        cid = c.get("claim_id")
        if isinstance(cid, str):
            by_id[cid] = c

    # Build upstream -> downstream adjacency
    dependents: dict[str, list[str]] = {cid: [] for cid in by_id}
    for cid, claim in by_id.items():
        for dep in _extract_dependencies(claim):
            if dep in dependents:
                dependents[dep].append(cid)

    newly_marked: list[dict[str, str]] = []
    changed = True
    while changed:
        changed = False
        for cid, claim in by_id.items():
            if claim.get("stale"):
                continue
            dep_versions = claim.get("dependency_versions") or {}
            reasons: list[str] = []
            for dep_id in _extract_dependencies(claim):
                up = by_id.get(dep_id)
                if up is None:
                    continue
                up_ver = up.get("version", 1)
                recorded_ver = dep_versions.get(dep_id)
                if recorded_ver is not None and recorded_ver != up_ver:
                    reasons.append(
                        f"upstream {dep_id} version changed ({recorded_ver} -> {up_ver})"
                    )
                if up.get("theory_status") in ("refuted", "withdrawn"):
                    reasons.append(
                        f"upstream {dep_id} theory_status is {up.get('theory_status')}"
                    )
                if up.get("experimental_status") == "failed":
                    reasons.append(f"upstream {dep_id} experimental_status is failed")
                if up.get("stale"):
                    reasons.append(f"upstream {dep_id} is stale")
            if reasons:
                reason_str = "; ".join(reasons)
                claim["stale"] = True
                claim["stale_reason"] = reason_str
                claim["updated_at"] = utc_now()
                newly_marked.append({"claim_id": cid, "reason": reason_str})
                changed = True

    return claims, newly_marked


def validate_claims(
    workspace: Path,
    propagate_stale: bool = False,
) -> dict[str, Any]:
    """Validate claims/ledger.jsonl schema, DAG, promotion rules, and stale propagation."""
    ledger_path = ws_path(workspace, "claims") / "ledger.jsonl"
    errors: list[str] = []
    warnings: list[str] = []
    newly_stale: list[dict[str, str]] = []

    if not ledger_path.exists():
        return {
            "count": 0,
            "stale_claims": [],
            "newly_marked_stale": [],
            "unverified_theorem_promotions": [],
            "errors": [],
            "warnings": ["claims/ledger.jsonl not found"],
        }

    try:
        claims = read_jsonl(ledger_path)
    except ValueError as exc:
        return {
            "count": 0,
            "stale_claims": [],
            "newly_marked_stale": [],
            "unverified_theorem_promotions": [],
            "errors": [str(exc)],
            "warnings": [],
        }

    seen_ids: set[str] = set()
    graph: dict[str, list[str]] = {}
    for idx, c in enumerate(claims, start=1):
        cid = c.get("claim_id")
        if not isinstance(cid, str) or not cid.strip():
            errors.append(f"claims/ledger.jsonl line {idx}: missing or invalid claim_id")
            continue
        if cid in seen_ids:
            errors.append(f"claims/ledger.jsonl: duplicate claim_id {cid!r}")
        seen_ids.add(cid)

        for req in ("statement", "kind", "theory_status", "experimental_status", "allowed_in_manuscript_as"):
            if req not in c:
                errors.append(f"Claim {cid}: missing required field {req!r}")

        kind = c.get("kind")
        if kind not in VALID_CLAIM_KINDS:
            errors.append(f"Claim {cid}: invalid kind {kind!r}")

        t_stat = c.get("theory_status")
        if t_stat not in VALID_THEORY_STATUSES:
            errors.append(f"Claim {cid}: invalid theory_status {t_stat!r}")

        e_stat = c.get("experimental_status")
        if e_stat not in VALID_EXPERIMENTAL_STATUSES:
            errors.append(f"Claim {cid}: invalid experimental_status {e_stat!r}")

        promo = c.get("allowed_in_manuscript_as")
        if promo not in VALID_MANUSCRIPT_PROMOTIONS:
            errors.append(f"Claim {cid}: invalid allowed_in_manuscript_as {promo!r}")

        if not isinstance(c.get("version", 1), int) or c.get("version", 1) < 1:
            errors.append(f"Claim {cid}: version must be positive integer")

        graph[cid] = _extract_dependencies(c)

    # Check missing dependencies and DAG cycles
    for cid, deps in graph.items():
        for dep in deps:
            if dep not in seen_ids:
                errors.append(f"Claim {cid}: depends on unknown claim_id {dep!r}")

    cycle = _detect_cycle(graph)
    if cycle:
        errors.append(f"Claim dependency DAG contains a cycle: {' -> '.join(cycle)}")

    # Check stale status & optional propagation
    if propagate_stale and not cycle:
        claims, newly_stale = propagate_stale_claims(claims)
        if newly_stale:
            write_jsonl_atomic(ledger_path, claims)
            append_event(
                workspace,
                "claims_marked_stale",
                {"newly_stale": newly_stale},
            )
    elif not cycle:
        # Dry-run check to detect unpropagated upstream drift
        cloned = [json.loads(json.dumps(c)) for c in claims]
        _, pending_stale = propagate_stale_claims(cloned)
        for item in pending_stale:
            warnings.append(
                f"Claim {item['claim_id']} is out of sync with upstream ({item['reason']}); "
                "run validate --propagate-stale"
            )

    stale_ids: list[str] = []
    unverified_theorems: list[dict[str, Any]] = []
    for c in claims:
        cid = c.get("claim_id", "<unknown>")
        if c.get("stale"):
            stale_ids.append(cid)
        promo = c.get("allowed_in_manuscript_as")
        t_stat = c.get("theory_status")
        e_stat = c.get("experimental_status")
        proofs = c.get("proof_artifacts") or []

        if promo in DEDUCTIVE_PROMOTIONS:
            if t_stat not in VERIFIED_THEORY_STATUSES:
                unverified_theorems.append(
                    {
                        "claim_id": cid,
                        "allowed_in_manuscript_as": promo,
                        "theory_status": t_stat,
                        "experimental_status": e_stat,
                        "reason": (
                            f"Cannot promote {cid} as {promo!r} while theory_status={t_stat!r} "
                            "(experimental status cannot grant deductive theorem status)"
                        ),
                    }
                )
            elif not proofs:
                unverified_theorems.append(
                    {
                        "claim_id": cid,
                        "allowed_in_manuscript_as": promo,
                        "theory_status": t_stat,
                        "experimental_status": e_stat,
                        "reason": f"Claim {cid} promoted as {promo!r} has empty proof_artifacts",
                    }
                )
            if e_stat == "failed":
                errors.append(
                    f"Claim {cid}: promoted as {promo!r} despite experimental_status='failed'"
                )

        if t_stat == "refuted" and promo not in ("negative_result", "excluded"):
            errors.append(
                f"Claim {cid}: refuted claim cannot have allowed_in_manuscript_as={promo!r} "
                "(must be 'negative_result' or 'excluded')"
            )

    return {
        "count": len(claims),
        "stale_claims": stale_ids,
        "newly_marked_stale": newly_stale,
        "unverified_theorem_promotions": unverified_theorems,
        "errors": errors,
        "warnings": warnings,
    }


PREPRINT_SOURCE_HINTS = (
    "arxiv",
    "biorxiv",
    "medrxiv",
    "chemrxiv",
    "ssrn",
    "openreview",
    "eprint",
    "preprint",
    "techrxiv",
    "psyarxiv",
    "socarxiv",
    "osfrxiv",
    "eartharxiv",
    "research square",
    "working paper",
    "hal-",
    "hal:",
    "hal ",
)

GENERIC_TARGET_VENUES = {
    "",
    "none",
    "generic-preprint",
    "preprint",
    "arxiv",
}


def _normalize_venue_label(raw: str) -> str:
    cleaned = re.sub(r"\b(?:19|20)\d{2}\b", "", raw).strip()
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" -_,;:()[]")
    return cleaned


def _compile_venue_matchers(tokens: list[str]) -> list[re.Pattern[str]]:
    patterns: list[re.Pattern[str]] = []
    seen: set[str] = set()
    for raw in tokens:
        tok = raw.strip().lower()
        if len(tok) < 2 or tok in seen:
            continue
        seen.add(tok)
        if re.fullmatch(r"[a-z0-9/&-]+", tok):
            patterns.append(re.compile(rf"(?<![a-z0-9]){re.escape(tok)}(?![a-z0-9])", re.IGNORECASE))
        else:
            patterns.append(re.compile(re.escape(tok), re.IGNORECASE))
    return patterns


def _is_preprint_text(text: str) -> bool:
    low = text.strip().lower()
    if not low:
        return False
    if low == "hal":
        return True
    return any(h in low for h in PREPRINT_SOURCE_HINTS)


def _audit_literature_venue_diversity(
    workspace: Path,
    entries: list[dict[str, Any]],
) -> tuple[dict[str, Any], list[str]]:
    """Detect single-venue literature tunnel vision when a target conference/journal is configured."""
    target_venue_id: str | None = None
    target_venue_label: str | None = None
    custom_dir: Path | None = None

    state_path = ws_path(workspace, "state")
    if state_path.is_file():
        try:
            st = load_json(state_path)
            raw_vid = st.get("venue_id") or st.get("target_venue")
            if isinstance(raw_vid, str) and raw_vid.strip().lower() not in GENERIC_TARGET_VENUES:
                target_venue_id = raw_vid.strip()
                target_venue_label = target_venue_id
            cdir_raw = st.get("custom_registry_dir")
            if isinstance(cdir_raw, str) and cdir_raw.strip():
                cand = Path(cdir_raw)
                cand = cand if cand.is_absolute() else (workspace / cand)
                if cand.exists():
                    custom_dir = cand.resolve()
        except Exception:
            pass

    target_tokens: list[str] = []
    if target_venue_id:
        target_tokens.extend([target_venue_id, target_venue_id.replace("-", " ")])
        try:
            from catalog_manager import load_catalog  # local import avoids import-order fragility

            cat = load_catalog(custom_dir=custom_dir)
            ven_meta = cat["venues"].get(target_venue_id)
            if ven_meta:
                target_venue_label = ven_meta.get("short_name") or ven_meta.get("name") or target_venue_id
                for val in (ven_meta.get("short_name"), ven_meta.get("name")):
                    if isinstance(val, str) and val.strip():
                        target_tokens.append(val.strip())
                for alias in ven_meta.get("aliases") or []:
                    if isinstance(alias, str) and alias.strip():
                        target_tokens.append(alias.strip())
        except Exception:
            pass

    target_patterns = _compile_venue_matchers(target_tokens) if target_venue_id else []
    target_matches = 0
    other_venue_count = 0
    preprint_count = 0
    unknown_venue_count = 0
    distinct_venues: list[str] = []
    distinct_seen: set[str] = set()
    venue_counts: dict[str, int] = {}
    known_pub_venue_count = 0

    for entry in entries:
        venue_raw = str(entry.get("venue") or "").strip()
        id_raw = str(entry.get("identifier") or "").strip()
        src_raw = str(entry.get("source_url_or_path") or "").strip()

        norm_v = _normalize_venue_label(venue_raw)
        if norm_v and norm_v.lower() not in distinct_seen:
            distinct_seen.add(norm_v.lower())
            distinct_venues.append(norm_v)

        if target_patterns and venue_raw and any(pat.search(venue_raw) for pat in target_patterns):
            target_matches += 1
            known_pub_venue_count += 1
            bucket = (target_venue_label or target_venue_id or norm_v or "target").lower()
            venue_counts[bucket] = venue_counts.get(bucket, 0) + 1
        elif _is_preprint_text(venue_raw) or (not venue_raw and _is_preprint_text(f"{id_raw} {src_raw}")):
            preprint_count += 1
            bucket = (norm_v or "preprint").lower()
            venue_counts[bucket] = venue_counts.get(bucket, 0) + 1
        elif venue_raw:
            other_venue_count += 1
            known_pub_venue_count += 1
            bucket = (norm_v or venue_raw).lower()
            venue_counts[bucket] = venue_counts.get(bucket, 0) + 1
        else:
            unknown_venue_count += 1

    known_source_total = target_matches + other_venue_count + preprint_count
    denom_pub = known_pub_venue_count if known_pub_venue_count > 0 else known_source_total
    r_target = round(target_matches / denom_pub, 4) if (target_venue_id and denom_pub > 0) else 0.0
    r_largest = round(max(venue_counts.values()) / known_source_total, 4) if (venue_counts and known_source_total > 0) else 0.0
    h_venue = round(sum((c / known_source_total) ** 2 for c in venue_counts.values()), 4) if (venue_counts and known_source_total > 0) else 0.0

    # Audit logged search queries for target-venue query bias
    lit_root = ws_path(workspace, "literature")
    query_venue_leak_count = 0
    query_total = 0
    sh_path = lit_root / "search" / "search_history.jsonl"
    if sh_path.is_file() and target_patterns:
        try:
            q_rows = read_jsonl(sh_path)
            query_total = len(q_rows)
            for qr in q_rows:
                q_txt = str(qr.get("query") or "")
                if any(pat.search(q_txt) for pat in target_patterns):
                    query_venue_leak_count += 1
        except Exception:
            pass
    query_venue_leak_rate = round(query_venue_leak_count / query_total, 4) if query_total > 0 else 0.0

    # Check if an evidence-backed concentration_justification was recorded
    has_justification = False
    vbr_path = lit_root / "verification" / "venue_bias_report.json"
    if vbr_path.is_file():
        try:
            vbr = load_json(vbr_path)
            has_justification = bool(str(vbr.get("concentration_justification") or "").strip())
        except Exception:
            pass

    # Check stale novelty assessments
    stale_novelty_ids: list[str] = []
    nov_path = lit_root / "assessment" / "novelty_assessments.jsonl"
    if nov_path.is_file():
        try:
            for nr in read_jsonl(nov_path):
                if nr.get("stale") and nr.get("contribution_id"):
                    stale_novelty_ids.append(str(nr["contribution_id"]))
        except Exception:
            pass

    tunnel_vision = False
    target_concentration_bias = False
    query_venue_bias = False
    warnings: list[str] = []
    t_disp = target_venue_label or target_venue_id or "target-venue"

    if target_venue_id and len(entries) >= 3:
        only_target_venue = (
            target_matches >= 3 and other_venue_count == 0 and preprint_count == 0
        )
        overwhelmingly_target_venue = (
            len(entries) >= 8 and (target_matches / len(entries)) >= 0.90
        )
        if only_target_venue or overwhelmingly_target_venue:
            tunnel_vision = True
            warnings.append(
                f"Potential single-venue literature tunnel vision: {target_matches}/{len(entries)} logged "
                f"references match only target venue {t_disp!r} "
                f"(other_venues={other_venue_count}, preprints={preprint_count}). "
                "Target venue guides calibrate review rigor and manuscript formatting ONLY — never literature search scope. "
                "Run `easyaris lit brief` for a venue-blind search across other conferences, peer-reviewed journals, workshops, and preprints "
                "(e.g. arXiv, OpenReview, bioRxiv, medRxiv, chemRxiv, SSRN, IACR ePrint, HAL)."
            )
        elif denom_pub >= 5 and r_target > 0.40 and not has_justification:
            target_concentration_bias = True
            warnings.append(
                f"Potential target-venue concentration bias: R_target={r_target:.2f} (>0.40, H_venue={h_venue:.2f}) — "
                f"{target_matches}/{denom_pub} known-venue papers come from {t_disp!r}. "
                "Run supplementary venue-blind retrieval (`easyaris lit brief --role cross_domain_scout`) or document an evidence-backed concentration justification via `easyaris lit audit --justify-concentration`."
            )

    if query_total >= 4 and query_venue_leak_count >= 2 and query_venue_leak_rate > 0.25:
        query_venue_bias = True
        warnings.append(
            f"Query-level venue bias detected: {query_venue_leak_count}/{query_total} ({query_venue_leak_rate:.0%}) "
            f"logged queries explicitly embedded target venue {t_disp!r}. Re-run venue-blind queries from `literature/search/retrieval_brief.md`."
        )

    if stale_novelty_ids:
        warnings.append(
            f"Stale novelty assessments require incremental refresh: {', '.join(stale_novelty_ids)}."
        )

    return (
        {
            "target_venue_id": target_venue_id,
            "target_venue_label": target_venue_label,
            "single_venue_tunnel_vision": tunnel_vision,
            "target_venue_concentration_bias": target_concentration_bias,
            "query_venue_bias": query_venue_bias,
            "r_target": r_target,
            "r_largest": r_largest,
            "h_venue": h_venue,
            "query_venue_leak_rate": query_venue_leak_rate,
            "stale_novelty_assessments": stale_novelty_ids,
            "target_venue_matches": target_matches,
            "other_venue_count": other_venue_count,
            "preprint_count": preprint_count,
            "unknown_venue_count": unknown_venue_count,
            "distinct_venues": distinct_venues,
        },
        warnings,
    )


def validate_literature(workspace: Path) -> dict[str, Any]:
    """Validate literature/ledger.jsonl, venue diversity, and cross-check citations used in manuscript/."""
    lit_path = ws_path(workspace, "literature") / "ledger.jsonl"
    errors: list[str] = []
    warnings: list[str] = []

    entries: list[dict[str, Any]] = []
    if lit_path.exists():
        try:
            entries = read_jsonl(lit_path)
        except ValueError as exc:
            errors.append(str(exc))

    by_key: dict[str, dict[str, Any]] = {}
    for idx, entry in enumerate(entries, start=1):
        key = entry.get("cite_key")
        if not isinstance(key, str) or not key.strip():
            errors.append(f"literature/ledger.jsonl line {idx}: missing cite_key")
            continue
        if key in by_key:
            errors.append(f"literature/ledger.jsonl: duplicate cite_key {key!r}")
        by_key[key] = entry
        for req in ("title", "authors", "year", "verification_status"):
            if req not in entry:
                errors.append(f"Literature {key}: missing required field {req!r}")
        v_stat = entry.get("verification_status")
        if v_stat not in VALID_LIT_STATUSES:
            errors.append(f"Literature {key}: invalid verification_status {v_stat!r}")

    diversity_info, diversity_warnings = _audit_literature_venue_diversity(workspace, entries)
    warnings.extend(diversity_warnings)

    # Cross-check citations in manuscript/*.tex
    manuscript_dir = ws_path(workspace, "manuscript")
    cited_keys: set[str] = set()
    if manuscript_dir.exists():
        for tex_file in sorted(manuscript_dir.rglob("*.tex")):
            # Ignore standalone figure sources unless they cite
            text = tex_file.read_text(encoding="utf-8", errors="replace")
            for line_no, line in enumerate(text.splitlines(), start=1):
                stripped = line.split("%", 1)[0]
                for match in CITE_CMD_RE.finditer(stripped):
                    keys = [k.strip() for k in match.group(1).split(",") if k.strip()]
                    is_theorem_cmp = bool(THEOREM_COMPARE_HINTS.search(stripped))
                    for k in keys:
                        cited_keys.add(k)
                        if k not in by_key:
                            errors.append(
                                f"{tex_file.relative_to(workspace)}:{line_no}: "
                                f"citation {k!r} missing from literature/ledger.jsonl"
                            )
                        else:
                            v_stat = by_key[k].get("verification_status")
                            if v_stat == "unverified":
                                errors.append(
                                    f"{tex_file.relative_to(workspace)}:{line_no}: "
                                    f"citation {k!r} is marked 'unverified' in literature/ledger.jsonl"
                                )
                            elif v_stat == "abstract_only" and is_theorem_cmp:
                                errors.append(
                                    f"{tex_file.relative_to(workspace)}:{line_no}: "
                                    f"citation {k!r} is 'abstract_only' but cited in a theorem/comparison context"
                                )
                            elif v_stat == "abstract_only":
                                warnings.append(
                                    f"{tex_file.relative_to(workspace)}:{line_no}: "
                                    f"citation {k!r} is 'abstract_only'; verify full text before making detailed comparisons"
                                )

    return {
        "count": len(entries),
        "cited_keys_in_manuscript": sorted(cited_keys),
        **diversity_info,
        "errors": errors,
        "warnings": warnings,
    }


def validate_reviews(workspace: Path) -> dict[str, Any]:
    """Validate reviews/*.json and collect open blocker issues."""
    reviews_dir = ws_path(workspace, "reviews")
    errors: list[str] = []
    warnings: list[str] = []
    open_blockers: list[dict[str, Any]] = []
    pending_panel_reviews: list[str] = []
    count = 0

    if reviews_dir.exists():
        for rev_file in sorted(reviews_dir.glob("*.json")):
            count += 1
            try:
                rev = load_json(rev_file)
            except Exception as exc:
                errors.append(f"{rev_file.name}: invalid JSON ({exc})")
                continue
            for req in ("review_id", "round", "reviewer_role", "verdict", "issues"):
                if req not in rev:
                    errors.append(f"{rev_file.name}: missing required field {req!r}")
            if rev.get("verdict") not in VALID_REVIEW_VERDICTS:
                errors.append(f"{rev_file.name}: invalid verdict {rev.get('verdict')!r}")
            if (
                rev.get("verdict") == "pending_panel_review"
                or rev.get("qualitative_review_status") in ("pending_panel_review", "in_progress")
            ):
                pending_panel_reviews.append(str(rev.get("review_id", rev_file.stem)))
            if "simulated_score" in rev or rev.get("simulated_score_disallowed") is False:
                warnings.append(
                    f"{rev_file.name}: contains simulated reviewer score metadata; "
                    "simulated scores are strictly ignored by hard verification gates"
                )
            issues = rev.get("issues") or []
            if not isinstance(issues, list):
                errors.append(f"{rev_file.name}: 'issues' must be a list")
                continue
            for iss in issues:
                sev = iss.get("severity")
                st = iss.get("status")
                if sev not in VALID_ISSUE_SEVERITIES:
                    errors.append(f"{rev_file.name}: invalid issue severity {sev!r}")
                if st not in VALID_ISSUE_STATUSES:
                    errors.append(f"{rev_file.name}: invalid issue status {st!r}")
                if sev == "blocker" and st == "open":
                    open_blockers.append(
                        {
                            "review_id": rev.get("review_id", rev_file.stem),
                            "issue_id": iss.get("issue_id", "unknown"),
                            "target_claim_id": iss.get("target_claim_id"),
                            "summary": iss.get("summary", ""),
                        }
                    )

    return {
        "count": count,
        "open_blockers": open_blockers,
        "pending_panel_reviews": pending_panel_reviews,
        "errors": errors,
        "warnings": warnings,
    }


def validate_decisions(workspace: Path) -> dict[str, Any]:
    decisions_dir = ws_path(workspace, "decisions")
    errors: list[str] = []
    count = 0
    if decisions_dir.exists():
        for dec_file in sorted(decisions_dir.glob("*.json")):
            count += 1
            try:
                dec = load_json(dec_file)
            except Exception as exc:
                errors.append(f"{dec_file.name}: invalid JSON ({exc})")
                continue
            for req in ("decision_id", "round", "decision_type", "rationale"):
                if req not in dec:
                    errors.append(f"{dec_file.name}: missing required field {req!r}")
            if dec.get("decision_type") not in VALID_DECISION_TYPES:
                errors.append(f"{dec_file.name}: invalid decision_type {dec.get('decision_type')!r}")
    return {"count": count, "errors": errors, "warnings": []}


def validate_runs(workspace: Path) -> dict[str, Any]:
    runs_dir = ws_path(workspace, "runs")
    errors: list[str] = []
    warnings: list[str] = []
    recorded_count = 0
    invalid_runs: list[str] = []
    unrecorded_runs: list[str] = []

    if runs_dir.exists():
        for child in sorted(runs_dir.iterdir()):
            if not child.is_dir():
                continue
            manifest_path = child / RUN_MANIFEST_FILENAME
            legacy_manifest = child / "manifest.json"
            if manifest_path.exists():
                recorded_count += 1
                res = verify_run(child)
                if not res["ok"]:
                    invalid_runs.append(child.name)
                    for err in res["errors"]:
                        errors.append(f"Run {child.name}: {err}")
                for w in res.get("warnings", []):
                    warnings.append(f"Run {child.name}: {w}")
            elif legacy_manifest.exists():
                try:
                    m = load_json(legacy_manifest)
                    if not isinstance(m, dict) or "run_id" not in m:
                        errors.append(f"{child.name}/manifest.json: missing run_id")
                except Exception as exc:
                    errors.append(f"{child.name}/manifest.json: invalid JSON ({exc})")
                unrecorded_runs.append(child.name)
                warnings.append(
                    f"Run {child.name} has legacy manifest.json; record with `easyaris run record` ({RUN_MANIFEST_FILENAME})"
                )
            else:
                unrecorded_runs.append(child.name)
                warnings.append(f"Run {child.name} has no {RUN_MANIFEST_FILENAME} yet")

    return {
        "recorded_count": recorded_count,
        "invalid_runs": invalid_runs,
        "unrecorded_runs": unrecorded_runs,
        "errors": errors,
        "warnings": warnings,
    }


def validate_workspace(
    workspace: str | Path,
    propagate_stale: bool = False,
) -> dict[str, Any]:
    """Run all workspace validations and return a consolidated audit report."""
    ws = Path(workspace).resolve()
    config_errors: list[str] = []
    research_yaml = ws / "research.yaml"
    if research_yaml.exists():
        try:
            cfg = load_yaml_file(research_yaml)
            for req in ("project_id", "mode"):
                if req not in cfg:
                    config_errors.append(f"research.yaml: missing required key {req!r}")
            if "domain_id" not in cfg and "domain_profile" not in cfg:
                config_errors.append("research.yaml: missing required key 'domain_id'")
        except Exception as exc:
            config_errors.append(f"research.yaml: parse error ({exc})")

    config_warnings: list[str] = []
    state_json = ws_path(ws, "state")
    if state_json.exists():
        try:
            st = load_json(state_json)
            from _common import SKILL_DIR  # local import avoids import-order fragility

            cdir_raw = st.get("custom_registry_dir")
            cdir_path = (
                (Path(cdir_raw) if Path(cdir_raw).is_absolute() else (ws / cdir_raw))
                if cdir_raw
                else None
            )
            for g in st.get("mode_guides") or []:
                gp = Path(g)
                candidates = [gp] if gp.is_absolute() else [ws / gp, SKILL_DIR / gp]
                if cdir_path is not None and not gp.is_absolute():
                    candidates.append(cdir_path / gp)
                if not any(cand.is_file() for cand in candidates):
                    config_warnings.append(f"state.json: mode_guide file not found on disk: {g!r}")
        except Exception as exc:
            config_errors.append(f"state.json: parse error ({exc})")

    claims_res = validate_claims(ws, propagate_stale=propagate_stale)
    lit_res = validate_literature(ws)
    rev_res = validate_reviews(ws)
    dec_res = validate_decisions(ws)
    runs_res = validate_runs(ws)
    hygiene_res = audit_workspace_hygiene(ws)

    all_errors = (
        config_errors
        + claims_res["errors"]
        + lit_res["errors"]
        + rev_res["errors"]
        + dec_res["errors"]
        + runs_res["errors"]
    )
    all_warnings = (
        config_warnings
        + claims_res["warnings"]
        + lit_res["warnings"]
        + rev_res["warnings"]
        + dec_res["warnings"]
        + runs_res["warnings"]
    )

    return {
        "ok": len(all_errors) == 0,
        "workspace": str(ws),
        "layout_version": detect_workspace_layout(ws),
        "claims": claims_res,
        "literature": lit_res,
        "reviews": rev_res,
        "decisions": dec_res,
        "runs": runs_res,
        "hygiene": hygiene_res,
        "errors": all_errors,
        "warnings": all_warnings,
    }


def main(argv: list[str] | None = None) -> int:
    from _common import resolve_workspace

    parser = argparse.ArgumentParser(
        description="Validate autoresearch workspace ledgers, schemas, run manifests, and stale claim DAG."
    )
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None, help="Target workspace path")
    parser.add_argument(
        "--propagate-stale",
        action="store_true",
        help="Automatically mark downstream dependent claims stale when upstream versions/statuses change",
    )
    parser.add_argument(
        "--fail-on-stale",
        action="store_true",
        help="Return non-zero exit code if any claim is marked stale",
    )
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    report = validate_workspace(ws, propagate_stale=args.propagate_stale)
    print(json.dumps(report, indent=2, ensure_ascii=False))

    failed = not report["ok"]
    if args.fail_on_stale and report["claims"]["stale_claims"]:
        failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
