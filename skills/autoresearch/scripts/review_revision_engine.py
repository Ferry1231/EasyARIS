#!/usr/bin/env python3
"""Domain-routed independent paper/research review, 3-mode project-wide revision, and multi-round loop.

Implements three tightly integrated capabilities (Python 3.10+ stdlib only):
1. Independent paper/research-grade review (`peer-review`):
   - Automatically routes review criteria & rubrics to the workspace's active domain (24 built-in
     or auto-customized) and target conference/journal (97 built-in or custom).
   - Audits complete project deliverables (plans, literature, claims, proofs, code, experiment runs,
     manuscript, and release artifacts) using bias-stripped handoff packets.
   - Emits schema-valid `reviews/PEER_REV-*.json` plus scholarly Markdown Review Reports.
2. Project-wide revision (`revise`) — across the entire research project, not just manuscript prose:
   - Mode A (`internal`): revise the whole project from the internal independent review (Feature 1).
   - Mode B (`external-prompt` + `import`): export a self-contained, bias-stripped External Model
     Review Prompt (`EXT_PROMPT-*.md`) and import the external model's review (`EXT_REV-*.json`).
   - Mode C (`external`): directly ingest an external review (file or text) and build a full
     project-wide revision plan & backtrack routing across scope/literature/proofs/experiments/writing.
3. Configurable multi-round review/revision loop (`review-loop`):
   - Default 5 rounds (user-customizable per workspace or per run).
   - Uses Feature 1's internal independent review by default across rounds.
   - Emits a Review Report after every round and pauses cleanly so the user can manually stop or
     continue remaining rounds.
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
    SKILL_DIR,
    append_event,
    atomic_write_json,
    atomic_write_text,
    load_json,
    read_jsonl,
    resolve_workspace,
    utc_now,
    ws_path,
    ws_rel,
)
from run_recorder import RUN_MANIFEST_FILENAME  # noqa: E402
from catalog_manager import load_catalog, resolve_guide_file  # noqa: E402
from handoff_builder import (  # noqa: E402
    HYPE_PATTERNS,
    sanitize_structure,
    strip_bias_from_text,
)
from ledger_validator import (  # noqa: E402
    VALID_ISSUE_SEVERITIES,
    VALID_ISSUE_STATUSES,
    VALID_REVIEW_VERDICTS,
    validate_workspace,
)
from mode_router import infer_research_config  # noqa: E402
from paper_auditor import audit_paper  # noqa: E402
from review_personas import (  # noqa: E402
    DEFAULT_PANEL_PRESET,
    REVIEWER_PERSONAS,
    VALID_EXECUTION_MODES,
    VALID_PANEL_PRESETS,
    format_panel_synthesis_md,
    get_persona_spec,
    render_persona_mandate_md,
    resolve_panel_personas,
    synthesize_panel_findings,
)
from state_manager import (  # noqa: E402
    ALLOWED_TRANSITIONS,
    STATES,
    load_state,
    record_decision,
    save_state,
    transition_state,
    write_checkpoint,
)

DEFAULT_REVIEW_REVISION_ROUNDS = 5

THEORY_MATH_DOMAINS = {
    "mathematics",
    "algorithms-learning-theory",
    "formal-methods",
    "numerical-analysis",
    "cryptography-security",
    "operations-research",
    "control-theory",
    "information-theory-communications",
}

SYSTEMS_ENGINEERING_DOMAINS = {
    "computer-systems",
    "data-mining-databases",
    "pl-software-engineering",
    "eda-architecture",
    "computer-graphics",
    "robotics-engineering",
}

EMPIRICAL_AI_DOMAINS = {
    "artificial-intelligence",
}

NATURAL_LIFE_SCIENCES_DOMAINS = {
    "physics",
    "chemistry-materials",
    "computational-biology-medicine",
    "computational-neuroscience",
    "earth-space-sciences",
}

STATS_ECON_SOCIAL_DOMAINS = {
    "statistics-causal-inference",
    "computational-economics",
    "computational-finance",
    "computational-social-science",
}

# Project layers ordered from deepest upstream impact to downstream presentation
PROJECT_LAYER_ORDER = (
    "problem_scope",
    "literature",
    "theory_proofs",
    "experiments_baselines",
    "code_runs",
    "manuscript_figures",
)

LAYER_TO_BACKTRACK_STATE = {
    "literature": "SCOUT",
    "problem_scope": "SPECIFY",
    "theory_proofs": "EXECUTE",
    "experiments_baselines": "EXECUTE",
    "code_runs": "VERIFY",
    "manuscript_figures": "POLISH_WHOLE",
}

LAYER_LABELS = {
    "problem_scope": "Problem Formulation, Definitions & Scope (SPECIFY)",
    "literature": "Literature Coverage, Citations & Novelty (SCOUT)",
    "theory_proofs": "Theoretical Soundness, Proofs & Counterexample Checks (EXECUTE / VERIFY)",
    "experiments_baselines": "Experiments, Baselines, Ablations & Statistical Rigor (EXECUTE / VERIFY)",
    "code_runs": "Code Reproducibility, Run Logs & Artifacts (EXECUTE / VERIFY)",
    "manuscript_figures": "Manuscript Structure, Figures, Typography & Venue Fit (WRITE_MODULAR / POLISH_WHOLE)",
}

STATE_DEPTH_PRIORITY = {
    "SCOUT": 1,
    "SELECT": 2,
    "SPECIFY": 3,
    "RED_TEAM": 4,
    "EXECUTE": 5,
    "VERIFY": 6,
    "DECIDE": 7,
    "WRITE_MODULAR": 8,
    "POLISH_WHOLE": 9,
}


def _resolve_custom_dir(ws: Path, state: dict[str, Any]) -> Path | None:
    rel = state.get("custom_registry_dir")
    if rel:
        p = Path(rel)
        if not p.is_absolute():
            p = (ws / p).resolve()
        if p.exists():
            return p
    default_ws_custom = ws / ".autoresearch" / "custom_registry"
    if default_ws_custom.exists():
        return default_ws_custom
    return None


def _classify_domain_family(domain_id: str) -> str:
    if domain_id in THEORY_MATH_DOMAINS:
        return "theory_math"
    if domain_id in SYSTEMS_ENGINEERING_DOMAINS:
        return "systems_engineering"
    if domain_id in EMPIRICAL_AI_DOMAINS:
        return "empirical_ai_ml"
    if domain_id in NATURAL_LIFE_SCIENCES_DOMAINS:
        return "natural_life_sciences"
    if domain_id in STATS_ECON_SOCIAL_DOMAINS:
        return "stats_econ_social"
    return "custom_hybrid"


def _default_dimensions_for_family(family: str) -> list[dict[str, str]]:
    if family == "theory_math":
        return [
            {
                "dimension": "Soundness & Proof Completeness",
                "weight": "critical",
                "criteria": "Every quantifier, edge case, regularity condition, and proof step must be airtight with explicit proof artifacts and zero unverified leaps.",
            },
            {
                "dimension": "Counterexample Resistance & Sharpness",
                "weight": "critical",
                "criteria": "Test boundary/degenerate cases; compare bounds against known lower bounds and trivial constructions.",
            },
            {
                "dimension": "Originality & Literature Positioning",
                "weight": "high",
                "criteria": "Theorem-level comparisons must cite verified full-text prior work and clearly separate new techniques from known corollaries.",
            },
            {
                "dimension": "Symbolic / Numerical Verification",
                "weight": "medium",
                "criteria": "Independent symbolic or finite-instance checks must agree with analytical formulas and remain reproducible.",
            },
            {
                "dimension": "Notation & Archival Clarity",
                "weight": "medium",
                "criteria": "Consistent symbols, self-contained theorem statements, and transparent assumptions/limitations.",
            },
        ]
    if family == "systems_engineering":
        return [
            {
                "dimension": "Systems Problem & Bottleneck Realism",
                "weight": "critical",
                "criteria": "Workload, latency/throughput/memory bottlenecks, and hardware constraints must be realistic and explicitly modeled.",
            },
            {
                "dimension": "Fairness of Baselines & End-to-End Evaluation",
                "weight": "critical",
                "criteria": "Compare against tuned production/SOTA baselines under identical hardware, budgets, and tail-latency (p95/p99) metrics.",
            },
            {
                "dimension": "Ablations, Overhead & Scaling Analysis",
                "weight": "high",
                "criteria": "Break down component contributions, memory/compute overhead, sensitivity, and failure modes.",
            },
            {
                "dimension": "Artifact & Benchmark Reproducibility",
                "weight": "high",
                "criteria": "All benchmark runs must record reproducible commands, configs, scripts, and raw metrics.",
            },
            {
                "dimension": "Presentation, Architecture Diagrams & Page Budget",
                "weight": "medium",
                "criteria": "Clear system architecture figures, exact tables matching recorded runs, and adherence to venue page limits.",
            },
        ]
    if family == "empirical_ai_ml":
        return [
            {
                "dimension": "Originality & Scientific Hypothesis",
                "weight": "high",
                "criteria": "Clear, falsifiable research hypothesis rather than ad-hoc engineering; distinguish genuinely new mechanisms from prompt/hyperparameter tuning.",
            },
            {
                "dimension": "Experimental Rigor, Baselines & Error Bars",
                "weight": "critical",
                "criteria": "Strong, fairly tuned baselines, multiple seeds/confidence intervals, leakage checks, and compute-matched comparisons.",
            },
            {
                "dimension": "Ablations & Failure-Mode / Limitation Analysis",
                "weight": "critical",
                "criteria": "Isolate where gains come from, test stress/OOD cases, and honestly document failure cases and compute costs.",
            },
            {
                "dimension": "Theoretical Claims vs. Empirical Evidence Alignment",
                "weight": "high",
                "criteria": "Ensure manuscript text never overclaims empirical trends as proved theorems; every claim must trace to recorded runs or verified proofs.",
            },
            {
                "dimension": "Reproducibility, Citations & Venue Guidelines",
                "weight": "medium",
                "criteria": "Verified citations, reproducible artifacts, legible publication-grade figures, and venue page-limit compliance.",
            },
        ]
    if family == "natural_life_sciences":
        return [
            {
                "dimension": "Physical / Biological / Mechanistic Validity",
                "weight": "critical",
                "criteria": "Verify conservation laws, invariances, domain constraints, and mechanistic plausibility against real scientific principles.",
            },
            {
                "dimension": "Data Splitting, Leakage & Generalization Controls",
                "weight": "critical",
                "criteria": "Prevent train/test leakage (e.g., sequence homology, scaffold, spatial/temporal splits) and verify out-of-distribution robustness.",
            },
            {
                "dimension": "Uncertainty Quantification & Calibration",
                "weight": "high",
                "criteria": "Report statistical uncertainty, sensitivity to simulation/solver tolerances, and boundary conditions.",
            },
            {
                "dimension": "Scope Boundaries & Honest Limitations",
                "weight": "high",
                "criteria": "Explicitly state computational vs. experimental/wet-lab/clinical boundaries without overclaiming.",
            },
            {
                "dimension": "Reproducibility & Domain Figure Standards",
                "weight": "medium",
                "criteria": "Reproducible simulation outputs, verified references, and crisp domain-standard figures with proper units.",
            },
        ]
    if family == "stats_econ_social":
        return [
            {
                "dimension": "Identification, Assumptions & Estimand Clarity",
                "weight": "critical",
                "criteria": "Explicitly define target estimands, equilibrium/identification assumptions, and test sensitivity to assumption violations.",
            },
            {
                "dimension": "Theoretical Guarantees & Finite-Sample Calibration",
                "weight": "critical",
                "criteria": "Verify consistency/asymptotics/equilibria proofs AND finite-sample coverage, bias, and robustness checks.",
            },
            {
                "dimension": "Empirical / Simulation Baselines & Placebo Tests",
                "weight": "high",
                "criteria": "Include strong domain baselines, placebo/falsification checks, and out-of-sample validation.",
            },
            {
                "dimension": "Reproducibility & Data/Code Integrity",
                "weight": "high",
                "criteria": "Recorded reproducible runs, transparent preprocessing, and verified full-text citations.",
            },
            {
                "dimension": "Scholarly Exposition & Limitations",
                "weight": "medium",
                "criteria": "Clear separation of causal vs. associational claims, policy/market caveats, and venue formatting.",
            },
        ]
    return [
        {
            "dimension": "Domain Rigor & Mandatory Verification Gates",
            "weight": "critical",
            "criteria": "Satisfy every domain-specific verification gate, assumption check, and falsification test in the active domain guide.",
        },
        {
            "dimension": "Originality & Baseline Fairness",
            "weight": "critical",
            "criteria": "Demonstrate clear improvement or insight over strong, well-calibrated domain baselines.",
        },
        {
            "dimension": "Evidence Traceability & Reproducibility",
            "weight": "high",
            "criteria": "Every claim in the manuscript must map cleanly to verified proofs, recorded experimental runs, and verified citations.",
        },
        {
            "dimension": "Limitations & Honest Scope Boundaries",
            "weight": "high",
            "criteria": "Document failure modes, assumptions, negative findings, and external dependencies transparently.",
        },
        {
            "dimension": "Venue Fit, Figures & Writing Quality",
            "weight": "medium",
            "criteria": "Conform to the target venue's structure, page budget, figure standards, and review criteria.",
        },
    ]


def _read_guide_excerpt(path: Path | None, max_chars: int = 2400) -> str:
    if path is None or not path.is_file():
        return ""
    txt = path.read_text(encoding="utf-8", errors="replace").strip()
    if len(txt) <= max_chars:
        return txt
    return txt[:max_chars].rstrip() + "\n... (truncated)"


def resolve_review_rubric(
    workspace: str | Path,
    *,
    domain_override: str | None = None,
    venue_override: str | None = None,
    prompt_override: str | None = None,
) -> dict[str, Any]:
    """Automatically route and assemble domain + venue calibrated paper/research review criteria."""
    ws = Path(workspace).resolve()
    state = load_state(ws)
    custom_dir = _resolve_custom_dir(ws, state)
    cat = load_catalog(custom_dir=custom_dir)

    routed_from = "workspace_state"
    domain_id = domain_override or state.get("domain_id") or state.get("domain_profile") or "artificial-intelligence"
    venue_id = venue_override if venue_override is not None else state.get("venue_id")

    if prompt_override:
        inferred = infer_research_config(
            prompt_override,
            domain_id=domain_override,
            venue_id=venue_override,
            custom_dir=custom_dir,
            auto_create_custom=False,
        )
        domain_id = domain_override or inferred.get("domain_id") or domain_id
        venue_id = venue_override or inferred.get("venue_id") or venue_id
        routed_from = "prompt_override"
    elif domain_override or venue_override:
        routed_from = "explicit_override"

    # If a venue override belongs to a known domain and domain was not explicitly forced, align domain
    if venue_id and venue_id in cat["venues"] and not domain_override and not state.get("domain_id"):
        domain_id = cat["venues"][venue_id]["domain_id"]

    # Normalize legacy domain_profile values (e.g. "ml-theory-ot", "math-theory") when absent from catalog
    legacy_domain_map = {
        "ml-theory-ot": "operations-research",
        "math-theory": "mathematics",
        "math_theory": "mathematics",
        "ml-empirical": "artificial-intelligence",
        "ml_empirical": "artificial-intelligence",
        "systems-algorithms": "computer-systems",
        "systems_algorithms": "computer-systems",
    }
    if domain_id not in cat["domains"] and domain_id.lower() in legacy_domain_map:
        domain_id = legacy_domain_map[domain_id.lower()]

    dom_meta = cat["domains"].get(domain_id)
    ven_meta = cat["venues"].get(venue_id) if venue_id else None

    # Fallback to domain's default venue metadata only for guidance reference if none selected
    fallback_venue_note = None
    if ven_meta is None and dom_meta and dom_meta.get("default_venue") and not venue_id:
        fallback_venue_note = f"No target venue set in workspace; using domain defaults (typical flagship: {dom_meta['default_venue']})."

    family = _classify_domain_family(domain_id)
    dimensions = _default_dimensions_for_family(family)

    domain_guide_path = resolve_guide_file(dom_meta) if dom_meta else None
    venue_guide_path = resolve_guide_file(ven_meta) if ven_meta else None

    return {
        "routed_from": routed_from,
        "domain_id": domain_id,
        "domain_name_en": dom_meta["name_en"] if dom_meta else domain_id,
        "domain_name_zh": dom_meta.get("name_zh", domain_id) if dom_meta else domain_id,
        "domain_family": family,
        "domain_source": dom_meta.get("source", "builtin") if dom_meta else "unknown",
        "research_paradigm": dom_meta.get("research_paradigm", "") if dom_meta else "",
        "primary_artifacts": list(dom_meta.get("primary_artifacts", [])) if dom_meta else [],
        "mandatory_gates": list(dom_meta.get("mandatory_gates", [])) if dom_meta else [],
        "baseline_and_falsification_rules": list(dom_meta.get("baseline_and_falsification_rules", [])) if dom_meta else [],
        "writing_and_figure_norms": list(dom_meta.get("writing_and_figure_norms", [])) if dom_meta else [],
        "scope_boundaries": dom_meta.get("scope_boundaries", "") if dom_meta else "",
        "venue_id": venue_id,
        "venue_name": ven_meta["name"] if ven_meta else (venue_id or "Generic Research Preprint"),
        "venue_short_name": ven_meta["short_name"] if ven_meta else (venue_id or "Preprint"),
        "venue_type": ven_meta.get("venue_type", "preprint") if ven_meta else "preprint",
        "typical_page_limit": ven_meta.get("typical_page_limit") if ven_meta else None,
        "review_style": ven_meta.get("review_style", "double-blind-refereed") if ven_meta else "independent-refereed",
        "venue_focus": ven_meta.get("focus", "") if ven_meta else "",
        "acceptance_bar": ven_meta.get("acceptance_bar", "") if ven_meta else "",
        "research_emphasis": ven_meta.get("research_emphasis", "") if ven_meta else "",
        "writing_style": ven_meta.get("writing_style", "") if ven_meta else "",
        "common_rejections": list(ven_meta.get("common_rejections", [])) if ven_meta else [],
        "artifact_policy": ven_meta.get("artifact_policy", "") if ven_meta else "",
        "fallback_venue_note": fallback_venue_note,
        "dimensions": dimensions,
        "domain_guide_path": str(domain_guide_path) if domain_guide_path and domain_guide_path.is_file() else None,
        "venue_guide_path": str(venue_guide_path) if venue_guide_path and venue_guide_path.is_file() else None,
        "domain_guide_excerpt": _read_guide_excerpt(domain_guide_path, max_chars=1800),
        "venue_guide_excerpt": _read_guide_excerpt(venue_guide_path, max_chars=1800),
    }


def classify_issue_layer(text: str, category: str = "") -> str:
    """Map a review issue into its primary project-wide layer (not just writing)."""
    blob = f"{category} {text}".lower()
    if any(k in blob for k in ("broken_run", "unrecorded_run", "run_manifest", "missing output")):
        return "code_runs"
    if any(
        k in blob
        for k in (
            "theorem",
            "lemma",
            "proof",
            "proposition",
            "corollary",
            "counterexample",
            "bound",
            "convergence",
            "derivation",
            "quantifier",
            "unproved",
            "unverified theorem",
            "定理",
            "引理",
            "证明",
            "反例",
            "推导",
            "上界",
            "下界",
        )
    ):
        return "theory_proofs"
    if any(
        k in blob
        for k in (
            "baseline",
            "ablation",
            "experiment",
            "benchmark",
            "dataset",
            "metric",
            "error bar",
            "statistical",
            "variance",
            "latency",
            "throughput",
            "memory",
            "leakage",
            "ood",
            "multi-seed",
            "实验",
            "基线",
            "消融",
            "数据集",
            "指标",
            "误差",
            "多种子",
        )
    ):
        return "experiments_baselines"
    if any(
        k in blob
        for k in (
            "reproducib",
            "run_manifest",
            "script",
            "code",
            "bug",
            "crash",
            "seed",
            "artifact",
            "代码",
            "复现",
            "脚本",
            "运行记录",
        )
    ):
        return "code_runs"
    if any(
        k in blob
        for k in (
            "citation",
            "reference",
            "literature",
            "related work",
            "prior work",
            "novelty",
            "abstract_only",
            "unverified",
            "cite",
            "preprint",
            "arxiv",
            "tunnel vision",
            "文献",
            "引用",
            "新颖",
            "相关工作",
            "预印本",
        )
    ):
        return "literature"
    if any(
        k in blob
        for k in (
            "assumption",
            "definition",
            "problem formulation",
            "scope",
            "stale",
            "research question",
            "hypothesis",
            "estimand",
            "假设",
            "定义",
            "问题设定",
            "范围",
            "过期",
        )
    ):
        return "problem_scope"
    if any(
        k in blob
        for k in (
            "figure",
            "table",
            "caption",
            "typo",
            "latex",
            "page limit",
            "writing",
            "clarity",
            "notation",
            "abstract",
            "introduction",
            "formatting",
            "overfull",
            "图表",
            "排版",
            "写作",
            "页数",
            "符号",
            "摘要",
        )
    ):
        return "manuscript_figures"
    return "experiments_baselines"


def _collect_full_deliverables_snapshot(ws: Path, rubric: dict[str, Any]) -> dict[str, Any]:
    """Collect stripped, verifiable snapshot of all workspace deliverables for independent review."""
    state = load_state(ws)
    strip_counter = {"stripped_fields": 0, "stripped_phrases": 0}

    claims = sanitize_structure(read_jsonl(ws_path(ws, "claims") / "ledger.jsonl"), strip_counter)
    literature = sanitize_structure(read_jsonl(ws_path(ws, "literature") / "ledger.jsonl"), strip_counter)

    plans: list[dict[str, Any]] = []
    plans_dir = ws_path(ws, "plans")
    if plans_dir.exists():
        for pf in sorted(plans_dir.glob("*.json")):
            try:
                plans.append(sanitize_structure(load_json(pf), strip_counter))
            except Exception:
                continue

    proofs: list[dict[str, Any]] = []
    proofs_dir = ws / "proofs"
    if proofs_dir.exists():
        for pf in sorted(proofs_dir.rglob("*")):
            if pf.is_file() and not pf.name.startswith("."):
                raw_text = pf.read_text(encoding="utf-8", errors="replace")
                clean_text, hits = strip_bias_from_text(raw_text[:1500])
                strip_counter["stripped_phrases"] += hits
                proofs.append(
                    {
                        "path": pf.relative_to(ws).as_posix(),
                        "size_bytes": pf.stat().st_size,
                        "excerpt": clean_text[:800],
                    }
                )

    src_files: list[dict[str, Any]] = []
    src_dir = ws / "src"
    if src_dir.exists():
        for sf in sorted(src_dir.rglob("*")):
            if sf.is_file() and not sf.name.startswith(".") and "__pycache__" not in sf.parts:
                src_files.append(
                    {
                        "path": sf.relative_to(ws).as_posix(),
                        "size_bytes": sf.stat().st_size,
                    }
                )

    runs_info: list[dict[str, Any]] = []
    runs_dir = ws_path(ws, "runs")
    if runs_dir.exists():
        for child in sorted(runs_dir.iterdir()):
            if not child.is_dir():
                continue
            manifest_path = child / RUN_MANIFEST_FILENAME
            recorded = manifest_path.is_file()
            run_command = ""
            run_status = "unrecorded"
            if recorded:
                try:
                    rmeta = load_json(manifest_path)
                    run_command = str(rmeta.get("command") or "")
                    run_status = str(rmeta.get("status") or "completed")
                except Exception:
                    run_status = "corrupted"
            metrics = None
            mp = child / "metrics.json"
            if mp.is_file():
                try:
                    metrics = sanitize_structure(load_json(mp), strip_counter)
                except Exception:
                    metrics = None
            runs_info.append(
                {
                    "run_id": child.name,
                    "recorded": recorded,
                    "status": run_status,
                    "command": run_command,
                    "metrics": metrics,
                }
            )

    manuscript_files: list[str] = []
    manuscript_abstract = ""
    manuscript_sections: list[str] = []
    manuscript_dir = ws / "manuscript"
    if manuscript_dir.exists():
        for mf in sorted(manuscript_dir.rglob("*")):
            if mf.is_file() and not mf.name.startswith("."):
                rel = mf.relative_to(ws).as_posix()
                manuscript_files.append(rel)
                if mf.suffix.lower() == ".tex":
                    txt = mf.read_text(encoding="utf-8", errors="replace")
                    if not manuscript_abstract:
                        m_abs = re.search(
                            r"\\begin\{abstract\}(.*?)\\end\{abstract\}", txt, flags=re.DOTALL
                        )
                        if m_abs:
                            clean_abs, hits = strip_bias_from_text(m_abs.group(1).strip())
                            strip_counter["stripped_phrases"] += hits
                            manuscript_abstract = clean_abs[:1400]
                    for sec in re.findall(r"\\section\*?\{([^}]+)\}", txt):
                        if sec not in manuscript_sections:
                            manuscript_sections.append(sec)

    release_files: list[str] = []
    release_dir = ws / "release"
    if release_dir.exists():
        release_files = sorted(
            rf.relative_to(ws).as_posix()
            for rf in release_dir.rglob("*")
            if rf.is_file() and not rf.name.startswith(".")
        )

    # Deterministic full-workspace integrity & paper audit
    ws_audit = validate_workspace(ws, propagate_stale=False)
    paper_audit = None
    if any(f.endswith(".tex") for f in manuscript_files):
        paper_audit = audit_paper(
            workspace=ws,
            page_limit=rubric.get("typical_page_limit") or state.get("page_limit"),
        )

    return {
        "project_id": state.get("project_id"),
        "title": state.get("title"),
        "research_request": state.get("research_request"),
        "current_state": state.get("current_state"),
        "round": state.get("round", 0),
        "plans": plans,
        "claims": claims,
        "literature": literature,
        "proofs": proofs,
        "src_files": src_files,
        "runs": runs_info,
        "manuscript_files": manuscript_files,
        "manuscript_abstract": manuscript_abstract,
        "manuscript_sections": manuscript_sections,
        "release_files": release_files,
        "workspace_audit": ws_audit,
        "paper_audit": paper_audit,
        "stripping_audit": strip_counter,
    }


def _run_deterministic_review_checks(
    snapshot: dict[str, Any],
    rubric: dict[str, Any],
) -> tuple[list[dict[str, Any]], list[str]]:
    """Produce domain/venue-calibrated deterministic review findings across the whole project."""
    issues: list[dict[str, Any]] = []
    strengths: list[str] = []
    seq = 1

    def add_issue(
        severity: str,
        category: str,
        layer: str,
        summary: str,
        recommendation: str,
        target_claim_id: str | None = None,
        evidence_ref: str | None = None,
    ) -> None:
        nonlocal seq
        issues.append(
            {
                "issue_id": f"PRV-{seq:03d}",
                "severity": severity,
                "category": category,
                "project_layer": layer,
                "recommended_stage": LAYER_TO_BACKTRACK_STATE[layer],
                "target_claim_id": target_claim_id,
                "evidence_ref": evidence_ref,
                "summary": summary,
                "recommendation": recommendation,
                "status": "open",
            }
        )
        seq += 1

    ws_audit = snapshot["workspace_audit"]
    paper_audit = snapshot["paper_audit"]
    family = rubric["domain_family"]

    # 1. Incomplete or broken recorded runs -> BLOCKER
    for run_id in ws_audit["runs"]["invalid_runs"]:
        add_issue(
            "blocker",
            "broken_run_artifacts",
            "code_runs",
            f"Recorded experiment run `runs/{run_id}` failed completeness or JSON validity checks.",
            f"Re-execute the experiment cleanly into a new run directory and record it via `easyaris run record`.",
            evidence_ref=f"runs/{run_id}/{RUN_MANIFEST_FILENAME}",
        )

    # 2. Unverified theorem/proposition/lemma/corollary promotions -> BLOCKER
    for item in ws_audit["claims"]["unverified_theorem_promotions"]:
        add_issue(
            "blocker",
            "unverified_theorem_promotion",
            "theory_proofs",
            f"Claim `{item['claim_id']}` is promoted as a deductive result without verified proof status: {item['reason']}",
            f"Complete and independently verify the proof in `proofs/`, update `claims/ledger.jsonl` (`theory_status=argument_reviewed` or `formally_checked`), or downgrade `allowed_in_manuscript_as` to `conjecture`/`negative_result`.",
            target_claim_id=item["claim_id"],
            evidence_ref="claims/ledger.jsonl",
        )

    # 3. Stale claims -> BLOCKER
    for cid in ws_audit["claims"]["stale_claims"]:
        add_issue(
            "blocker",
            "stale_claim",
            "problem_scope",
            f"Claim `{cid}` is marked stale due to upstream assumption/definition changes.",
            f"Re-verify `{cid}` under updated upstream assumptions, update `dependency_versions`, and clear `stale` via `easyaris check`.",
            target_claim_id=cid,
            evidence_ref="claims/ledger.jsonl",
        )

    # 4. Schema / citation errors -> BLOCKER
    for err in ws_audit["errors"]:
        if "Run " in err:
            continue
        layer = classify_issue_layer(err)
        add_issue(
            "blocker",
            "integrity_validation_error",
            layer,
            err,
            "Fix the underlying ledger, citation verification status, or artifact reference before proceeding.",
        )

    # 5. Unrecorded runs -> MAJOR
    unrecorded = [r["run_id"] for r in snapshot["runs"] if not r["recorded"]]
    if unrecorded:
        add_issue(
            "major",
            "unrecorded_runs",
            "code_runs",
            f"{len(unrecorded)} experimental run(s) lack a reproducible `run_manifest.json`: {', '.join(unrecorded[:5])}.",
            "Run `easyaris run record --run-dir runs/<run-id> --command \"...\"` on finalized runs so commands, seeds, and raw metrics are documented.",
            evidence_ref=f"runs/{unrecorded[0]}",
        )

    # 6. Domain-calibrated artifact completeness checks
    claims = snapshot["claims"]
    proofs = snapshot["proofs"]
    runs = snapshot["runs"]
    literature = snapshot["literature"]
    manuscript_files = snapshot["manuscript_files"]

    if not claims:
        add_issue(
            "major",
            "missing_claims_ledger",
            "problem_scope",
            "No structured scientific claims are registered in `claims/ledger.jsonl`.",
            "Register explicit assumptions, definitions, theorems, or empirical findings in `claims/ledger.jsonl` with traceable evidence links.",
            evidence_ref="claims/ledger.jsonl",
        )

    if not literature:
        add_issue(
            "major",
            "missing_literature_ledger",
            "literature",
            "No verified literature references are logged in `literature/ledger.jsonl`.",
            "Log key prior work in `literature/ledger.jsonl` with `verified_full_text` status for all direct comparisons.",
            evidence_ref="literature/ledger.jsonl",
        )
    else:
        full_text_cnt = sum(1 for x in literature if x.get("verification_status") == "verified_full_text")
        if full_text_cnt == 0:
            add_issue(
                "major",
                "no_full_text_verified_literature",
                "literature",
                f"None of the {len(literature)} logged literature entries has `verified_full_text` status.",
                "Verify full text of core comparison baselines/theorems before making novelty or improvement claims.",
                evidence_ref="literature/ledger.jsonl",
            )
        else:
            strengths.append(
                f"Literature ledger records {len(literature)} references ({full_text_cnt} verified full-text)."
            )

        lit_audit = ws_audit["literature"]
        t_label = lit_audit.get("target_venue_label") or rubric["venue_short_name"]
        if lit_audit.get("single_venue_tunnel_vision"):
            add_issue(
                "major",
                "single_venue_literature_tunnel_vision",
                "literature",
                (
                    f"Single-venue literature tunnel vision detected: {lit_audit.get('target_venue_matches', 0)}/"
                    f"{len(literature)} logged references match only the target venue `{t_label}` "
                    f"(other venues={lit_audit.get('other_venue_count', 0)}, preprints={lit_audit.get('preprint_count', 0)})."
                ),
                (
                    f"Target venue `{t_label}` calibrates review rigor, baseline standards, and manuscript formatting ONLY — "
                    "never literature search scope. Backtrack to `SCOUT`, run a venue-blind search from `easyaris lit brief` across all "
                    "relevant conferences, peer-reviewed journals, workshops, and preprints "
                    "(arXiv, OpenReview, bioRxiv, medRxiv, chemRxiv, SSRN, IACR ePrint, HAL, etc.), then log verified entries in `literature/ledger.jsonl`."
                ),
                evidence_ref="literature/ledger.jsonl",
            )
        elif lit_audit.get("target_venue_concentration_bias"):
            add_issue(
                "major",
                "target_venue_concentration_bias",
                "literature",
                (
                    f"Target-venue literature concentration detected: R_target={lit_audit.get('r_target', 0):.2f} (>0.40), "
                    f"H_venue={lit_audit.get('h_venue', 0):.2f} for target venue `{t_label}`."
                ),
                (
                    "Run supplementary venue-blind cross-domain scouting via `easyaris lit brief --role cross_domain_scout` "
                    "(or record an evidence-backed justification via `easyaris lit audit --justify-concentration` if the topic is genuinely specialized)."
                ),
                evidence_ref="literature/verification/venue_bias_report.json",
            )

        if lit_audit.get("query_venue_bias"):
            add_issue(
                "major",
                "query_venue_name_bias",
                "literature",
                (
                    f"Search query venue bias detected: {lit_audit.get('query_venue_leak_rate', 0):.0%} of logged queries "
                    f"explicitly embedded target venue `{t_label}`."
                ),
                "Generate a clean venue-blind brief (`easyaris lit brief`) and re-run cross-community problem/equivalence queries without target venue names.",
                evidence_ref="literature/search/search_history.jsonl",
            )

        stale_nov = lit_audit.get("stale_novelty_assessments") or []
        if stale_nov:
            add_issue(
                "major",
                "stale_novelty_assessments",
                "literature",
                f"{len(stale_nov)} contribution novelty assessment(s) are marked stale after spec updates: {', '.join(stale_nov[:5])}.",
                "Execute incremental refresh search tasks (`easyaris lit brief --role novelty_reviewer --mode refresh`) and update `literature/assessment/novelty_assessments.jsonl`.",
                evidence_ref="literature/assessment/novelty_assessments.jsonl",
            )

    if family == "theory_math":
        if not proofs:
            add_issue(
                "major",
                "missing_proof_artifacts",
                "theory_proofs",
                f"Domain `{rubric['domain_name_en']}` requires formal/detailed proof artifacts, but `proofs/` is empty.",
                "Add complete proof derivations and counterexample/edge-case checks under `proofs/` and link them in `claims/ledger.jsonl`.",
                evidence_ref="proofs/",
            )
        else:
            strengths.append(f"Contains {len(proofs)} structured proof artifact(s) under `proofs/`.")
    elif family in ("systems_engineering", "empirical_ai_ml", "natural_life_sciences"):
        if not runs:
            add_issue(
                "major",
                "missing_experimental_runs",
                "experiments_baselines",
                f"Domain `{rubric['domain_name_en']}` requires reproducible empirical/simulation runs, but `runs/` has no recorded experiments.",
                "Execute strong baseline and ablation experiments under `src/`, save raw metrics into `runs/<run-id>/`, and record each run via `easyaris run record`.",
                evidence_ref="runs/",
            )
        elif all(r["recorded"] for r in runs) and not ws_audit["runs"]["invalid_runs"]:
            strengths.append(f"All {len(runs)} experimental run(s) have complete reproducible run manifests and valid metrics.")

    if not manuscript_files or not any(f.endswith(".tex") for f in manuscript_files):
        add_issue(
            "major",
            "missing_manuscript_tex",
            "manuscript_figures",
            "No LaTeX manuscript (`.tex`) deliverable found under `manuscript/`.",
            f"Draft modular manuscript sections under `manuscript/` calibrated to `{rubric['venue_name']}` ({rubric['writing_style'] or 'standard archival structure'}).",
            evidence_ref="manuscript/",
        )
    elif paper_audit:
        manuscript_err_count = 0
        for perr in paper_audit.get("errors", []):
            if isinstance(perr, dict):
                if perr.get("type") in ("stale_claim", "unverified_theorem"):
                    continue
                detail = perr.get("detail") or json.dumps(perr, ensure_ascii=False)
            else:
                detail = str(perr)
            manuscript_err_count += 1
            add_issue(
                "major",
                "manuscript_audit_error",
                "manuscript_figures",
                f"Manuscript audit error: {detail}",
                "Fix the manuscript LaTeX/citation/caption/page-budget issue and re-run `easyaris audit`.",
                evidence_ref="manuscript/",
            )
        for pwarn in paper_audit.get("warnings", [])[:6]:
            detail = pwarn.get("detail") if isinstance(pwarn, dict) else str(pwarn)
            add_issue(
                "minor",
                "manuscript_audit_warning",
                "manuscript_figures",
                f"Manuscript audit warning: {detail}",
                "Polish typography, table captions, or layout warnings before final packaging.",
                evidence_ref="manuscript/",
            )
        if manuscript_err_count == 0:
            strengths.append(
                f"LaTeX manuscript passes static paper-audit checks ({len(manuscript_files)} manuscript file(s))."
            )

    if claims and not ws_audit["claims"]["stale_claims"] and not ws_audit["claims"]["unverified_theorem_promotions"]:
        strengths.append(
            f"Claims ledger ({len(claims)} claims) has zero stale entries and zero unverified theorem promotions."
        )
    if not ws_audit["runs"]["invalid_runs"] and runs and all(r["recorded"] for r in runs):
        if not any("reproducible run manifests" in s for s in strengths):
            strengths.append(f"All {len(runs)} recorded run(s) pass completeness and metric validity checks.")

    if not strengths:
        strengths.append("Workspace state machine and artifact directory structure are initialized and auditable.")

    return issues, strengths


def _compute_verdict(
    issues: list[dict[str, Any]],
    *,
    qualitative_review_status: str = "recorded",
) -> str:
    open_blockers = sum(1 for i in issues if i.get("severity") == "blocker" and i.get("status") == "open")
    open_majors = sum(1 for i in issues if i.get("severity") == "major" and i.get("status") == "open")
    if open_blockers > 0:
        return "revise"
    if open_majors > 0:
        return "revise"
    if qualitative_review_status != "recorded":
        return "pending_panel_review"
    return "pass"


def _deepest_backtrack_state(issues: list[dict[str, Any]]) -> str | None:
    open_issues = [i for i in issues if i.get("status") == "open"]
    if not open_issues:
        return None
    best_state = "POLISH_WHOLE"
    best_depth = 999
    for iss in open_issues:
        layer = iss.get("project_layer") or classify_issue_layer(iss.get("summary", ""), iss.get("category", ""))
        st = LAYER_TO_BACKTRACK_STATE.get(layer, "EXECUTE")
        depth = STATE_DEPTH_PRIORITY.get(st, 5)
        if depth < best_depth:
            best_depth = depth
            best_state = st
    return best_state


def _next_seq_id(directory: Path, prefix: str, suffix: str = ".json") -> str:
    directory.mkdir(parents=True, exist_ok=True)
    seq = 1
    while (directory / f"{prefix}-{seq:03d}{suffix}").exists():
        seq += 1
    return f"{prefix}-{seq:03d}"


def format_peer_review_report_md(
    review: dict[str, Any],
    *,
    loop_meta: dict[str, Any] | None = None,
    delta_from_prev: dict[str, Any] | None = None,
) -> str:
    """Render a scholarly, domain/venue-calibrated peer review report in Markdown."""
    rubric = review.get("rubric") or {}
    issues = review.get("issues") or []
    open_blockers = [i for i in issues if i.get("severity") == "blocker" and i.get("status") == "open"]
    open_majors = [i for i in issues if i.get("severity") == "major" and i.get("status") == "open"]
    open_minors = [i for i in issues if i.get("severity") == "minor" and i.get("status") == "open"]
    resolved_cnt = sum(1 for i in issues if i.get("status") != "open")
    qual_status = str(review.get("qualitative_review_status") or "recorded")
    panel_cfg = review.get("panel_config") or {}

    lines = [
        f"# Independent Research & Paper Review Report — `{review['review_id']}`",
        "",
        f"- **Generated:** `{review['created_at']}` | **Source:** `{review.get('source_type', 'internal_independent')}` | **Reviewer:** `{review.get('reviewer_role')}`",
        f"- **Domain Rubric:** `{rubric.get('domain_name_en', review.get('domain_id'))}` (`{rubric.get('domain_id')}`, family=`{rubric.get('domain_family')}`)",
        f"- **Target Venue Standard:** `{rubric.get('venue_name', review.get('venue_id') or 'Generic Preprint')}` (`{rubric.get('venue_type', 'preprint')}`, review=`{rubric.get('review_style', 'independent')}`, page limit=`{rubric.get('typical_page_limit') or 'flexible'}`)",
        f"- **Verdict:** `{review['verdict']}` | **Qualitative Panel Status:** `{qual_status}` | **Open Issues:** blockers=`{len(open_blockers)}`, major=`{len(open_majors)}`, minor=`{len(open_minors)}` (resolved=`{resolved_cnt}`)",
        f"- **Recommended Project-Wide Backtrack Stage:** `{review.get('recommended_backtrack_state') or 'NONE (ready to proceed)'}`",
    ]
    if review.get("external_model"):
        lines.append(f"- **External Reviewer / Model:** `{review['external_model']}`")
    if loop_meta:
        lines.append(
            f"- **Review/Revision Loop:** `{loop_meta['loop_id']}` — **Round {loop_meta['current_round']} / {loop_meta['max_rounds']}** (remaining: `{loop_meta['rounds_remaining']}`)"
        )
    if review.get("packet_md_path"):
        lines.append(f"- **Blind Review Packet:** `{review.get('packet_md_path')}`")
    if panel_cfg.get("panel_manifest"):
        lines.append(
            f"- **Parallel Multi-Persona Panel:** preset=`{panel_cfg.get('preset', 'standard')}` | "
            f"personas=`{', '.join(panel_cfg.get('expected_personas') or [])}` | manifest=`{panel_cfg['panel_manifest']}`"
        )

    lines.extend(["", "## 1. Executive Summary", "", review.get("summary", "_No summary recorded._")])

    if qual_status != "recorded" and panel_cfg.get("expected_personas"):
        missing = (review.get("panel_synthesis") or {}).get("missing_personas") or panel_cfg.get("expected_personas") or []
        lines.extend(
            [
                "",
                "> **Action Required — Parallel Multi-Persona Critique Pending:** Deterministic pre-audit alone NEVER certifies a final `pass` or triggers loop convergence. "
                f"Dispatch independent blind reviews for `{', '.join(missing)}` using the packets in `{panel_cfg.get('panel_dir')}` (manifest: `{panel_cfg.get('panel_manifest')}`), "
                f"then record findings with `easyaris peer-review record --review-id {review['review_id']} --persona <persona_id> --issues-file <file.json>` (or `--panel-file <panel.json>` / `easyaris review-loop record-panel`).",
            ]
        )

    if review.get("panel_synthesis"):
        lines.extend(["", format_panel_synthesis_md(review["panel_synthesis"]).rstrip()])

    if delta_from_prev:
        lines.extend(
            [
                "",
                "## Round-over-Round Progress Delta",
                "",
                f"- **Previous Round (`{delta_from_prev['prev_review_id']}`):** blockers=`{delta_from_prev['prev_blockers']}`, major=`{delta_from_prev['prev_majors']}`, minor=`{delta_from_prev['prev_minors']}`",
                f"- **Current Round (`{review['review_id']}`):** blockers=`{len(open_blockers)}`, major=`{len(open_majors)}`, minor=`{len(open_minors)}`",
                f"- **Delta:** blockers `{delta_from_prev['delta_blockers']:+d}`, major `{delta_from_prev['delta_majors']:+d}`, minor `{delta_from_prev['delta_minors']:+d}`",
            ]
        )

    lines.extend(["", "## 2. Domain & Venue Calibration Criteria", ""])
    if rubric.get("acceptance_bar"):
        lines.append(f"- **Venue Acceptance Bar:** {rubric['acceptance_bar']}")
    if rubric.get("research_emphasis"):
        lines.append(f"- **Venue Research Emphasis:** {rubric['research_emphasis']}")
    if rubric.get("mandatory_gates"):
        lines.append("- **Mandatory Domain Gates:**")
        for g in rubric["mandatory_gates"][:6]:
            lines.append(f"  - {g}")
    if rubric.get("common_rejections"):
        lines.append("- **Common Rejection Pitfalls Checked:**")
        for cr in rubric["common_rejections"][:5]:
            lines.append(f"  - {cr}")
    if rubric.get("dimensions"):
        lines.extend(["", "| Review Dimension | Weight | Standard |", "| :--- | :---: | :--- |"])
        for dim in rubric["dimensions"]:
            lines.append(f"| {dim['dimension']} | `{dim['weight']}` | {dim['criteria']} |")

    lines.extend(["", "## 3. Verified Strengths", ""])
    for s in review.get("strengths") or ["Workspace deliverables were audited with full provenance."]:
        lines.append(f"- {s}")

    lines.extend(["", "## 4. Weaknesses & Project-Wide Issues (Triaged by Layer)", ""])
    if not issues:
        if qual_status != "recorded":
            lines.append("- _Zero deterministic pre-audit errors so far; awaiting qualitative multi-persona panel review findings._")
        else:
            lines.append("- _No open blockers, major weaknesses, or minor issues found._")
    else:
        for sev_label, bucket in (
            ("Blockers (Must Resolve Before Writing / Packaging)", open_blockers),
            ("Major Weaknesses (Project-Wide Revision Required)", open_majors),
            ("Minor Comments & Polish", open_minors),
        ):
            if not bucket:
                continue
            lines.extend([f"### {sev_label}", ""])
            for iss in bucket:
                layer = iss.get("project_layer", "experiments_baselines")
                stage = iss.get("recommended_stage") or LAYER_TO_BACKTRACK_STATE.get(layer, "EXECUTE")
                claim_tag = f" | claim=`{iss['target_claim_id']}`" if iss.get("target_claim_id") else ""
                raisers = [r for r in (iss.get("raised_by_personas") or []) if r != "deterministic_audit"]
                persona_tag = ""
                if raisers:
                    cons = iss.get("consensus_level", "unique_catch")
                    persona_tag = f" | personas=`{','.join(raisers)}` ({cons})"
                lines.append(
                    f"- **`{iss['issue_id']}`** [`{layer}` -> `{stage}`{claim_tag}{persona_tag}]: {iss['summary']}"
                )
                if iss.get("recommendation"):
                    lines.append(f"  - *Required Project Action:* {iss['recommendation']}")
            lines.append("")

    # Group next actions clearly
    lines.extend(["## 5. Next Actions", ""])
    if loop_meta and loop_meta.get("status") == "awaiting_user_decision":
        lines.extend(
            [
                f"- **Loop Status:** Round `{loop_meta['current_round']}/{loop_meta['max_rounds']}` — awaiting qualitative review/revision & user decision.",
            ]
        )
        if qual_status != "recorded":
            lines.append(
                f"- **Step 1 (Record parallel panel critiques for Round {loop_meta['current_round']}):** "
                f"`easyaris review-loop record-panel --panel-file <panel_results.json>` (or record per persona with `--persona <id> --issues-file <file.json>`)."
            )
        lines.extend(
            [
                f"- **To revise the whole project & continue to Round {loop_meta['current_round'] + 1}:** apply the project-wide revision plan (`{loop_meta.get('current_revision_plan')}`), then run `easyaris review-loop continue --summary \"...\"`.",
                "- **To stop manually here:** run `easyaris review-loop stop --reason \"Satisfied with current version\"`.",
            ]
        )
    elif qual_status != "recorded":
        lines.extend(
            [
                f"- **Complete independent qualitative review:** dispatch the parallel blind persona packets in `{panel_cfg.get('panel_dir') or review.get('packet_md_path')}` and record findings via `easyaris peer-review record --review-id {review['review_id']} --panel-file <panel_results.json>`.",
                f"- **Mode A (Revise from internal review):** `easyaris revise --mode internal --review-id {review['review_id']}`.",
                "- **Mode B (External model second opinion):** `easyaris revise --mode external-prompt` -> `easyaris revise --mode external --file <reply.md>`.",
            ]
        )
    elif open_blockers or open_majors:
        lines.extend(
            [
                f"- **Mode A (Revise from this internal review):** `easyaris revise --mode internal --review-id {review['review_id']}` (add `--apply-backtrack` to move workflow state automatically).",
                "- **Mode B (Get second opinion from an external model):** `easyaris revise --mode external-prompt` -> paste prompt into external model -> `easyaris revise --mode external --file <reply.md>`.",
                f"- **Auto multi-round loop (default {DEFAULT_REVIEW_REVISION_ROUNDS} rounds):** `easyaris review-loop start`.",
            ]
        )
    else:
        lines.append("- All deterministic and recorded multi-persona peer-review gates passed. Ready for final packaging (`easyaris pack --tidy`) or optional external review (`easyaris revise --mode external-prompt`).")

    lines.append("")
    return "\n".join(lines)


def _normalize_referee_issues(
    raw_issues: list[dict[str, Any]],
    *,
    prefix: str = "REF",
    start_index: int = 1,
) -> list[dict[str, Any]]:
    normalized: list[dict[str, Any]] = []
    idx = start_index
    for raw in raw_issues:
        sev = str(raw.get("severity", "major")).lower()
        if sev not in VALID_ISSUE_SEVERITIES:
            sev = "major"
        st = str(raw.get("status", "open")).lower()
        if st not in VALID_ISSUE_STATUSES:
            st = "open"
        text = str(raw.get("summary", "")).strip()
        if not text:
            continue
        cat = str(raw.get("category", "independent_referee"))
        layer = raw.get("project_layer") or classify_issue_layer(text, cat)
        if layer not in PROJECT_LAYER_ORDER:
            layer = classify_issue_layer(text, cat)
        item: dict[str, Any] = {
            "issue_id": raw.get("issue_id") or f"{prefix}-{idx:03d}",
            "severity": sev,
            "category": cat,
            "project_layer": layer,
            "recommended_stage": LAYER_TO_BACKTRACK_STATE[layer],
            "target_claim_id": raw.get("target_claim_id"),
            "evidence_ref": raw.get("evidence_ref"),
            "counterexample_or_evidence": raw.get("counterexample_or_evidence"),
            "summary": text,
            "recommendation": str(raw.get("recommendation", "Revise the underlying project artifact and re-verify.")),
            "status": st,
        }
        normalized.append(item)
        idx += 1
    return normalized


def run_independent_review(
    workspace: str | Path,
    *,
    domain_override: str | None = None,
    venue_override: str | None = None,
    prompt_override: str | None = None,
    extra_issues: list[dict[str, Any]] | None = None,
    extra_strengths: list[str] | None = None,
    summary_override: str | None = None,
    loop_meta: dict[str, Any] | None = None,
    prev_review: dict[str, Any] | None = None,
    report_filename: str | None = None,
    panel_preset: str | None = None,
    personas: list[str] | None = None,
) -> dict[str, Any]:
    """Feature 1: Run domain/venue-routed independent paper/research-grade review on complete deliverables."""
    ws = Path(workspace).resolve()
    state = load_state(ws)
    rr_cfg = state.get("review_revision_config") or {}
    eff_preset = panel_preset or str(rr_cfg.get("panel_preset") or DEFAULT_PANEL_PRESET)
    panel_personas = resolve_panel_personas(eff_preset, custom_personas=personas)

    rubric = resolve_review_rubric(
        ws,
        domain_override=domain_override,
        venue_override=venue_override,
        prompt_override=prompt_override,
    )
    snapshot = _collect_full_deliverables_snapshot(ws, rubric)
    det_issues, strengths = _run_deterministic_review_checks(snapshot, rubric)
    for d_iss in det_issues:
        d_iss.setdefault("raised_by_personas", ["deterministic_audit"])
        d_iss.setdefault("consensus_level", "deterministic_audit")

    issues = list(det_issues)
    if extra_strengths:
        for s in extra_strengths:
            clean_s, _ = strip_bias_from_text(s)
            if clean_s and clean_s not in strengths:
                strengths.append(clean_s)

    if extra_issues:
        issues.extend(_normalize_referee_issues(extra_issues, prefix="PRV", start_index=len(issues) + 1))

    reviews_dir = ws_path(ws, "reviews")
    packets_dir = reviews_dir / "packets"
    review_id = _next_seq_id(reviews_dir, "PEER_REV")

    # Build context-isolated blind review packet (for independent subagent / referee inspection)
    packet_md = _render_blind_review_packet_md(review_id, rubric, snapshot, issues)
    packet_md_path = packets_dir / f"{review_id}_packet.md"
    packet_json_path = packets_dir / f"{review_id}_packet.json"
    atomic_write_text(packet_md_path, packet_md)
    atomic_write_json(
        packet_json_path,
        {
            "schema_version": "1.0",
            "review_id": review_id,
            "generated_at": utc_now(),
            "blind_isolated": True,
            "panel_preset": eff_preset if not personas else "custom",
            "expected_personas": panel_personas,
            "rubric": {k: v for k, v in rubric.items() if not k.endswith("_excerpt")},
            "deliverables_snapshot": {
                "project_id": snapshot["project_id"],
                "title": snapshot["title"],
                "current_state": snapshot["current_state"],
                "claims_count": len(snapshot["claims"]),
                "literature_count": len(snapshot["literature"]),
                "proofs_count": len(snapshot["proofs"]),
                "runs_count": len(snapshot["runs"]),
                "manuscript_files": snapshot["manuscript_files"],
                "release_files": snapshot["release_files"],
                "stripping_audit": snapshot["stripping_audit"],
            },
            "deterministic_issues": det_issues,
        },
    )

    # Build parallel multi-persona peer-review panel packets when enabled (default: standard 3-persona panel)
    panel_dir_rel: str | None = None
    panel_manifest_rel: str | None = None
    panel_members_meta: list[dict[str, Any]] = []
    if panel_personas:
        panel_dir = packets_dir / f"{review_id}_panel"
        panel_dir.mkdir(parents=True, exist_ok=True)
        for pid in panel_personas:
            spec = get_persona_spec(pid)
            p_md = _render_blind_review_packet_md(review_id, rubric, snapshot, issues, persona_id=pid)
            p_md_path = atomic_write_text(panel_dir / f"{pid}.md", p_md)
            panel_members_meta.append(
                {
                    "persona_id": pid,
                    "persona_name": spec["name"],
                    "claude_agent": spec["claude_agent"],
                    "disposition": spec["disposition"],
                    "packet_md_path": p_md_path.relative_to(ws).as_posix(),
                    "record_command": (
                        f"easyaris peer-review record --review-id {review_id} "
                        f"--persona {pid} --issues-file <{pid}_findings.json>"
                    ),
                }
            )
        manifest_obj = {
            "schema_version": "1.0",
            "review_id": review_id,
            "preset": eff_preset if not personas else "custom",
            "expected_personas": panel_personas,
            "anti_averaging_policy": (
                "Dispatch all panelists independently and concurrently against their bias-stripped packets "
                "(L2/L3 isolated subagents or fresh CLI sessions; disclose L0 sequential_role_simulation honestly). "
                "A concrete blocker or major caught by even ONE persona is preserved in meta-synthesis and never voted down."
            ),
            "members": panel_members_meta,
            "batch_record_command": (
                f"easyaris peer-review record --review-id {review_id} --panel-file <panel_results.json>"
            ),
            "generated_at": utc_now(),
        }
        manifest_path = atomic_write_json(panel_dir / "panel_manifest.json", manifest_obj)
        panel_dir_rel = panel_dir.relative_to(ws).as_posix()
        panel_manifest_rel = manifest_path.relative_to(ws).as_posix()

    # Deterministic pre-audit alone NEVER certifies a final qualitative pass!
    qualitative_status = "recorded" if extra_issues is not None else "pending_panel_review"
    open_blockers = sum(1 for i in issues if i["severity"] == "blocker" and i["status"] == "open")
    open_majors = sum(1 for i in issues if i["severity"] == "major" and i["status"] == "open")
    open_minors = sum(1 for i in issues if i["severity"] == "minor" and i["status"] == "open")
    pre_audit_verdict = "revise" if (open_blockers > 0 or open_majors > 0) else "clean"
    verdict = _compute_verdict(issues, qualitative_review_status=qualitative_status)
    backtrack_state = _deepest_backtrack_state(issues)

    panel_note = (
        f" Parallel multi-persona panel ({len(panel_personas)} personas: {', '.join(panel_personas)}) packets prepared; awaiting independent qualitative critique before any final pass."
        if (qualitative_status != "recorded" and panel_personas)
        else (
            " Awaiting independent qualitative referee critique before any final pass."
            if qualitative_status != "recorded"
            else ""
        )
    )
    summary = summary_override or (
        f"Independent {rubric['domain_name_en']} / {rubric['venue_short_name']} review across full project deliverables "
        f"(claims={len(snapshot['claims'])}, proofs={len(snapshot['proofs'])}, runs={len(snapshot['runs'])}, "
        f"manuscript_files={len(snapshot['manuscript_files'])}): "
        f"pre-audit={pre_audit_verdict} ({open_blockers} blocker(s), {open_majors} major(s), {open_minors} minor(s))."
        + panel_note
    )

    delta_from_prev = None
    if prev_review:
        p_iss = prev_review.get("issues") or []
        p_blk = sum(1 for i in p_iss if i.get("severity") == "blocker" and i.get("status") == "open")
        p_maj = sum(1 for i in p_iss if i.get("severity") == "major" and i.get("status") == "open")
        p_min = sum(1 for i in p_iss if i.get("severity") == "minor" and i.get("status") == "open")
        delta_from_prev = {
            "prev_review_id": prev_review.get("review_id"),
            "prev_blockers": p_blk,
            "prev_majors": p_maj,
            "prev_minors": p_min,
            "delta_blockers": open_blockers - p_blk,
            "delta_majors": open_majors - p_maj,
            "delta_minors": open_minors - p_min,
        }

    review_record: dict[str, Any] = {
        "schema_version": "1.0",
        "review_id": review_id,
        "round": int(state.get("round", 0)),
        "stage": state.get("current_state"),
        "reviewer_role": "independent_review_panel" if panel_personas else "independent_paper_referee",
        "source_type": "internal_independent",
        "isolation_mode": "blind_stripped_packet",
        "simulated_score_disallowed": True,
        "qualitative_review_status": qualitative_status,
        "pre_audit_verdict": pre_audit_verdict,
        "domain_id": rubric["domain_id"],
        "venue_id": rubric["venue_id"],
        "rubric": {k: v for k, v in rubric.items() if not k.endswith("_excerpt")},
        "panel_config": {
            "preset": eff_preset if not personas else "custom",
            "expected_personas": panel_personas,
            "panel_dir": panel_dir_rel,
            "panel_manifest": panel_manifest_rel,
            "members": panel_members_meta,
        },
        "panel_reviews": {},
        "panel_synthesis": None,
        "deterministic_issues": det_issues,
        "verdict": verdict,
        "recommended_backtrack_state": backtrack_state,
        "strengths": strengths,
        "issues": issues,
        "summary": summary,
        "packet_md_path": packet_md_path.relative_to(ws).as_posix(),
        "stripping_audit": snapshot["stripping_audit"],
        "created_at": utc_now(),
    }

    rev_json_path = atomic_write_json(reviews_dir / f"{review_id}.json", review_record)
    report_name = report_filename or f"{review_id}_report.md"
    report_md = format_peer_review_report_md(
        review_record, loop_meta=loop_meta, delta_from_prev=delta_from_prev
    )
    report_md_path = atomic_write_text(reviews_dir / report_name, report_md)

    append_event(
        ws,
        "independent_peer_review_completed",
        {
            "review_id": review_id,
            "domain_id": rubric["domain_id"],
            "venue_id": rubric["venue_id"],
            "panel_preset": review_record["panel_config"]["preset"],
            "expected_personas": panel_personas,
            "qualitative_review_status": qualitative_status,
            "pre_audit_verdict": pre_audit_verdict,
            "verdict": verdict,
            "open_blockers": open_blockers,
            "open_majors": open_majors,
            "open_minors": open_minors,
            "recommended_backtrack_state": backtrack_state,
            "report_path": report_md_path.relative_to(ws).as_posix(),
        },
    )

    return {
        "ok": True,
        "review_id": review_id,
        "review_file": rev_json_path.relative_to(ws).as_posix(),
        "report_file": report_md_path.relative_to(ws).as_posix(),
        "packet_file": packet_md_path.relative_to(ws).as_posix(),
        "panel_preset": review_record["panel_config"]["preset"],
        "expected_personas": panel_personas,
        "panel_dir": panel_dir_rel,
        "panel_manifest": panel_manifest_rel,
        "qualitative_review_status": qualitative_status,
        "pre_audit_verdict": pre_audit_verdict,
        "domain_id": rubric["domain_id"],
        "domain_family": rubric["domain_family"],
        "venue_id": rubric["venue_id"],
        "venue_name": rubric["venue_name"],
        "verdict": verdict,
        "open_blockers": open_blockers,
        "open_majors": open_majors,
        "open_minors": open_minors,
        "recommended_backtrack_state": backtrack_state,
        "report_markdown": report_md,
        "review": review_record,
    }


def _render_blind_review_packet_md(
    review_id: str,
    rubric: dict[str, Any],
    snapshot: dict[str, Any],
    deterministic_issues: list[dict[str, Any]],
    *,
    persona_id: str | None = None,
) -> str:
    header_suffix = f" (`{persona_id}`)" if persona_id else ""
    lines = [
        f"# Context-Isolated Independent Peer-Review Packet — `{review_id}`{header_suffix}",
        "",
        "## Referee Mandate (Strictly Adversarial, Domain-Calibrated, Zero Hype)",
        "1. Review the **entire research project** (problem scope, literature, proofs/theory, baselines/experiments, code/run logs, AND manuscript/figures) — NOT just surface prose.",
        "2. Calibrate all standards strictly to the routed Domain & Target Venue rubric below.",
        "3. Do NOT issue simulated acceptance scores (`Strong Accept`, `Oral`, `9/10`); report concrete technical flaws, missing baselines, proof gaps, counterexamples, and required project-wide revisions.",
        "4. Classify every finding by severity (`blocker`, `major`, `minor`) and project layer (`problem_scope`, `literature`, `theory_proofs`, `experiments_baselines`, `code_runs`, `manuscript_figures`).",
        "5. Form your own independent objections from the deliverables BEFORE inspecting the automated pre-audit notes at the bottom.",
        "",
    ]
    if persona_id:
        lines.extend([render_persona_mandate_md(persona_id, scope_label="outer_peer_review"), ""])

    lines.extend(
        [
            "## Routed Domain & Venue Requirements",
            f"- **Domain:** {rubric['domain_name_en']} (`{rubric['domain_id']}`, family=`{rubric['domain_family']}`)",
            f"- **Research Paradigm:** {rubric['research_paradigm']}",
            f"- **Target Venue:** {rubric['venue_name']} (`{rubric['venue_type']}`, review=`{rubric['review_style']}`, typical pages=`{rubric['typical_page_limit'] or 'flexible'}`)",
            "- **Literature Search Scope:** Venue-agnostic (target venue sets review rigor & formatting ONLY; prior work MUST cover all relevant conferences, peer-reviewed journals, workshops, and preprints such as arXiv, OpenReview, bioRxiv, SSRN, IACR ePrint).",
            f"- **Venue Focus:** {rubric['venue_focus']}",
            f"- **Venue Acceptance Bar:** {rubric['acceptance_bar']}",
            f"- **Venue Research Emphasis:** {rubric['research_emphasis']}",
            f"- **Artifact Policy:** {rubric['artifact_policy']}",
            "",
            "### Mandatory Domain Gates",
        ]
    )
    for g in rubric["mandatory_gates"]:
        lines.append(f"- {g}")
    if rubric["common_rejections"]:
        lines.extend(["", "### Common Venue Rejection Reasons"])
        for cr in rubric["common_rejections"]:
            lines.append(f"- {cr}")

    lines.extend(["", "## Stripped Full-Project Deliverables"])
    lines.append(f"- **Project:** `{snapshot['project_id']}` | **Title:** {snapshot['title']}")
    lines.append(f"- **Workflow Stage:** `{snapshot['current_state']}` | **Round:** `{snapshot['round']}`")
    if snapshot["manuscript_abstract"]:
        lines.extend(["", "### Manuscript Abstract (Bias-Stripped)", snapshot["manuscript_abstract"]])
    if snapshot["manuscript_sections"]:
        lines.append(f"- **Manuscript Sections:** {', '.join(snapshot['manuscript_sections'])}")

    lines.extend(["", "### Claims Ledger"])
    if snapshot["claims"]:
        for c in snapshot["claims"]:
            lines.append(
                f"- `{c.get('claim_id')}` (`{c.get('kind')}`, theory=`{c.get('theory_status')}`, "
                f"exp=`{c.get('experimental_status')}`, promo=`{c.get('allowed_in_manuscript_as')}`, "
                f"stale=`{c.get('stale', False)}`): {c.get('statement')}"
            )
    else:
        lines.append("- _No claims registered._")

    lines.extend(["", "### Proof Artifacts"])
    if snapshot["proofs"]:
        for p in snapshot["proofs"]:
            lines.append(f"- `{p['path']}` (`{p['size_bytes']}B`)")
            if p["excerpt"]:
                lines.append(f"  > {p['excerpt'][:300]}")
    else:
        lines.append("- _No proof artifacts._")

    lines.extend(["", "### Recorded Runs & Metrics"])
    if snapshot["runs"]:
        for r in snapshot["runs"]:
            lines.append(
                f"- `{r['run_id']}` | recorded=`{r['recorded']}` | status=`{r['status']}` | metrics=`{json.dumps(r['metrics'], sort_keys=True) if r['metrics'] else 'none'}`"
            )
    else:
        lines.append("- _No experimental runs._")

    lines.extend(["", "### Literature Ledger"])
    if snapshot["literature"]:
        for lit in snapshot["literature"][:25]:
            venue_tag = f" [{lit.get('venue')}]" if lit.get("venue") else ""
            lines.append(
                f"- `{lit.get('cite_key')}` ({lit.get('year')}){venue_tag}: {lit.get('title')} [`{lit.get('verification_status')}`]"
            )
    else:
        lines.append("- _No literature entries._")

    lines.extend(["", "### Deterministic Pre-Audit Findings (Consult Only on Second Reading)"])
    if deterministic_issues:
        for iss in deterministic_issues:
            lines.append(f"- `{iss['issue_id']}` (`{iss['severity']}`, `{iss['project_layer']}`): {iss['summary']}")
    else:
        lines.append("- _Zero deterministic integrity errors._")

    lines.append("")
    return "\n".join(lines)


def _sync_active_loop_round_with_review(ws: Path, review: dict[str, Any]) -> dict[str, Any] | None:
    """If review belongs to the active review-loop's current round, refresh round report, revision plan, and loop state."""
    lp = _loop_state_path(ws)
    if not lp.is_file():
        return None
    loop = load_json(lp)
    if not loop.get("rounds_history"):
        return None
    last = loop["rounds_history"][-1]
    if last.get("review_id") != review.get("review_id"):
        return None

    issues = review.get("issues") or []
    open_blk = sum(1 for i in issues if i.get("severity") == "blocker" and i.get("status") == "open")
    open_maj = sum(1 for i in issues if i.get("severity") == "major" and i.get("status") == "open")
    open_min = sum(1 for i in issues if i.get("severity") == "minor" and i.get("status") == "open")
    qual_status = str(review.get("qualitative_review_status") or "recorded")

    # Refresh the current round's revision plan with newly recorded panel issues
    rev_id = last.get("revision_id")
    if rev_id:
        rev_plan_path = ws_path(ws, "revisions") / f"{rev_id}.json"
        if rev_plan_path.is_file():
            plan = load_json(rev_plan_path)
            workstreams: dict[str, list[dict[str, Any]]] = {layer: [] for layer in PROJECT_LAYER_ORDER}
            for iss in issues:
                if iss.get("status", "open") != "open":
                    continue
                layer = iss.get("project_layer") or classify_issue_layer(iss.get("summary", ""), iss.get("category", ""))
                if layer not in workstreams:
                    layer = "experiments_baselines"
                workstreams[layer].append(iss)
            affected_layers = [l for l in PROJECT_LAYER_ORDER if workstreams[l]]
            plan["workstreams"] = workstreams
            plan["affected_layers"] = affected_layers
            plan["open_issue_count"] = sum(len(workstreams[l]) for l in affected_layers)
            plan["recommended_backtrack_state"] = review.get("recommended_backtrack_state")
            plan["updated_at"] = utc_now()
            atomic_write_json(rev_plan_path, plan)
            atomic_write_text(ws_path(ws, "revisions") / f"{rev_id}_plan.md", _format_revision_plan_md(plan, review))
            atomic_write_text(ws_path(ws, "revisions") / f"{rev_id}_response.md", _format_revision_response_template_md(plan))

    rnd = int(last["round"])
    max_rounds = int(loop["max_rounds"])
    min_rounds = int(loop.get("min_rounds", 1))
    converged = bool(
        loop.get("stop_on_pass")
        and qual_status == "recorded"
        and rnd >= min_rounds
        and review.get("verdict") == "pass"
        and open_blk == 0
        and open_maj == 0
        and open_min == 0
    )

    if converged:
        next_status = "converged"
    elif rnd >= max_rounds and loop.get("status") == "completed":
        next_status = "completed"
    elif loop.get("status") in ("running", "awaiting_user_decision"):
        next_status = "awaiting_user_decision"
    else:
        next_status = loop.get("status", "awaiting_user_decision")

    last["verdict"] = review.get("verdict")
    last["qualitative_review_status"] = qual_status
    last["open_blockers"] = open_blk
    last["open_majors"] = open_maj
    last["open_minors"] = open_min
    last["recommended_backtrack_state"] = review.get("recommended_backtrack_state")
    last["panel_members"] = list((review.get("panel_synthesis") or {}).get("recorded_personas") or [])
    if converged:
        last["user_decision"] = "converged"

    loop["status"] = next_status
    loop["awaiting_user_after_round"] = next_status == "awaiting_user_decision"
    loop["updated_at"] = utc_now()

    prev_review = None
    if len(loop["rounds_history"]) >= 2:
        prev_id = loop["rounds_history"][-2]["review_id"]
        prev_path = ws_path(ws, "reviews") / f"{prev_id}.json"
        if prev_path.is_file():
            prev_review = load_json(prev_path)

    delta_from_prev = None
    if prev_review:
        p_iss = prev_review.get("issues") or []
        p_blk = sum(1 for i in p_iss if i.get("severity") == "blocker" and i.get("status") == "open")
        p_maj = sum(1 for i in p_iss if i.get("severity") == "major" and i.get("status") == "open")
        p_min = sum(1 for i in p_iss if i.get("severity") == "minor" and i.get("status") == "open")
        delta_from_prev = {
            "prev_review_id": prev_review.get("review_id"),
            "prev_blockers": p_blk,
            "prev_majors": p_maj,
            "prev_minors": p_min,
            "delta_blockers": open_blk - p_blk,
            "delta_majors": open_maj - p_maj,
            "delta_minors": open_min - p_min,
        }

    loop_meta = {
        "loop_id": loop["loop_id"],
        "current_round": rnd,
        "max_rounds": max_rounds,
        "rounds_remaining": int(loop.get("rounds_remaining", max(0, max_rounds - rnd))),
        "status": next_status,
        "current_revision_plan": last.get("revision_plan_file"),
    }
    report_rel = last.get("report_file")
    if report_rel:
        atomic_write_text(
            ws / report_rel,
            format_peer_review_report_md(review, loop_meta=loop_meta, delta_from_prev=delta_from_prev),
        )

    if converged:
        state = load_state(ws)
        state["paused"] = False
        state["pause_reason"] = None
        save_state(ws, state)
        final_path = _write_loop_final_summary(ws, loop)
        loop["final_summary_file"] = final_path.relative_to(ws).as_posix()

    atomic_write_json(lp, loop)
    return {
        "loop_id": loop["loop_id"],
        "round": rnd,
        "loop_status": next_status,
        "converged": converged,
        "report_file": report_rel,
        "final_summary_file": loop.get("final_summary_file"),
    }


def record_panel_reviews(
    workspace: str | Path,
    review_id: str,
    submissions: dict[str, dict[str, Any]],
    *,
    execution_mode: str = "parallel_isolated_subagents",
    isolation_mode: str = "subagent",
) -> dict[str, Any]:
    """Record one or more parallel persona critiques into PEER_REV-*.json with zero-averaging synthesis."""
    if execution_mode not in VALID_EXECUTION_MODES:
        raise ValueError(f"Invalid execution_mode {execution_mode!r}; choose from {VALID_EXECUTION_MODES}")
    if not submissions:
        raise ValueError("Provide at least one persona submission.")

    ws = Path(workspace).resolve()
    rev_path = ws_path(ws, "reviews") / f"{review_id}.json"
    if not rev_path.is_file():
        raise FileNotFoundError(f"Review file not found: {rev_path}")
    review = load_json(rev_path)

    panel_reviews: dict[str, dict[str, Any]] = dict(review.get("panel_reviews") or {})
    for raw_pid, raw_sub in submissions.items():
        pid = str(raw_pid).strip().lower().replace("-", "_")
        if pid in REVIEWER_PERSONAS:
            pid = get_persona_spec(pid)["persona_id"]
        norm_issues = _normalize_referee_issues(
            list(raw_sub.get("issues") or []),
            prefix=f"P-{pid[:3].upper()}",
            start_index=1,
        )
        clean_strengths: list[str] = []
        for s in raw_sub.get("strengths") or []:
            cs, _ = strip_bias_from_text(str(s))
            if cs and cs not in clean_strengths:
                clean_strengths.append(cs)
        clean_summary, _ = strip_bias_from_text(str(raw_sub.get("summary") or ""))
        panel_reviews[pid] = {
            "persona_id": pid,
            "verdict": str(raw_sub.get("verdict") or "").strip().lower() or None,
            "issues": norm_issues,
            "strengths": clean_strengths,
            "summary": clean_summary,
            "attempted_falsifications": list(raw_sub.get("attempted_falsifications") or []),
            "isolation_mode": str(raw_sub.get("isolation_mode") or isolation_mode),
            "execution_mode": str(raw_sub.get("execution_mode") or execution_mode),
            "recorded_at": utc_now(),
        }

    panel_cfg = review.get("panel_config") or {}
    expected = list(panel_cfg.get("expected_personas") or [])
    if not expected:
        expected = list(panel_reviews.keys())

    # Reconstruct deterministic baseline issues cleanly
    if "deterministic_issues" in review:
        base_issues = list(review.get("deterministic_issues") or [])
    else:
        base_issues = [
            i for i in (review.get("issues") or [])
            if str(i.get("issue_id", "")).startswith("DET-")
        ]

    synthesis = synthesize_panel_findings(
        panel_reviews,
        baseline_issues=base_issues,
        expected_personas=expected,
        id_prefix="REF",
        valid_verdicts={"pass", "revise", "pivot", "reject"},
    )

    review["panel_reviews"] = panel_reviews
    review["panel_synthesis"] = synthesis
    review["execution_mode"] = execution_mode
    review["qualitative_review_status"] = synthesis["qualitative_review_status"]
    review["issues"] = synthesis["issues"]
    review["verdict"] = synthesis["meta_verdict"]
    review["recommended_backtrack_state"] = _deepest_backtrack_state(synthesis["issues"])

    cur_s = list(review.get("strengths") or [])
    for s in synthesis["strengths"]:
        if s not in cur_s:
            cur_s.append(s)
    review["strengths"] = cur_s

    review["summary"] = (
        f"Multi-persona independent panel review ({len(synthesis['recorded_personas'])}/{len(synthesis['expected_personas'])} personas recorded: "
        f"{', '.join(synthesis['recorded_personas'])}): verdict={synthesis['meta_verdict']}, "
        f"open blockers={synthesis['open_blockers']}, majors={synthesis['open_majors']}, minors={synthesis['open_minors']}. "
        f"Unique critical catches preserved: {synthesis['unique_critical_preserved']}."
    )
    review["updated_at"] = utc_now()
    atomic_write_json(rev_path, review)

    report_md = format_peer_review_report_md(review)
    report_path = atomic_write_text(ws_path(ws, "reviews") / f"{review_id}_report.md", report_md)
    loop_sync = _sync_active_loop_round_with_review(ws, review)

    append_event(
        ws,
        "independent_panel_review_recorded",
        {
            "review_id": review_id,
            "recorded_personas": synthesis["recorded_personas"],
            "missing_personas": synthesis["missing_personas"],
            "qualitative_review_status": synthesis["qualitative_review_status"],
            "execution_mode": execution_mode,
            "verdict": review["verdict"],
            "open_blockers": synthesis["open_blockers"],
            "open_majors": synthesis["open_majors"],
            "unique_critical_preserved": synthesis["unique_critical_preserved"],
            "loop_sync": loop_sync,
        },
    )

    return {
        "ok": True,
        "review_id": review_id,
        "review_file": rev_path.relative_to(ws).as_posix(),
        "report_file": report_path.relative_to(ws).as_posix(),
        "verdict": review["verdict"],
        "qualitative_review_status": synthesis["qualitative_review_status"],
        "recorded_personas": synthesis["recorded_personas"],
        "missing_personas": synthesis["missing_personas"],
        "open_blockers": synthesis["open_blockers"],
        "open_majors": synthesis["open_majors"],
        "open_minors": synthesis["open_minors"],
        "unique_critical_preserved": synthesis["unique_critical_preserved"],
        "disagreements": synthesis["disagreements"],
        "total_issues": len(synthesis["issues"]),
        "recommended_backtrack_state": review["recommended_backtrack_state"],
        "loop_sync": loop_sync,
    }


def record_referee_findings(
    workspace: str | Path,
    review_id: str,
    *,
    issues: list[dict[str, Any]],
    strengths: list[str] | None = None,
    summary: str | None = None,
    verdict: str | None = None,
    persona: str | None = None,
    attempted_falsifications: list[Any] | None = None,
    execution_mode: str = "parallel_isolated_subagents",
    isolation_mode: str = "subagent",
) -> dict[str, Any]:
    """Merge independent referee (single or persona-specific) findings into PEER_REV-*.json and regenerate report."""
    if persona:
        return record_panel_reviews(
            workspace,
            review_id,
            {
                persona: {
                    "issues": issues,
                    "strengths": strengths or [],
                    "summary": summary or "",
                    "verdict": verdict,
                    "attempted_falsifications": attempted_falsifications or [],
                    "execution_mode": execution_mode,
                    "isolation_mode": isolation_mode,
                }
            },
            execution_mode=execution_mode,
            isolation_mode=isolation_mode,
        )

    ws = Path(workspace).resolve()
    rev_path = ws_path(ws, "reviews") / f"{review_id}.json"
    if not rev_path.is_file():
        raise FileNotFoundError(f"Review file not found: {rev_path}")
    review = load_json(rev_path)

    existing_issues = list(review.get("issues") or [])
    new_norm = _normalize_referee_issues(issues, prefix="REF", start_index=len(existing_issues) + 1)
    for item in new_norm:
        item.setdefault("raised_by_personas", ["independent_paper_referee"])
        item.setdefault("consensus_level", "unique_catch")
    existing_issues.extend(new_norm)

    review["issues"] = existing_issues
    review["qualitative_review_status"] = "recorded"
    if attempted_falsifications:
        review["attempted_falsifications"] = list(attempted_falsifications)
    if strengths:
        cur_s = list(review.get("strengths") or [])
        for s in strengths:
            cs, _ = strip_bias_from_text(s)
            if cs and cs not in cur_s:
                cur_s.append(cs)
        review["strengths"] = cur_s
    if summary:
        review["summary"], _ = strip_bias_from_text(summary)

    has_open_blocker_or_major = any(
        i.get("severity") in ("blocker", "major") and i.get("status") == "open"
        for i in existing_issues
    )
    if verdict and verdict in VALID_REVIEW_VERDICTS and verdict != "pending_panel_review":
        # Never allow "pass" if open blockers or majors remain
        review["verdict"] = "revise" if (verdict == "pass" and has_open_blocker_or_major) else verdict
    else:
        review["verdict"] = _compute_verdict(existing_issues, qualitative_review_status="recorded")

    review["recommended_backtrack_state"] = _deepest_backtrack_state(existing_issues)
    review["updated_at"] = utc_now()
    atomic_write_json(rev_path, review)

    report_md = format_peer_review_report_md(review)
    report_path = atomic_write_text(ws_path(ws, "reviews") / f"{review_id}_report.md", report_md)
    loop_sync = _sync_active_loop_round_with_review(ws, review)

    append_event(
        ws,
        "independent_referee_findings_recorded",
        {
            "review_id": review_id,
            "total_issues": len(existing_issues),
            "verdict": review["verdict"],
            "recommended_backtrack_state": review["recommended_backtrack_state"],
            "loop_sync": loop_sync,
        },
    )
    return {
        "ok": True,
        "review_id": review_id,
        "review_file": rev_path.relative_to(ws).as_posix(),
        "report_file": report_path.relative_to(ws).as_posix(),
        "verdict": review["verdict"],
        "qualitative_review_status": "recorded",
        "total_issues": len(existing_issues),
        "recommended_backtrack_state": review["recommended_backtrack_state"],
        "loop_sync": loop_sync,
    }


# ---------------------------------------------------------------------------
# Feature 2B: External Model Review Prompt Export & External Review Ingestion
# ---------------------------------------------------------------------------

def export_external_review_prompt(
    workspace: str | Path,
    *,
    domain_override: str | None = None,
    venue_override: str | None = None,
    prompt_override: str | None = None,
    out_path: Path | None = None,
) -> dict[str, Any]:
    """Mode 2b Step 1: Generate a copy-paste prompt for an external model to review the whole project."""
    ws = Path(workspace).resolve()
    rubric = resolve_review_rubric(
        ws,
        domain_override=domain_override,
        venue_override=venue_override,
        prompt_override=prompt_override,
    )
    snapshot = _collect_full_deliverables_snapshot(ws, rubric)
    det_issues, _ = _run_deterministic_review_checks(snapshot, rubric)

    ext_dir = ws_path(ws, "reviews") / "external_prompts"
    prompt_id = _next_seq_id(ext_dir, "EXT_PROMPT", suffix=".md")

    lines = [
        f"# External Independent Peer-Review Prompt (`{prompt_id}`)",
        "",
        "Copy everything below the divider and paste it into any external frontier model (or attach your manuscript PDF/code alongside it). Then save the external model's response to a file (e.g. `external_review.md`) and run:",
        "",
        "```bash",
        "easyaris revise --mode external --file ./external_review.md --model \"<external-model-name>\"",
        "```",
        "",
        "---",
        "",
        f"You are an independent, adversarial senior referee for **{rubric['venue_name']}** in the discipline of **{rubric['domain_name_en']}** (`{rubric['domain_id']}`).",
        "",
        "## Your Task",
        "Perform a rigorous, paper- and research-grade independent review of the **entire research project** summarized below — evaluating problem formulation, literature positioning, mathematical proofs/theory, baselines/experiments, code reproducibility, and manuscript presentation (NOT just surface writing).",
        "",
        "## Domain & Target Venue Standards",
        f"- **Domain Paradigm:** {rubric['research_paradigm']}",
        f"- **Venue Type & Review Style:** {rubric['venue_type']} | {rubric['review_style']} | Typical Page Limit: {rubric['typical_page_limit'] or 'Flexible'}",
        "- **Literature Search Scope:** Venue-agnostic — the target venue calibrates evaluation rigor and manuscript formatting ONLY. Flag single-venue literature tunnel vision as at least a `major` issue if prior work ignores relevant conferences, peer-reviewed journals, workshops, or preprints (arXiv, OpenReview, bioRxiv, SSRN, IACR ePrint, etc.).",
        f"- **Acceptance Bar:** {rubric['acceptance_bar'] or 'High scholarly rigor, originality, and reproducibility.'}",
        f"- **Research Emphasis:** {rubric['research_emphasis'] or 'Sound methodology and fair baseline comparisons.'}",
        "- **Mandatory Domain Verification Gates:**",
    ]
    for g in rubric["mandatory_gates"]:
        lines.append(f"  - {g}")
    if rubric["baseline_and_falsification_rules"]:
        lines.append("- **Baseline & Falsification Standards:**")
        for b in rubric["baseline_and_falsification_rules"]:
            lines.append(f"  - {b}")
    if rubric["common_rejections"]:
        lines.append("- **Common Rejection Reasons to Actively Check:**")
        for cr in rubric["common_rejections"]:
            lines.append(f"  - {cr}")

    lines.extend(["", "## Project Deliverables Under Review (Bias-Stripped)"])
    lines.append(f"- **Project Title:** {snapshot['title']}")
    if snapshot["research_request"]:
        lines.append(f"- **Research Goal:** {snapshot['research_request']}")
    lines.append(f"- **Current Stage:** `{snapshot['current_state']}`")

    if snapshot["manuscript_abstract"]:
        lines.extend(["", "### Abstract", snapshot["manuscript_abstract"]])
    if snapshot["manuscript_sections"]:
        lines.append(f"- **Manuscript Sections:** {', '.join(snapshot['manuscript_sections'])}")

    lines.extend(["", "### Registered Claims"])
    if snapshot["claims"]:
        for c in snapshot["claims"]:
            lines.append(
                f"- **{c.get('claim_id')}** (`{c.get('kind')}`, theory=`{c.get('theory_status')}`, "
                f"exp=`{c.get('experimental_status')}`, manuscript=`{c.get('allowed_in_manuscript_as')}`): {c.get('statement')}"
            )
    else:
        lines.append("- _No claims registered yet._")

    lines.extend(["", "### Proof Artifacts"])
    if snapshot["proofs"]:
        for p in snapshot["proofs"]:
            lines.append(f"- `{p['path']}` ({p['size_bytes']} bytes)")
            if p["excerpt"]:
                lines.append(f"  Excerpt: {p['excerpt'][:400]}")
    else:
        lines.append("- _No proof files present._")

    lines.extend(["", "### Experimental Runs & Verified Metrics"])
    if snapshot["runs"]:
        for r in snapshot["runs"]:
            lines.append(
                f"- `{r['run_id']}` (recorded=`{r['recorded']}`, status=`{r['status']}`): `{json.dumps(r['metrics'], sort_keys=True) if r['metrics'] else 'no metrics.json'}`"
            )
    else:
        lines.append("- _No experimental runs present._")

    lines.extend(["", "### Literature Snapshot"])
    if snapshot["literature"]:
        for lit in snapshot["literature"][:20]:
            venue_tag = f" [{lit.get('venue')}]" if lit.get("venue") else ""
            lines.append(f"- `{lit.get('cite_key')}` ({lit.get('year')}){venue_tag}: {lit.get('title')} [{lit.get('verification_status')}]")
    else:
        lines.append("- _No literature entries logged._")

    if det_issues:
        lines.extend(["", "### Automated Pre-Audit Notes"])
        for iss in det_issues[:10]:
            lines.append(f"- [{iss['severity']}] ({iss['project_layer']}): {iss['summary']}")

    lines.extend(
        [
            "",
            "## Required Output Format",
            "Please provide:",
            "1. **Summary** (2-3 sentences of what the work achieves and its core limitation).",
            "2. **Strengths** (bullet list).",
            "3. **Blockers** (fatal technical, proof, baseline, or reproducibility flaws that MUST be fixed at the project level).",
            "4. **Major Weaknesses** (substantive gaps requiring new experiments, stronger baselines, tighter assumptions, or additional proofs).",
            "5. **Minor Comments** (clarity, figures, typography, notation).",
            "6. **Required Project-Wide Revision Actions** (specifying which layer needs changes: `problem_scope`, `literature`, `theory_proofs`, `experiments_baselines`, `code_runs`, or `manuscript_figures`).",
            "",
            "Optionally include this machine-readable JSON block at the end so EasyARIS can ingest every item losslessly:",
            "",
            "```json",
            json.dumps(
                {
                    "verdict": "revise",
                    "summary": "Concise scholarly assessment.",
                    "strengths": ["Concrete verified strength."],
                    "issues": [
                        {
                            "severity": "blocker",
                            "project_layer": "theory_proofs",
                            "target_claim_id": "CLM-001",
                            "summary": "Specific technical flaw or missing assumption.",
                            "recommendation": "Exact fix required in proofs/code/experiments/manuscript.",
                        }
                    ],
                },
                indent=2,
            ),
            "```",
            "",
        ]
    )

    prompt_md = "\n".join(lines)
    saved_path = atomic_write_text(out_path or (ext_dir / f"{prompt_id}.md"), prompt_md)
    append_event(
        ws,
        "external_review_prompt_exported",
        {
            "prompt_id": prompt_id,
            "domain_id": rubric["domain_id"],
            "venue_id": rubric["venue_id"],
            "file": saved_path.relative_to(ws).as_posix() if saved_path.is_relative_to(ws) else str(saved_path),
        },
    )
    return {
        "ok": True,
        "prompt_id": prompt_id,
        "prompt_file": saved_path.relative_to(ws).as_posix() if saved_path.is_relative_to(ws) else str(saved_path),
        "domain_id": rubric["domain_id"],
        "venue_id": rubric["venue_id"],
        "prompt_markdown": prompt_md,
    }


_MD_TABLE_DIVIDER_RE = re.compile(r"^\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?$")
_MD_HRULE_RE = re.compile(r"^[-*_=]{3,}\s*$")
_MD_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")
_MD_BOLD_HEADER_RE = re.compile(r"^\*\*([^*]+)\*\*\s*[:：]?$")
_MD_META_LINE_RE = re.compile(
    r"^(?:date|reviewer|model|venue|target\s+venue|journal|conference|paper|title|manuscript|author|authors|"
    r"score|rating|confidence|recommendation|decision|overall\s+rating|soundness|presentation|contribution|"
    r"日期|时间|审稿人|审稿模型|模型|目标会议|目标期刊|会议|期刊|论文|标题|作者|评分|打分|置信度|总分|录用建议)"
    r"\s*[:：]\s*(.*)$",
    re.IGNORECASE,
)
_SUBFIELD_REC_RE = re.compile(
    r"^(?:[-*+•]\s+)?\*{0,2}(?:suggested\s+fix|recommended\s+fix|recommendation|action|fix|repair|remedy|"
    r"修改建议|改进建议|建议|修复方案|处理建议)\*{0,2}\s*[:：]\s*(.+)$",
    re.IGNORECASE,
)
_SUBFIELD_DETAIL_RE = re.compile(
    r"^(?:[-*+•]\s+)?\*{0,2}(?:impact|evidence|location|details|rationale|why|example|note|"
    r"影响|依据|证据|位置|定位|原因|说明|细节)\*{0,2}\s*[:：]\s*(.+)$",
    re.IGNORECASE,
)
_INLINE_SEV_PREFIX_RE = re.compile(
    r"^[\[\(【*]*(blocker|critical|fatal|major|minor|严重|致命|阻塞|主要|次要|轻微)[\]\)】*:\s：-]+(.*)$",
    re.IGNORECASE,
)
_TOP_LIST_ITEM_RE = re.compile(
    r"^(?:[-*+•]\s+|(?:\d{1,3}|[A-Za-z]\d{1,2})[.)、:：]\s+)(.+)$"
)


def _classify_heading_bucket(heading_text: str, *, heading_level: int = 2) -> str | None:
    low = heading_text.strip().lower()
    if not low:
        return None
    if any(k in low for k in ("strength", "pros", "优点", "亮点", "优势")):
        return "strength"
    if any(k in low for k in ("summary", "overview", "executive", "总结", "综述", "总体评价", "总评", "摘要")):
        return "summary"
    if any(k in low for k in ("blocker", "fatal", "critical", "showstopper", "严重", "致命", "阻塞", "必须修改")):
        return "blocker"
    if any(k in low for k in ("minor", "typo", "polish", "editorial", "presentation", "次要", "轻微", "细节", "排版", "文字")):
        return "minor"
    if any(
        k in low
        for k in (
            "major",
            "weakness",
            "concern",
            "question",
            "limitation",
            "issue",
            "defect",
            "flaw",
            "critique",
            "revision",
            "action item",
            "主要",
            "不足",
            "缺陷",
            "问题",
            "修改",
            "核心意见",
            "审稿意见",
        )
    ):
        return "major"
    if any(
        k in low
        for k in (
            "timeline",
            "schedule",
            "submission",
            "metadata",
            "appendix",
            "reference",
            "background",
            "score",
            "rating",
            "decision",
            "verdict",
            "checklist",
            "时间表",
            "投稿",
            "日程",
            "基本信息",
            "元数据",
            "附录",
            "参考",
            "评分",
            "打分",
            "结论",
            "背景",
            "目录",
        )
    ):
        return "ignore"
    if heading_level == 1:
        return "ignore"
    return None


def _map_severity_token(token: str, default: str = "major") -> str:
    low = token.strip().lower()
    if any(k in low for k in ("blocker", "critical", "fatal", "p0", "严重", "致命", "阻塞", "高危")):
        return "blocker"
    if any(k in low for k in ("minor", "p2", "p3", "low", "nit", "次要", "轻微", "低")):
        return "minor"
    if any(k in low for k in ("major", "p1", "medium", "high", "主要", "重要", "中")):
        return "major"
    return default


def _split_md_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [cell.strip() for cell in s.split("|")]


def _parse_md_table_block(
    table_lines: list[str],
    *,
    default_bucket: str,
    seq_start: int,
) -> tuple[list[dict[str, Any]], int]:
    """Parse a Markdown table block: extract issues ONLY from issue tables; skip schedule/metadata tables."""
    cleaned_rows: list[list[str]] = []
    for raw in table_lines:
        s = raw.strip()
        if not s or _MD_TABLE_DIVIDER_RE.match(s):
            continue
        cells = _split_md_table_row(s)
        if any(c for c in cells):
            cleaned_rows.append(cells)

    if len(cleaned_rows) < 2:
        return [], seq_start

    headers = [re.sub(r"[*`]", "", h).strip().lower() for h in cleaned_rows[0]]
    issue_col_hints = (
        "issue",
        "finding",
        "problem",
        "weakness",
        "defect",
        "concern",
        "summary",
        "description",
        "comment",
        "critique",
        "问题",
        "缺陷",
        "隐患",
        "意见",
        "描述",
        "内容",
        "条款",
    )
    sev_col_hints = ("severity", "priority", "level", "严重", "级别", "等级", "优先级")
    rec_col_hints = ("recommendation", "action", "fix", "repair", "revision", "suggestion", "建议", "修复", "措施", "方案")
    id_col_hints = ("id", "no", "#", "编号", "序号", "claim")
    non_issue_hints = (
        "date",
        "deadline",
        "timeline",
        "milestone",
        "schedule",
        "stage",
        "phase",
        "score",
        "weight",
        "metric",
        "日期",
        "截止",
        "时间",
        "节点",
        "日程",
        "里程碑",
        "阶段",
        "得分",
        "分数",
        "权重",
        "指标",
    )

    desc_idx = next((idx for idx, h in enumerate(headers) if any(k in h for k in issue_col_hints)), None)
    sev_idx = next((idx for idx, h in enumerate(headers) if any(k in h for k in sev_col_hints)), None)
    rec_idx = next((idx for idx, h in enumerate(headers) if any(k in h for k in rec_col_hints)), None)
    id_idx = next((idx for idx, h in enumerate(headers) if any(h == k or k in h for k in id_col_hints)), None)
    has_non_issue_cols = any(any(k in h for k in non_issue_hints) for h in headers)

    # Skip tables that are schedules, timelines, scoring rubrics, or general metadata tables
    if desc_idx is None:
        if has_non_issue_cols or default_bucket not in VALID_ISSUE_SEVERITIES or sev_idx is None:
            return [], seq_start
        # Has a severity column and we're inside an issue section -> pick the widest non-id/non-sev column
        candidates = [i for i in range(len(headers)) if i not in (id_idx, sev_idx, rec_idx)]
        if not candidates:
            return [], seq_start
        desc_idx = candidates[0]

    extracted: list[dict[str, Any]] = []
    seq = seq_start
    default_sev = default_bucket if default_bucket in VALID_ISSUE_SEVERITIES else "major"
    for row in cleaned_rows[1:]:
        if desc_idx >= len(row):
            continue
        raw_desc = re.sub(r"\s+", " ", row[desc_idx]).strip(" -_*`")
        if not raw_desc or raw_desc in ("-", "—", "N/A", "None", "无"):
            continue
        sev = default_sev
        if sev_idx is not None and sev_idx < len(row) and row[sev_idx].strip():
            sev = _map_severity_token(row[sev_idx], default=default_sev)
        rec = ""
        if rec_idx is not None and rec_idx < len(row):
            rec = re.sub(r"\s+", " ", row[rec_idx]).strip(" -_*`")
        row_text = " ".join(row)
        claim_match = re.search(r"\b(CLM-\d+)\b", row_text)
        explicit_id = None
        if id_idx is not None and id_idx < len(row):
            cand_id = re.sub(r"[*`]", "", row[id_idx]).strip()
            if re.fullmatch(r"[A-Za-z]{1,6}[-_]?\d{1,4}", cand_id):
                explicit_id = cand_id
        layer = classify_issue_layer(raw_desc)
        extracted.append(
            {
                "issue_id": explicit_id or f"EXT-{seq:03d}",
                "severity": sev,
                "category": "external_review",
                "project_layer": layer,
                "recommended_stage": LAYER_TO_BACKTRACK_STATE[layer],
                "target_claim_id": claim_match.group(1) if claim_match else None,
                "summary": raw_desc,
                "recommendation": rec
                or f"Address this external review issue at the `{layer}` layer and re-verify downstream artifacts.",
                "status": "open",
            }
        )
        seq += 1
    return extracted, seq


def parse_external_review_text(raw_text: str) -> dict[str, Any]:
    """Parse external model or human peer-review output (JSON block or structure-aware Markdown/text)."""
    stripped_hype_count = 0
    for pat in HYPE_PATTERNS:
        stripped_hype_count += len(pat.findall(raw_text))

    # 1. Try structured JSON block first (either full JSON document or fenced ```json ... ```)
    parsed_json: dict[str, Any] | None = None
    trimmed = raw_text.strip()
    if trimmed.startswith("{") and trimmed.endswith("}"):
        try:
            obj = json.loads(trimmed)
            if isinstance(obj, dict) and ("issues" in obj or "summary" in obj):
                parsed_json = obj
        except Exception:
            parsed_json = None

    if parsed_json is None:
        for m in re.finditer(r"```json\s*(\{[\s\S]*?\})\s*```", raw_text, flags=re.IGNORECASE):
            try:
                obj = json.loads(m.group(1))
                if isinstance(obj, dict) and ("issues" in obj or "summary" in obj):
                    parsed_json = obj
                    break
            except Exception:
                continue

    issues: list[dict[str, Any]] = []
    strengths: list[str] = []
    summary = ""
    verdict = "revise"

    if parsed_json is not None:
        raw_sum = str(parsed_json.get("summary", "")).strip()
        summary, _ = strip_bias_from_text(raw_sum)
        for s in parsed_json.get("strengths") or []:
            cs, _ = strip_bias_from_text(str(s).strip())
            if cs:
                strengths.append(cs)
        for idx, raw_iss in enumerate(parsed_json.get("issues") or [], start=1):
            if not isinstance(raw_iss, dict):
                continue
            sev = str(raw_iss.get("severity", "major")).lower()
            if sev not in VALID_ISSUE_SEVERITIES:
                sev = "major"
            desc = str(raw_iss.get("summary", "")).strip()
            if not desc:
                continue
            cat = str(raw_iss.get("category", "external_review"))
            layer = raw_iss.get("project_layer")
            if layer not in PROJECT_LAYER_ORDER:
                layer = classify_issue_layer(desc, cat)
            rec = str(raw_iss.get("recommendation", "")).strip() or (
                f"Revise the `{layer}` project layer to address this external review finding and re-verify."
            )
            issues.append(
                {
                    "issue_id": raw_iss.get("issue_id") or f"EXT-{idx:03d}",
                    "severity": sev,
                    "category": cat,
                    "project_layer": layer,
                    "recommended_stage": LAYER_TO_BACKTRACK_STATE[layer],
                    "target_claim_id": raw_iss.get("target_claim_id"),
                    "summary": desc,
                    "recommendation": rec,
                    "status": "open",
                }
            )
        raw_v = str(parsed_json.get("verdict", "")).lower()
        verdict = raw_v if (raw_v in VALID_REVIEW_VERDICTS and raw_v != "pending_panel_review") else _compute_verdict(issues)
    else:
        # 2. Structure-aware Markdown / plain-text parser (EN + ZH headings, tables, fences, multi-line items)
        text_body = raw_text
        # Strip optional YAML frontmatter at very top
        if text_body.startswith("---\n") or text_body.startswith("---\r\n"):
            fm_end = re.search(r"(?m)^---\s*$", text_body[4:])
            if fm_end:
                text_body = text_body[4 + fm_end.end() :]

        raw_lines = text_body.splitlines()
        # Handle concise inline semicolon-separated --text strings like "Blocker: ...; Major: ..."
        if len([ln for ln in raw_lines if ln.strip()]) == 1:
            one = raw_lines[0].strip()
            split_inline = re.split(
                r"[;；]\s*(?=(?:[\[\(【*]*(?:blocker|critical|fatal|major|minor|严重|致命|阻塞|主要|次要|轻微)[\]\)】*:\s：-]))",
                one,
                flags=re.IGNORECASE,
            )
            if len(split_inline) > 1:
                raw_lines = split_inline

        current_bucket = "major"
        summary_lines: list[str] = []
        seq = 1
        in_code_fence = False
        last_issue: dict[str, Any] | None = None
        i = 0

        while i < len(raw_lines):
            raw_line = raw_lines[i]
            indent = len(raw_line) - len(raw_line.lstrip(" \t"))
            line = raw_line.strip()
            i += 1

            if not line:
                last_issue = None
                continue

            # Toggle fenced code blocks (never spawn issues from code lines)
            if line.startswith("```") or line.startswith("~~~"):
                in_code_fence = not in_code_fence
                continue
            if in_code_fence:
                continue

            # Skip horizontal rules and standalone Markdown table dividers
            if _MD_HRULE_RE.match(line) or _MD_TABLE_DIVIDER_RE.match(line):
                last_issue = None
                continue

            # Detect contiguous Markdown table blocks
            if line.startswith("|") or (
                "|" in line and i < len(raw_lines) and _MD_TABLE_DIVIDER_RE.match(raw_lines[i].strip())
            ):
                table_block = [line]
                while i < len(raw_lines):
                    nxt = raw_lines[i].strip()
                    if not nxt or ("|" not in nxt and not _MD_TABLE_DIVIDER_RE.match(nxt)):
                        break
                    table_block.append(nxt)
                    i += 1
                tbl_issues, seq = _parse_md_table_block(
                    table_block,
                    default_bucket=current_bucket,
                    seq_start=seq,
                )
                issues.extend(tbl_issues)
                last_issue = None
                continue

            # Markdown headings (# ... ###### ...) are ALWAYS structural headers, NEVER standalone issues
            m_head = _MD_HEADING_RE.match(line)
            if m_head:
                h_level = len(m_head.group(1))
                h_text = m_head.group(2).strip()
                bucket = _classify_heading_bucket(h_text, heading_level=h_level)
                if bucket is not None:
                    current_bucket = bucket
                last_issue = None
                continue

            # Standalone bold subheader (**Title** or **Title:**) with no trailing body -> structural header
            m_bold_hdr = _MD_BOLD_HEADER_RE.match(line)
            if m_bold_hdr:
                bucket = _classify_heading_bucket(m_bold_hdr.group(1), heading_level=3)
                if bucket is not None:
                    current_bucket = bucket
                last_issue = None
                continue

            # Standalone Chinese/numbered section title (e.g. "一、投稿时间表", "三、主要不足")
            if re.match(r"^[一二三四五六七八九十]+[、.．]\s*[^:：]{1,40}$", line):
                bucket = _classify_heading_bucket(line, heading_level=2)
                current_bucket = bucket if bucket is not None else "ignore"
                last_issue = None
                continue

            # Skip metadata key-value lines outside active list items
            if indent == 0 and not _TOP_LIST_ITEM_RE.match(line) and _MD_META_LINE_RE.match(line):
                last_issue = None
                continue

            # Strip blockquote marker if present
            if line.startswith(">"):
                line = line.lstrip("> ").strip()
                if not line:
                    continue

            # Attach indented sub-bullets / continuation lines / labeled sub-fields to the preceding issue
            m_rec_sub = _SUBFIELD_REC_RE.match(line)
            m_det_sub = _SUBFIELD_DETAIL_RE.match(line)
            if last_issue is not None and (indent >= 2 or m_rec_sub or m_det_sub):
                if m_rec_sub:
                    rec_txt = m_rec_sub.group(1).strip()
                    if rec_txt:
                        last_issue["recommendation"] = rec_txt
                    continue
                if m_det_sub:
                    det_txt = m_det_sub.group(1).strip()
                    if det_txt:
                        last_issue["summary"] = f"{last_issue['summary']} ({det_txt})"
                        last_issue["project_layer"] = classify_issue_layer(last_issue["summary"])
                        last_issue["recommended_stage"] = LAYER_TO_BACKTRACK_STATE[last_issue["project_layer"]]
                    continue
                # Indented sub-bullet or wrapped continuation line
                cont_txt = re.sub(r"^(?:[-*+•]+|\d+[.)、])\s*", "", line).strip()
                if cont_txt and not _INLINE_SEV_PREFIX_RE.match(cont_txt):
                    last_issue["summary"] = f"{last_issue['summary']} {cont_txt}".strip()
                    if not last_issue.get("target_claim_id"):
                        cm = re.search(r"\b(CLM-\d+)\b", cont_txt)
                        if cm:
                            last_issue["target_claim_id"] = cm.group(1)
                    last_issue["project_layer"] = classify_issue_layer(last_issue["summary"])
                    last_issue["recommended_stage"] = LAYER_TO_BACKTRACK_STATE[last_issue["project_layer"]]
                    continue

            # Detect top-level list item vs plain paragraph
            is_list_item = bool(_TOP_LIST_ITEM_RE.match(line))
            cleaned = re.sub(r"^(?:[-*+•]+|(?:\d{1,3}|[A-Za-z]\d{1,2})[.)、:：])\s*", "", line).strip()
            if not cleaned:
                continue

            # Check inline severity prefix
            sev_override = None
            m_tag = _INLINE_SEV_PREFIX_RE.match(cleaned)
            if m_tag:
                sev_override = _map_severity_token(m_tag.group(1), default="major")
                cleaned = m_tag.group(2).strip()

            if not cleaned:
                continue

            # Respect section bucket when no explicit inline severity override is given
            if current_bucket == "ignore" and not sev_override:
                continue
            if current_bucket == "strength" and not sev_override:
                cs, _ = strip_bias_from_text(cleaned)
                if cs:
                    strengths.append(cs)
                last_issue = None
                continue
            if current_bucket == "summary" and not sev_override:
                cs, _ = strip_bias_from_text(cleaned)
                if cs:
                    summary_lines.append(cs)
                last_issue = None
                continue

            # If a non-list prose paragraph immediately follows an open issue in the same block without a new severity tag,
            # attach it as continuation rather than splitting one critique across multiple fake issues
            if not is_list_item and not sev_override and last_issue is not None:
                last_issue["summary"] = f"{last_issue['summary']} {cleaned}".strip()
                continue

            sev = sev_override or (current_bucket if current_bucket in VALID_ISSUE_SEVERITIES else "major")
            claim_match = re.search(r"\b(CLM-\d+)\b", cleaned)
            layer = classify_issue_layer(cleaned)
            new_issue = {
                "issue_id": f"EXT-{seq:03d}",
                "severity": sev,
                "category": "external_review",
                "project_layer": layer,
                "recommended_stage": LAYER_TO_BACKTRACK_STATE[layer],
                "target_claim_id": claim_match.group(1) if claim_match else None,
                "summary": cleaned,
                "recommendation": f"Address this external review issue at the `{layer}` layer and re-verify downstream artifacts.",
                "status": "open",
            }
            issues.append(new_issue)
            last_issue = new_issue
            seq += 1

        summary = " ".join(summary_lines[:3]).strip()
        if not summary:
            summary = f"Imported external review containing {len(issues)} actionable project-wide issue(s)."
        verdict = _compute_verdict(issues, qualitative_review_status="recorded")

    # Hard rule: open blockers or majors can never have verdict == "pass"
    if verdict == "pass" and any(
        i["severity"] in ("blocker", "major") and i["status"] == "open" for i in issues
    ):
        verdict = "revise"

    return {
        "verdict": verdict,
        "summary": summary,
        "strengths": strengths,
        "issues": issues,
        "stripped_hype_hits": stripped_hype_count,
    }


def import_external_review(
    workspace: str | Path,
    *,
    review_text: str | None = None,
    review_file: str | Path | None = None,
    reviewer_model: str = "external_model",
    domain_override: str | None = None,
    venue_override: str | None = None,
) -> dict[str, Any]:
    """Mode 2b Step 2 / Mode 2c ingestion: normalize & save an external review into reviews/EXT_REV-*.json."""
    if not review_text and not review_file:
        raise ValueError("Provide either review_text or review_file.")
    if review_file:
        p = Path(review_file).expanduser().resolve()
        if not p.is_file():
            raise FileNotFoundError(f"External review file not found: {p}")
        raw_text = p.read_text(encoding="utf-8", errors="replace")
    else:
        raw_text = str(review_text)

    ws = Path(workspace).resolve()
    state = load_state(ws)
    rubric = resolve_review_rubric(ws, domain_override=domain_override, venue_override=venue_override)
    parsed = parse_external_review_text(raw_text)

    reviews_dir = ws_path(ws, "reviews")
    raw_dir = reviews_dir / "external_raw"
    review_id = _next_seq_id(reviews_dir, "EXT_REV")

    raw_saved = atomic_write_text(raw_dir / f"{review_id}_raw.md", raw_text)
    backtrack_state = _deepest_backtrack_state(parsed["issues"])

    review_record: dict[str, Any] = {
        "schema_version": "1.0",
        "review_id": review_id,
        "round": int(state.get("round", 0)),
        "stage": state.get("current_state"),
        "reviewer_role": "external_model_referee",
        "source_type": "external_review",
        "external_model": reviewer_model,
        "isolation_mode": "external_model",
        "qualitative_review_status": "recorded",
        "simulated_score_disallowed": True,
        "domain_id": rubric["domain_id"],
        "venue_id": rubric["venue_id"],
        "rubric": {k: v for k, v in rubric.items() if not k.endswith("_excerpt")},
        "verdict": parsed["verdict"],
        "recommended_backtrack_state": backtrack_state,
        "strengths": parsed["strengths"],
        "issues": parsed["issues"],
        "summary": parsed["summary"],
        "raw_review_path": raw_saved.relative_to(ws).as_posix(),
        "stripped_hype_hits": parsed["stripped_hype_hits"],
        "created_at": utc_now(),
    }

    rev_json_path = atomic_write_json(reviews_dir / f"{review_id}.json", review_record)
    report_md = format_peer_review_report_md(review_record)
    report_md_path = atomic_write_text(reviews_dir / f"{review_id}_report.md", report_md)

    append_event(
        ws,
        "external_review_imported",
        {
            "review_id": review_id,
            "external_model": reviewer_model,
            "verdict": review_record["verdict"],
            "issue_count": len(review_record["issues"]),
            "recommended_backtrack_state": backtrack_state,
        },
    )
    return {
        "ok": True,
        "review_id": review_id,
        "review_file": rev_json_path.relative_to(ws).as_posix(),
        "report_file": report_md_path.relative_to(ws).as_posix(),
        "raw_file": raw_saved.relative_to(ws).as_posix(),
        "external_model": reviewer_model,
        "verdict": review_record["verdict"],
        "issue_count": len(review_record["issues"]),
        "open_blockers": sum(1 for i in review_record["issues"] if i["severity"] == "blocker" and i["status"] == "open"),
        "open_majors": sum(1 for i in review_record["issues"] if i["severity"] == "major" and i["status"] == "open"),
        "open_minors": sum(1 for i in review_record["issues"] if i["severity"] == "minor" and i["status"] == "open"),
        "recommended_backtrack_state": backtrack_state,
        "review": review_record,
    }


# ---------------------------------------------------------------------------
# Feature 2 (Modes A / B / C): Project-Wide Revision Planning & Backtracking
# ---------------------------------------------------------------------------

def _find_latest_review(ws: Path, prefix: str) -> Path | None:
    reviews_dir = ws_path(ws, "reviews")
    if not reviews_dir.exists():
        return None
    matches = sorted(reviews_dir.glob(f"{prefix}-*.json"))
    return matches[-1] if matches else None


def _route_state_for_project_revision(
    ws: Path,
    target_state: str,
    *,
    revision_id: str,
    review_id: str,
    rationale: str,
) -> dict[str, Any]:
    """Move or reopen workspace cleanly to target_state for project-wide revision with full audit trail."""
    state = load_state(ws)
    cur = state["current_state"]
    if cur == target_state:
        return {"transitioned": False, "from_state": cur, "to_state": cur, "reopened": False}

    # If workspace is already at PACKAGE or STOP, record an audited reopen into DECIDE first
    reopened = False
    if cur in ("PACKAGE", "STOP"):
        state["previous_state"] = cur
        state["current_state"] = "DECIDE"
        state["paused"] = False
        state["pause_reason"] = None
        state["stop_reason"] = None
        state.setdefault("history", []).append(
            {
                "timestamp": utc_now(),
                "from_state": cur,
                "to_state": "DECIDE",
                "round": state.get("round", 0),
                "note": f"Reopened for project-wide revision ({revision_id} from {review_id})",
            }
        )
        save_state(ws, state)
        append_event(
            ws,
            "workspace_reopened_for_revision",
            {"from_state": cur, "to_state": "DECIDE", "revision_id": revision_id, "review_id": review_id},
        )
        cur = "DECIDE"
        reopened = True

    dec_type = (
        "pivot_topic"
        if target_state == "SCOUT"
        else ("narrow_scope" if target_state == "SPECIFY" else "revise")
    )
    record_decision(
        ws,
        decision_id=f"DEC-{revision_id}",
        decision_type=dec_type,
        rationale=rationale,
        to_state=target_state,
        evidence_refs=[
            f"{ws_rel(ws, 'reviews')}/{review_id}.json",
            f"{ws_rel(ws, 'revisions')}/{revision_id}.json",
        ],
    )

    # Walk legally through DECIDE if direct edge is unavailable
    if target_state in ALLOWED_TRANSITIONS.get(cur, set()):
        try:
            transition_state(ws, to_state=target_state, note=f"Project-wide revision {revision_id}")
            return {"transitioned": True, "from_state": cur, "to_state": target_state, "reopened": reopened}
        except Exception:
            pass

    if "DECIDE" in ALLOWED_TRANSITIONS.get(cur, set()) and cur != "DECIDE":
        transition_state(ws, to_state="DECIDE", note=f"Route to DECIDE for revision {revision_id}")
        cur = "DECIDE"

    if target_state in ALLOWED_TRANSITIONS.get(cur, set()):
        try:
            transition_state(ws, to_state=target_state, note=f"Project-wide revision {revision_id}")
            return {"transitioned": True, "from_state": cur, "to_state": target_state, "reopened": reopened}
        except Exception:
            pass

    # If target_state is WRITE_MODULAR/POLISH_WHOLE but blocked by open blockers, stay at EXECUTE/DECIDE
    fallback = "EXECUTE" if "EXECUTE" in ALLOWED_TRANSITIONS.get(cur, set()) else cur
    if fallback != cur:
        transition_state(ws, to_state=fallback, note=f"Project-wide revision {revision_id} (routed to {fallback})")
    return {"transitioned": fallback != cur, "from_state": cur, "to_state": fallback, "reopened": reopened}


def create_project_revision(
    workspace: str | Path,
    *,
    mode: str = "internal",
    review_id: str | None = None,
    external_file: str | Path | None = None,
    external_text: str | None = None,
    reviewer_model: str = "external_model",
    apply_backtrack: bool = False,
    loop_id: str | None = None,
    loop_round: int | None = None,
) -> dict[str, Any]:
    """Feature 2: Create a full project-wide revision plan across all layers (modes: internal / external-prompt / external)."""
    ws = Path(workspace).resolve()
    valid_modes = ("internal", "external-prompt", "external")
    if mode not in valid_modes:
        raise ValueError(f"Unsupported revision mode {mode!r}; choose from {valid_modes}")

    # Mode 2b Step 1: export external review prompt
    if mode == "external-prompt":
        return export_external_review_prompt(ws)

    # Resolve source review JSON
    if mode == "internal":
        if review_id:
            rev_path = ws_path(ws, "reviews") / f"{review_id}.json"
            if not rev_path.is_file():
                raise FileNotFoundError(f"Internal review not found: {rev_path}")
            review = load_json(rev_path)
        else:
            latest = _find_latest_review(ws, "PEER_REV")
            if latest is None:
                # Auto-run Feature 1 internal independent review if none exists yet!
                ran = run_independent_review(ws)
                review = ran["review"]
            else:
                review = load_json(latest)
    else:
        # Mode 2b Step 2 / Mode 2c: external review
        if external_file or external_text:
            imp = import_external_review(
                ws,
                review_text=external_text,
                review_file=external_file,
                reviewer_model=reviewer_model,
            )
            review = imp["review"]
        elif review_id:
            rev_path = ws_path(ws, "reviews") / f"{review_id}.json"
            if not rev_path.is_file():
                raise FileNotFoundError(f"External review not found: {rev_path}")
            review = load_json(rev_path)
        else:
            latest = _find_latest_review(ws, "EXT_REV")
            if latest is None:
                raise FileNotFoundError(
                    "No external review found. Pass --file <review.md> / --text \"...\" or run `easyaris revise --mode external-prompt` first."
                )
            review = load_json(latest)

    revisions_dir = ws_path(ws, "revisions")
    revision_id = _next_seq_id(revisions_dir, "REVISION")

    open_issues = [i for i in (review.get("issues") or []) if i.get("status") == "open"]
    workstreams: dict[str, list[dict[str, Any]]] = {layer: [] for layer in PROJECT_LAYER_ORDER}
    for iss in open_issues:
        layer = iss.get("project_layer") or classify_issue_layer(iss.get("summary", ""), iss.get("category", ""))
        if layer not in workstreams:
            layer = "experiments_baselines"
        workstreams[layer].append(iss)

    active_layers = [layer for layer in PROJECT_LAYER_ORDER if workstreams[layer]]
    backtrack_state = _deepest_backtrack_state(open_issues)

    revision_plan: dict[str, Any] = {
        "schema_version": "1.0",
        "revision_id": revision_id,
        "scope": "full_project",
        "mode": mode,
        "source_review_id": review["review_id"],
        "source_review_type": review.get("source_type", mode),
        "external_model": review.get("external_model"),
        "loop_id": loop_id,
        "loop_round": loop_round,
        "status": "open" if open_issues else "completed_no_action_needed",
        "recommended_backtrack_state": backtrack_state,
        "affected_layers": active_layers,
        "open_issue_count": len(open_issues),
        "workstreams": {layer: workstreams[layer] for layer in active_layers},
        "resolved_issue_ids": [],
        "completion_summary": None,
        "created_at": utc_now(),
    }

    backtrack_result = None
    if apply_backtrack and backtrack_state:
        backtrack_result = _route_state_for_project_revision(
            ws,
            backtrack_state,
            revision_id=revision_id,
            review_id=review["review_id"],
            rationale=f"Project-wide revision ({mode}) triggered by {review['review_id']} across layers {active_layers}.",
        )
        revision_plan["backtrack_applied"] = backtrack_result

    plan_json_path = atomic_write_json(revisions_dir / f"{revision_id}.json", revision_plan)
    plan_md = _format_revision_plan_md(revision_plan, review)
    plan_md_path = atomic_write_text(revisions_dir / f"{revision_id}_plan.md", plan_md)
    response_md = _format_revision_response_template_md(revision_plan)
    response_md_path = atomic_write_text(revisions_dir / f"{revision_id}_response.md", response_md)

    write_checkpoint(
        ws,
        summary_lines=[
            f"Created project-wide revision `{revision_id}` (mode=`{mode}`, source=`{review['review_id']}`, open_issues=`{len(open_issues)}`)",
            f"Affected project layers: {', '.join(active_layers) if active_layers else 'none'}",
        ],
        next_action=(
            f"Execute project-wide revisions starting from `{backtrack_state}` (upstream layers before manuscript), then run `easyaris revise complete --revision-id {revision_id} --summary \"...\"`."
            if open_issues
            else "No open revision items; proceed to final packaging."
        ),
    )

    append_event(
        ws,
        "project_revision_planned",
        {
            "revision_id": revision_id,
            "mode": mode,
            "source_review_id": review["review_id"],
            "affected_layers": active_layers,
            "open_issue_count": len(open_issues),
            "recommended_backtrack_state": backtrack_state,
            "backtrack_applied": bool(backtrack_result and backtrack_result.get("transitioned")),
        },
    )

    return {
        "ok": True,
        "revision_id": revision_id,
        "mode": mode,
        "source_review_id": review["review_id"],
        "plan_file": plan_md_path.relative_to(ws).as_posix(),
        "json_file": plan_json_path.relative_to(ws).as_posix(),
        "response_file": response_md_path.relative_to(ws).as_posix(),
        "affected_layers": active_layers,
        "open_issue_count": len(open_issues),
        "recommended_backtrack_state": backtrack_state,
        "backtrack_applied": backtrack_result,
        "plan_markdown": plan_md,
    }


def _format_revision_plan_md(plan: dict[str, Any], review: dict[str, Any]) -> str:
    lines = [
        f"# Project-Wide Revision Plan — `{plan['revision_id']}`",
        "",
        "> **Scope: Entire Research Project (NOT Manuscript Writing Alone).** Execute upstream changes (scope, literature, proofs, experiments, run logs) BEFORE updating manuscript text and figures, and propagate stale claims after every upstream edit.",
        "",
        f"- **Revision Mode:** `{plan['mode']}` | **Source Review:** `{plan['source_review_id']}` (`{plan['source_review_type']}`)",
        f"- **Open Issues:** `{plan['open_issue_count']}` | **Affected Project Layers:** `{', '.join(plan['affected_layers']) or 'none'}`",
        f"- **Recommended Workflow Backtrack Stage:** `{plan['recommended_backtrack_state'] or 'NONE'}`",
    ]
    if plan.get("external_model"):
        lines.append(f"- **External Reviewer / Model:** `{plan['external_model']}`")
    if plan.get("loop_id"):
        lines.append(f"- **Loop Context:** `{plan['loop_id']}` (Round `{plan['loop_round']}`)")

    lines.extend(["", "## Execution Order (Upstream Project Layers -> Downstream Presentation)", ""])
    if not plan["affected_layers"]:
        lines.append("- _Zero open issues in source review; no project revision required._")
    else:
        for idx, layer in enumerate(plan["affected_layers"], start=1):
            lines.append(f"### {idx}. {LAYER_LABELS[layer]}")
            lines.append("")
            for iss in plan["workstreams"][layer]:
                claim_str = f" (claim `{iss['target_claim_id']}`)" if iss.get("target_claim_id") else ""
                lines.append(
                    f"- [ ] **`{iss['issue_id']}`** [`{iss['severity']}`]{claim_str}: {iss['summary']}"
                )
                if iss.get("recommendation"):
                    lines.append(f"  - **Action:** {iss['recommendation']}")
            lines.append("")

    lines.extend(
        [
            "## Post-Revision Verification Checklist",
            "",
            "1. Re-run affected proofs/code and record any new experiment directories (`easyaris run record --run-dir runs/<new-run>`).",
            "2. Update `claims/ledger.jsonl` and run `easyaris check` (`validate --propagate-stale`) to catch downstream staleness.",
            "3. Sync `manuscript/` text, tables, figures, and `manuscript/claim_evidence.md` with updated verified results, then run `easyaris audit`.",
            f"4. Record completion: `easyaris revise complete --revision-id {plan['revision_id']} --summary \"...\" --resolved <ISSUE_IDS>`.",
            "",
        ]
    )
    return "\n".join(lines)


def _format_revision_response_template_md(plan: dict[str, Any]) -> str:
    lines = [
        f"# Point-by-Point Revision Response Log — `{plan['revision_id']}`",
        "",
        f"- **Source Review:** `{plan['source_review_id']}` | **Mode:** `{plan['mode']}` | **Status:** `{plan['status']}`",
        "",
        "| Issue ID | Severity | Project Layer | Status | Action Taken / Evidence Ref |",
        "| :--- | :---: | :--- | :---: | :--- |",
    ]
    for layer in plan["affected_layers"]:
        for iss in plan["workstreams"][layer]:
            st = "resolved" if iss["issue_id"] in (plan.get("resolved_issue_ids") or []) else iss.get("status", "open")
            note = iss.get("resolution_note", "_pending_")
            lines.append(f"| `{iss['issue_id']}` | `{iss['severity']}` | `{layer}` | `{st}` | {note} |")
    if not plan["affected_layers"]:
        lines.append("| - | - | - | `none` | No open issues |")
    lines.append("")
    return "\n".join(lines)


def complete_project_revision(
    workspace: str | Path,
    revision_id: str,
    *,
    summary: str,
    resolved_issue_ids: list[str] | None = None,
    resolve_all: bool = False,
) -> dict[str, Any]:
    """Record completion of a project-wide revision, update source review issue statuses, and validate workspace."""
    ws = Path(workspace).resolve()
    rev_plan_path = ws_path(ws, "revisions") / f"{revision_id}.json"
    if not rev_plan_path.is_file():
        raise FileNotFoundError(f"Revision plan not found: {rev_plan_path}")
    plan = load_json(rev_plan_path)

    src_rev_id = plan["source_review_id"]
    src_rev_path = ws_path(ws, "reviews") / f"{src_rev_id}.json"
    resolved_set = set(resolved_issue_ids or [])

    updated_resolved: list[str] = list(plan.get("resolved_issue_ids") or [])
    if src_rev_path.is_file():
        src_rev = load_json(src_rev_path)
        for iss in src_rev.get("issues") or []:
            iid = iss.get("issue_id")
            if resolve_all or (iid in resolved_set):
                iss["status"] = "resolved"
                iss["resolution_note"] = summary
                if iid and iid not in updated_resolved:
                    updated_resolved.append(iid)
        src_rev["verdict"] = _compute_verdict(
            src_rev.get("issues") or [],
            qualitative_review_status=str(src_rev.get("qualitative_review_status") or "recorded"),
        )
        src_rev["recommended_backtrack_state"] = _deepest_backtrack_state(src_rev.get("issues") or [])
        src_rev["updated_at"] = utc_now()
        atomic_write_json(src_rev_path, src_rev)
        atomic_write_text(ws_path(ws, "reviews") / f"{src_rev_id}_report.md", format_peer_review_report_md(src_rev))

    for layer_issues in (plan.get("workstreams") or {}).values():
        for iss in layer_issues:
            if resolve_all or (iss.get("issue_id") in resolved_set):
                iss["status"] = "resolved"
                iss["resolution_note"] = summary

    plan["resolved_issue_ids"] = updated_resolved
    plan["completion_summary"] = summary
    plan["completed_at"] = utc_now()
    remaining_open = sum(
        1
        for layer_issues in (plan.get("workstreams") or {}).values()
        for iss in layer_issues
        if iss.get("status") == "open"
    )
    plan["status"] = "completed" if remaining_open == 0 else "partially_completed"
    atomic_write_json(rev_plan_path, plan)
    atomic_write_text(ws_path(ws, "revisions") / f"{revision_id}_response.md", _format_revision_response_template_md(plan))

    audit = validate_workspace(ws, propagate_stale=True)
    append_event(
        ws,
        "project_revision_completed",
        {
            "revision_id": revision_id,
            "source_review_id": src_rev_id,
            "status": plan["status"],
            "resolved_count": len(updated_resolved),
            "remaining_open": remaining_open,
            "audit_ok": audit["ok"],
        },
    )
    return {
        "ok": True,
        "revision_id": revision_id,
        "source_review_id": src_rev_id,
        "status": plan["status"],
        "resolved_issue_ids": updated_resolved,
        "remaining_open": remaining_open,
        "workspace_audit_ok": audit["ok"],
        "stale_claims": audit["claims"]["stale_claims"],
        "open_blockers": audit["reviews"]["open_blockers"],
    }


# ---------------------------------------------------------------------------
# Feature 3: Configurable Multi-Round Review/Revision Loop (Default 5 Rounds)
# ---------------------------------------------------------------------------

def _loop_state_path(ws: Path) -> Path:
    return ws_path(ws, "revisions") / "loop_state.json"


def get_default_review_rounds(workspace: str | Path) -> int:
    ws = Path(workspace).resolve()
    state = load_state(ws)
    cfg = state.get("review_revision_config") or {}
    val = cfg.get("default_rounds", DEFAULT_REVIEW_REVISION_ROUNDS)
    try:
        iv = int(val)
        return iv if iv >= 1 else DEFAULT_REVIEW_REVISION_ROUNDS
    except (TypeError, ValueError):
        return DEFAULT_REVIEW_REVISION_ROUNDS


def get_default_panel_preset(workspace: str | Path) -> str:
    ws = Path(workspace).resolve()
    state = load_state(ws)
    cfg = state.get("review_revision_config") or {}
    val = str(cfg.get("panel_preset") or DEFAULT_PANEL_PRESET).strip().lower()
    return val if val in VALID_PANEL_PRESETS else DEFAULT_PANEL_PRESET


def configure_review_loop(
    workspace: str | Path,
    *,
    default_rounds: int | None = None,
    panel_preset: str | None = None,
) -> dict[str, Any]:
    """Customize workspace default multi-round review/revision round count (default: 5) and panel preset."""
    if default_rounds is None and panel_preset is None:
        raise ValueError("Specify at least one of default_rounds or panel_preset.")
    if default_rounds is not None and (default_rounds < 1 or default_rounds > 50):
        raise ValueError("default_rounds must be between 1 and 50.")
    if panel_preset is not None and panel_preset not in VALID_PANEL_PRESETS:
        raise ValueError(f"panel_preset must be one of {VALID_PANEL_PRESETS}.")

    ws = Path(workspace).resolve()
    state = load_state(ws)
    cfg = dict(state.get("review_revision_config") or {})
    if default_rounds is not None:
        cfg["default_rounds"] = int(default_rounds)
    else:
        cfg.setdefault("default_rounds", DEFAULT_REVIEW_REVISION_ROUNDS)
    if panel_preset is not None:
        cfg["panel_preset"] = panel_preset
    else:
        cfg.setdefault("panel_preset", DEFAULT_PANEL_PRESET)
    cfg.setdefault("review_mode", "internal")
    cfg.setdefault("require_user_continue_each_round", True)
    state["review_revision_config"] = cfg
    save_state(ws, state)
    append_event(
        ws,
        "review_loop_configured",
        {
            "default_rounds": cfg["default_rounds"],
            "panel_preset": cfg["panel_preset"],
        },
    )
    return {
        "ok": True,
        "workspace": str(ws),
        "review_revision_config": cfg,
    }


def _write_loop_final_summary(ws: Path, loop: dict[str, Any]) -> Path:
    lines = [
        f"# Multi-Round Review & Revision Summary — `{loop['loop_id']}`",
        "",
        f"- **Final Status:** `{loop['status']}`",
        f"- **Completed Rounds:** `{loop['current_round']} / {loop['max_rounds']}` (workspace default: `{loop['default_rounds_snapshot']}`)",
        f"- **Review Mode:** `{loop['review_mode']}` | **Panel Preset:** `{loop.get('panel_preset', DEFAULT_PANEL_PRESET)}`",
    ]
    if loop.get("stop_reason"):
        lines.append(f"- **Stop Reason:** {loop['stop_reason']}")
    lines.extend(["", "## Round-by-Round History", ""])
    lines.append("| Round | Review ID | Source | Qualitative Status | Verdict | Blockers | Majors | Minors | Revision Plan | User Decision |")
    lines.append("| :-: | :--- | :--- | :---: | :---: | :-: | :-: | :-: | :--- | :--- |")
    for r in loop.get("rounds_history", []):
        lines.append(
            f"| {r['round']} | `{r['review_id']}` | `{r.get('review_source', 'internal')}` | "
            f"`{r.get('qualitative_review_status', 'recorded')}` | `{r['verdict']}` | "
            f"{r['open_blockers']} | {r['open_majors']} | {r['open_minors']} | `{r.get('revision_id') or '-'}` | `{r.get('user_decision') or '-'}` |"
        )
    lines.append("")
    summary_path = ws_path(ws, "reviews") / f"{loop['loop_id']}_FINAL_SUMMARY.md"
    return atomic_write_text(summary_path, "\n".join(lines))


def start_review_loop(
    workspace: str | Path,
    *,
    rounds: int | None = None,
    default_rounds: int | None = None,
    domain_override: str | None = None,
    venue_override: str | None = None,
    panel_preset: str | None = None,
    personas: list[str] | None = None,
    stop_on_pass: bool = False,
    min_rounds: int | None = None,
) -> dict[str, Any]:
    """Feature 3: Start a configurable multi-round internal review/revision loop (default 5 rounds).

    Runs Round 1 using Feature 1's internal independent multi-persona review, generates Round 1's
    Review Report and project-wide Revision Plan, and pauses cleanly for qualitative panel critiques,
    upstream revisions, and user decision (continue vs. manual stop). Never converges prematurely from
    deterministic pre-audit alone.
    """
    ws = Path(workspace).resolve()
    if default_rounds is not None:
        configure_review_loop(ws, default_rounds=default_rounds)

    configured_default = get_default_review_rounds(ws)
    eff_panel_preset = panel_preset or get_default_panel_preset(ws)
    # Validate panel preset / personas immediately before persisting loop state
    resolved_personas = resolve_panel_personas(eff_panel_preset, custom_personas=personas)

    max_rounds = int(rounds) if rounds is not None else configured_default
    if max_rounds < 1 or max_rounds > 50:
        raise ValueError("rounds must be between 1 and 50.")

    if min_rounds is not None:
        if min_rounds < 1 or min_rounds > max_rounds:
            raise ValueError(f"min_rounds must be between 1 and {max_rounds}.")
        eff_min_rounds = int(min_rounds)
    else:
        # Even when --stop-on-pass is requested on a multi-round loop, require at least 2 verified rounds
        # (unless max_rounds == 1 or --min-rounds 1 is explicitly specified) to prevent Round-1 premature stops.
        eff_min_rounds = min(2, max_rounds) if stop_on_pass else 1

    revisions_dir = ws_path(ws, "revisions")
    revisions_dir.mkdir(parents=True, exist_ok=True)
    existing_summaries = sorted((ws_path(ws, "reviews")).glob("LOOP-*_FINAL_SUMMARY.md")) if (ws_path(ws, "reviews")).exists() else []
    loop_seq = len(existing_summaries) + 1
    if _loop_state_path(ws).exists():
        prev_loop = load_json(_loop_state_path(ws))
        m = re.search(r"LOOP-(\d+)", str(prev_loop.get("loop_id", "")))
        if m:
            loop_seq = max(loop_seq, int(m.group(1)) + 1)
    loop_id = f"LOOP-{loop_seq:03d}"

    loop: dict[str, Any] = {
        "schema_version": "1.0",
        "loop_id": loop_id,
        "status": "running",
        "review_mode": "internal",
        "panel_preset": eff_panel_preset if not personas else "custom",
        "expected_personas": resolved_personas,
        "max_rounds": max_rounds,
        "min_rounds": eff_min_rounds,
        "default_rounds_snapshot": configured_default,
        "current_round": 0,
        "rounds_remaining": max_rounds,
        "stop_on_pass": bool(stop_on_pass),
        "domain_override": domain_override,
        "venue_override": venue_override,
        "awaiting_user_after_round": False,
        "rounds_history": [],
        "created_at": utc_now(),
        "updated_at": utc_now(),
    }
    atomic_write_json(_loop_state_path(ws), loop)
    append_event(
        ws,
        "review_loop_started",
        {
            "loop_id": loop_id,
            "max_rounds": max_rounds,
            "min_rounds": eff_min_rounds,
            "review_mode": "internal",
            "panel_preset": loop["panel_preset"],
            "expected_personas": resolved_personas,
            "stop_on_pass": bool(stop_on_pass),
        },
    )
    return _execute_loop_round(ws, loop)


def _execute_loop_round(
    ws: Path,
    loop: dict[str, Any],
    *,
    external_review_file: str | Path | None = None,
    external_review_text: str | None = None,
    reviewer_model: str = "external_model",
) -> dict[str, Any]:
    rnd = int(loop["current_round"]) + 1
    max_rounds = int(loop["max_rounds"])
    remaining = max(0, max_rounds - rnd)

    # Load previous round's review for delta reporting
    prev_review = None
    if loop["rounds_history"]:
        prev_id = loop["rounds_history"][-1]["review_id"]
        prev_path = ws_path(ws, "reviews") / f"{prev_id}.json"
        if prev_path.is_file():
            prev_review = load_json(prev_path)

    report_filename = f"{loop['loop_id']}_R{rnd:02d}_report.md"
    provisional_meta = {
        "loop_id": loop["loop_id"],
        "current_round": rnd,
        "max_rounds": max_rounds,
        "rounds_remaining": remaining,
        "status": "awaiting_user_decision" if remaining > 0 else "completed",
    }

    # Within default rounds, always use Feature 1 internal independent review unless user explicitly passes external review
    if external_review_file or external_review_text:
        rev_res = import_external_review(
            ws,
            review_text=external_review_text,
            review_file=external_review_file,
            reviewer_model=reviewer_model,
            domain_override=loop.get("domain_override"),
            venue_override=loop.get("venue_override"),
        )
        review_source = "external"
        review_obj = rev_res["review"]
        report_md = format_peer_review_report_md(review_obj, loop_meta=provisional_meta)
        report_path = atomic_write_text(ws_path(ws, "reviews") / report_filename, report_md)
        report_rel = report_path.relative_to(ws).as_posix()
    else:
        custom_personas = loop.get("expected_personas") if loop.get("panel_preset") == "custom" else None
        rev_res = run_independent_review(
            ws,
            domain_override=loop.get("domain_override"),
            venue_override=loop.get("venue_override"),
            loop_meta=provisional_meta,
            prev_review=prev_review,
            report_filename=report_filename,
            panel_preset=None if custom_personas else loop.get("panel_preset"),
            personas=custom_personas,
        )
        review_source = "internal"
        review_obj = rev_res["review"]
        report_rel = rev_res["report_file"]
        report_md = rev_res["report_markdown"]

    # Build project-wide revision plan for this round
    plan_res = create_project_revision(
        ws,
        mode="external" if review_source == "external" else "internal",
        review_id=review_obj["review_id"],
        loop_id=loop["loop_id"],
        loop_round=rnd,
    )

    # Anti-premature-convergence guard:
    # 1. Deterministic pre-audit alone (`pending_panel_review`) can NEVER converge a loop.
    # 2. Even with `--stop-on-pass`, convergence requires recorded qualitative review, `rnd >= min_rounds`,
    #    verdict == "pass", AND zero open blockers, majors, and minors.
    qual_status = str(review_obj.get("qualitative_review_status") or "recorded")
    min_rounds = int(loop.get("min_rounds", 1))
    converged = bool(
        loop.get("stop_on_pass")
        and qual_status == "recorded"
        and rnd >= min_rounds
        and rev_res["verdict"] == "pass"
        and rev_res["open_blockers"] == 0
        and rev_res["open_majors"] == 0
        and rev_res["open_minors"] == 0
    )
    if converged:
        next_status = "converged"
    elif rnd >= max_rounds:
        next_status = "completed"
    else:
        next_status = "awaiting_user_decision"

    final_meta = {
        "loop_id": loop["loop_id"],
        "current_round": rnd,
        "max_rounds": max_rounds,
        "rounds_remaining": remaining,
        "status": next_status,
        "current_revision_plan": plan_res["plan_file"],
    }
    report_md = format_peer_review_report_md(
        review_obj,
        loop_meta=final_meta,
        delta_from_prev=None
        if prev_review is None
        else {
            "prev_review_id": prev_review.get("review_id"),
            "prev_blockers": sum(
                1 for i in (prev_review.get("issues") or []) if i.get("severity") == "blocker" and i.get("status") == "open"
            ),
            "prev_majors": sum(
                1 for i in (prev_review.get("issues") or []) if i.get("severity") == "major" and i.get("status") == "open"
            ),
            "prev_minors": sum(
                1 for i in (prev_review.get("issues") or []) if i.get("severity") == "minor" and i.get("status") == "open"
            ),
            "delta_blockers": rev_res["open_blockers"]
            - sum(1 for i in (prev_review.get("issues") or []) if i.get("severity") == "blocker" and i.get("status") == "open"),
            "delta_majors": rev_res["open_majors"]
            - sum(1 for i in (prev_review.get("issues") or []) if i.get("severity") == "major" and i.get("status") == "open"),
            "delta_minors": rev_res["open_minors"]
            - sum(1 for i in (prev_review.get("issues") or []) if i.get("severity") == "minor" and i.get("status") == "open"),
        },
    )
    atomic_write_text(ws / report_rel, report_md)

    panel_cfg = review_obj.get("panel_config") or {}
    round_entry = {
        "round": rnd,
        "review_id": review_obj["review_id"],
        "review_source": review_source,
        "qualitative_review_status": qual_status,
        "panel_preset": panel_cfg.get("preset", loop.get("panel_preset", DEFAULT_PANEL_PRESET)),
        "expected_personas": list(panel_cfg.get("expected_personas") or []),
        "panel_members": [],
        "panel_manifest": panel_cfg.get("panel_manifest"),
        "report_file": report_rel,
        "revision_id": plan_res["revision_id"],
        "revision_plan_file": plan_res["plan_file"],
        "verdict": rev_res["verdict"],
        "open_blockers": rev_res["open_blockers"],
        "open_majors": rev_res["open_majors"],
        "open_minors": rev_res["open_minors"],
        "recommended_backtrack_state": rev_res["recommended_backtrack_state"],
        "user_decision": "awaiting" if next_status == "awaiting_user_decision" else "completed",
        "timestamp": utc_now(),
    }

    loop["current_round"] = rnd
    loop["rounds_remaining"] = remaining
    loop["status"] = next_status
    loop["awaiting_user_after_round"] = next_status == "awaiting_user_decision"
    loop["rounds_history"].append(round_entry)
    loop["updated_at"] = utc_now()

    final_summary_file = None
    state = load_state(ws)
    if next_status == "awaiting_user_decision":
        state["paused"] = True
        state["pause_reason"] = (
            f"Review/Revision loop {loop['loop_id']} Round {rnd}/{max_rounds} "
            f"(qualitative_status={qual_status}, report={report_rel}). "
            f"Record panel critiques via `easyaris review-loop record-panel`, apply revisions, then continue to Round {rnd + 1} or stop manually."
        )
        save_state(ws, state)
    else:
        state["paused"] = False
        state["pause_reason"] = None
        save_state(ws, state)
        final_summary_path = _write_loop_final_summary(ws, loop)
        final_summary_file = final_summary_path.relative_to(ws).as_posix()
        loop["final_summary_file"] = final_summary_file

    atomic_write_json(_loop_state_path(ws), loop)
    append_event(
        ws,
        "review_loop_round_completed",
        {
            "loop_id": loop["loop_id"],
            "round": rnd,
            "max_rounds": max_rounds,
            "status": next_status,
            "review_id": review_obj["review_id"],
            "qualitative_review_status": qual_status,
            "panel_preset": round_entry["panel_preset"],
            "revision_id": plan_res["revision_id"],
            "report_file": report_rel,
            "verdict": rev_res["verdict"],
        },
    )

    return {
        "ok": True,
        "loop_id": loop["loop_id"],
        "status": next_status,
        "current_round": rnd,
        "max_rounds": max_rounds,
        "min_rounds": min_rounds,
        "rounds_remaining": remaining,
        "awaiting_user_decision": next_status == "awaiting_user_decision",
        "review_id": review_obj["review_id"],
        "qualitative_review_status": qual_status,
        "panel_preset": round_entry["panel_preset"],
        "expected_personas": round_entry["expected_personas"],
        "panel_dir": panel_cfg.get("panel_dir"),
        "panel_manifest": panel_cfg.get("panel_manifest"),
        "report_file": report_rel,
        "revision_id": plan_res["revision_id"],
        "revision_plan_file": plan_res["plan_file"],
        "final_summary_file": final_summary_file,
        "verdict": rev_res["verdict"],
        "open_blockers": rev_res["open_blockers"],
        "open_majors": rev_res["open_majors"],
        "open_minors": rev_res["open_minors"],
        "user_choices": (
            {
                "record_panel": "easyaris review-loop record-panel --panel-file <panel_results.json>",
                "continue": "easyaris review-loop continue --summary \"<what was revised>\"",
                "stop": "easyaris review-loop stop --reason \"<reason>\"",
            }
            if next_status == "awaiting_user_decision"
            else None
        ),
        "report_markdown": report_md,
    }


def _load_panel_submissions_from_path(
    *,
    panel_file: Path | None = None,
    panel_dir: Path | None = None,
) -> dict[str, dict[str, Any]]:
    """Load persona submission dict from a batch JSON file or directory of <persona>.json files."""
    submissions: dict[str, dict[str, Any]] = {}
    if panel_file is not None:
        raw = load_json(panel_file)
        if isinstance(raw, dict):
            container = raw.get("panel_reviews") if isinstance(raw.get("panel_reviews"), dict) else raw
            if isinstance(container, dict):
                for k, v in container.items():
                    if isinstance(v, dict):
                        submissions[str(k)] = v
        elif isinstance(raw, list):
            for entry in raw:
                if not isinstance(entry, dict):
                    continue
                pid = str(entry.get("persona_id") or entry.get("reviewer_persona") or "").strip()
                if not pid:
                    raise ValueError("Each entry in panel list must include 'persona_id' or 'reviewer_persona'.")
                submissions[pid] = entry
        else:
            raise ValueError("Panel file must be a JSON object mapping persona_id -> review, or a JSON list.")
    if panel_dir is not None:
        if not panel_dir.is_dir():
            raise FileNotFoundError(f"Panel directory not found: {panel_dir}")
        for jf in sorted(panel_dir.glob("*.json")):
            if jf.name == "panel_manifest.json":
                continue
            data = load_json(jf)
            if not isinstance(data, dict):
                continue
            pid = str(data.get("persona_id") or data.get("reviewer_persona") or jf.stem).strip()
            submissions[pid] = data
    if not submissions:
        raise ValueError("No persona review entries found in supplied panel input.")
    return submissions


def record_loop_panel_review(
    workspace: str | Path,
    *,
    submissions: dict[str, dict[str, Any]] | None = None,
    persona: str | None = None,
    issues: list[dict[str, Any]] | None = None,
    strengths: list[str] | None = None,
    summary: str | None = None,
    verdict: str | None = None,
    attempted_falsifications: list[Any] | None = None,
    execution_mode: str = "parallel_isolated_subagents",
    isolation_mode: str = "subagent",
) -> dict[str, Any]:
    """Record parallel multi-persona panel critiques directly into the active loop round's review."""
    ws = Path(workspace).resolve()
    lp = _loop_state_path(ws)
    if not lp.is_file():
        raise FileNotFoundError("No active review/revision loop found. Start one with `easyaris review-loop start`.")
    loop = load_json(lp)
    if not loop.get("rounds_history"):
        raise ValueError(f"Loop `{loop.get('loop_id')}` has no round history yet.")
    current_review_id = loop["rounds_history"][-1]["review_id"]

    if submissions is not None:
        return record_panel_reviews(
            ws,
            current_review_id,
            submissions,
            execution_mode=execution_mode,
            isolation_mode=isolation_mode,
        )
    if persona:
        return record_referee_findings(
            ws,
            current_review_id,
            issues=issues or [],
            strengths=strengths,
            summary=summary,
            verdict=verdict,
            persona=persona,
            attempted_falsifications=attempted_falsifications,
            execution_mode=execution_mode,
            isolation_mode=isolation_mode,
        )
    raise ValueError("Provide either submissions (batch panel) or persona + issues.")


def continue_review_loop(
    workspace: str | Path,
    *,
    revision_summary: str | None = None,
    resolved_issue_ids: list[str] | None = None,
    resolve_all: bool = False,
    external_review_file: str | Path | None = None,
    external_review_text: str | None = None,
    reviewer_model: str = "external_model",
) -> dict[str, Any]:
    """User chooses to continue the multi-round review/revision loop to the next round."""
    ws = Path(workspace).resolve()
    lp = _loop_state_path(ws)
    if not lp.is_file():
        raise FileNotFoundError("No active review/revision loop found. Start one with `easyaris review-loop start`.")
    loop = load_json(lp)
    if loop["status"] in ("completed", "stopped_by_user", "converged"):
        raise ValueError(
            f"Loop `{loop['loop_id']}` is already `{loop['status']}` "
            f"(completed {loop['current_round']}/{loop['max_rounds']} rounds). Start a new loop with `easyaris review-loop start`."
        )

    # Mark previous round's user decision as 'continue' and optionally record revision completion
    if loop["rounds_history"]:
        last = loop["rounds_history"][-1]
        last["user_decision"] = "continue"
        if revision_summary or resolved_issue_ids or resolve_all:
            complete_project_revision(
                ws,
                last["revision_id"],
                summary=revision_summary or f"Completed Round {last['round']} project-wide revision.",
                resolved_issue_ids=resolved_issue_ids,
                resolve_all=resolve_all,
            )

    if int(loop["current_round"]) >= int(loop["max_rounds"]):
        loop["status"] = "completed"
        loop["awaiting_user_after_round"] = False
        loop["rounds_remaining"] = 0
        final_path = _write_loop_final_summary(ws, loop)
        loop["final_summary_file"] = final_path.relative_to(ws).as_posix()
        atomic_write_json(lp, loop)
        return {
            "ok": True,
            "loop_id": loop["loop_id"],
            "status": "completed",
            "current_round": loop["current_round"],
            "max_rounds": loop["max_rounds"],
            "rounds_remaining": 0,
            "final_summary_file": loop["final_summary_file"],
        }

    return _execute_loop_round(
        ws,
        loop,
        external_review_file=external_review_file,
        external_review_text=external_review_text,
        reviewer_model=reviewer_model,
    )


def stop_review_loop(
    workspace: str | Path,
    *,
    reason: str = "Stopped manually by user after reviewing round report.",
) -> dict[str, Any]:
    """Manually stop the multi-round review/revision loop and save a clean final summary."""
    ws = Path(workspace).resolve()
    lp = _loop_state_path(ws)
    if not lp.is_file():
        raise FileNotFoundError("No review/revision loop found in workspace.")
    loop = load_json(lp)
    if loop["rounds_history"] and loop["rounds_history"][-1].get("user_decision") == "awaiting":
        loop["rounds_history"][-1]["user_decision"] = "stop"
    loop["status"] = "stopped_by_user"
    loop["stop_reason"] = reason
    loop["awaiting_user_after_round"] = False
    loop["updated_at"] = utc_now()

    final_path = _write_loop_final_summary(ws, loop)
    loop["final_summary_file"] = final_path.relative_to(ws).as_posix()
    atomic_write_json(lp, loop)

    state = load_state(ws)
    if state.get("paused"):
        state["paused"] = False
        state["pause_reason"] = None
        save_state(ws, state)

    append_event(
        ws,
        "review_loop_stopped_by_user",
        {
            "loop_id": loop["loop_id"],
            "completed_rounds": loop["current_round"],
            "max_rounds": loop["max_rounds"],
            "reason": reason,
            "final_summary_file": loop["final_summary_file"],
        },
    )
    return {
        "ok": True,
        "loop_id": loop["loop_id"],
        "status": "stopped_by_user",
        "completed_rounds": loop["current_round"],
        "max_rounds": loop["max_rounds"],
        "rounds_remaining": loop["rounds_remaining"],
        "reason": reason,
        "final_summary_file": loop["final_summary_file"],
    }


def get_review_loop_status(workspace: str | Path) -> dict[str, Any]:
    ws = Path(workspace).resolve()
    default_rounds = get_default_review_rounds(ws)
    default_panel = get_default_panel_preset(ws)
    lp = _loop_state_path(ws)
    if not lp.is_file():
        return {
            "active": False,
            "default_rounds": default_rounds,
            "default_panel_preset": default_panel,
            "loop": None,
        }
    loop = load_json(lp)
    return {
        "active": loop.get("status") in ("running", "awaiting_user_decision"),
        "default_rounds": default_rounds,
        "default_panel_preset": default_panel,
        "loop": loop,
    }


def format_loop_status_markdown(status_obj: dict[str, Any]) -> str:
    lines = [
        "# Multi-Round Review / Revision Loop Status",
        "",
        f"- **Workspace Default Rounds:** `{status_obj['default_rounds']}` | **Default Panel Preset:** `{status_obj.get('default_panel_preset', DEFAULT_PANEL_PRESET)}` (change via `easyaris review-loop config --default-rounds <N> --panel standard|deep|single`)",
    ]
    loop = status_obj.get("loop")
    if not loop:
        lines.append("- **Active Loop:** _None yet._ Start with `easyaris review-loop start`.")
        lines.append("")
        return "\n".join(lines)

    lines.extend(
        [
            f"- **Loop ID:** `{loop['loop_id']}` | **Status:** `{loop['status']}`",
            f"- **Progress:** Round `{loop['current_round']} / {loop['max_rounds']}` (remaining: `{loop['rounds_remaining']}`)",
            f"- **Review Mode:** `{loop['review_mode']}` | **Panel Preset:** `{loop.get('panel_preset', DEFAULT_PANEL_PRESET)}` | **Stop-on-Pass:** `{loop.get('stop_on_pass', False)}` (min rounds: `{loop.get('min_rounds', 1)}`)",
            "",
            "| Round | Review | Panel Status | Verdict | Blockers / Majors / Minors | Report | Revision Plan | Decision |",
            "| :-: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |",
        ]
    )
    for r in loop.get("rounds_history", []):
        lines.append(
            f"| {r['round']} | `{r['review_id']}` | `{r.get('qualitative_review_status', 'recorded')}` | `{r['verdict']}` | "
            f"{r['open_blockers']} / {r['open_majors']} / {r['open_minors']} | "
            f"`{r['report_file']}` | `{r['revision_plan_file']}` | `{r.get('user_decision')}` |"
        )
    if loop["status"] == "awaiting_user_decision":
        lines.extend(
            [
                "",
                "**Next Action:**",
                "- Record Round panel critiques (if pending): `easyaris review-loop record-panel --panel-file <panel_results.json>`",
                f"- Continue to Round {loop['current_round'] + 1}: `easyaris review-loop continue --summary \"<changes made>\"`",
                "- Stop manually: `easyaris review-loop stop --reason \"<reason>\"`",
            ]
        )
    elif loop.get("final_summary_file"):
        lines.extend(["", f"- **Final Summary Report:** `{loop['final_summary_file']}`"])
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI Entrypoints: peer-review, revise, review-loop
# ---------------------------------------------------------------------------

def main_peer_review(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    # Default subcommand to `run` if omitted or starts with a flag (except -h/--help)
    subcommands = {"run", "prompt", "import", "record", "rubric"}
    if not args or (args[0].startswith("-") and args[0] not in ("-h", "--help")):
        args = ["run", *args]
    elif args[0] not in subcommands and args[0] not in ("-h", "--help"):
        # Treat positional workspace path as `run <workspace>`
        args = ["run", *args]

    parser = argparse.ArgumentParser(
        prog="easyaris peer-review",
        description="Domain/venue-routed independent multi-persona paper/research review on full workspace deliverables.",
    )
    sub = parser.add_subparsers(dest="action", required=True)

    p_run = sub.add_parser("run", help="Run full-project independent review and emit a Review Report + parallel persona panel packets")
    p_run.add_argument("workspace_pos", nargs="?", default=None)
    p_run.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    p_run.add_argument("--domain", default=None, help="Optional domain ID override")
    p_run.add_argument("--venue", default=None, help="Optional venue ID override")
    p_run.add_argument("--prompt", default=None, help="Optional prompt to auto-route domain/venue rubric")
    p_run.add_argument("--panel", dest="panel_preset", default=None, choices=VALID_PANEL_PRESETS, help="Review panel preset: standard (3 personas), deep (4 personas), or single")
    p_run.add_argument("--personas", default=None, help="Comma-separated custom reviewer persona IDs overriding --panel")
    p_run.add_argument("--json", dest="as_json", action="store_true", help="Print structured JSON output")

    p_rub = sub.add_parser("rubric", help="Inspect the auto-routed domain & venue review rubric")
    p_rub.add_argument("-w", "--workspace", default=None)
    p_rub.add_argument("--domain", default=None)
    p_rub.add_argument("--venue", default=None)
    p_rub.add_argument("--prompt", default=None)

    p_prompt = sub.add_parser("prompt", help="Export a self-contained prompt for an external model to review")
    p_prompt.add_argument("-w", "--workspace", default=None)
    p_prompt.add_argument("--domain", default=None)
    p_prompt.add_argument("--venue", default=None)
    p_prompt.add_argument("--out", type=Path, default=None)
    p_prompt.add_argument("--json", dest="as_json", action="store_true")

    p_imp = sub.add_parser("import", help="Import an external model's review (file or text)")
    p_imp.add_argument("-w", "--workspace", default=None)
    p_imp.add_argument("--file", dest="review_file", type=Path, default=None)
    p_imp.add_argument("--text", dest="review_text", default=None)
    p_imp.add_argument("--model", dest="reviewer_model", default="external_model")
    p_imp.add_argument("--json", dest="as_json", action="store_true")

    p_rec = sub.add_parser("record", help="Record isolated referee or parallel multi-persona findings into a PEER_REV record")
    p_rec.add_argument("-w", "--workspace", default=None)
    p_rec.add_argument("--review-id", required=True)
    p_rec.add_argument("--issues-file", type=Path, default=None, help="JSON file with list of issues or {issues, strengths, summary, verdict, attempted_falsifications}")
    p_rec.add_argument("--persona", default=None, choices=sorted(REVIEWER_PERSONAS), help="Optional persona ID when recording one panelist's findings")
    p_rec.add_argument("--panel-file", type=Path, default=None, help="Batch JSON file containing {persona_id: {...}} or list of persona findings")
    p_rec.add_argument("--panel-dir", type=Path, default=None, help="Directory of <persona_id>.json review files to batch-record")
    p_rec.add_argument("--execution-mode", default="parallel_isolated_subagents", choices=VALID_EXECUTION_MODES)

    parsed = parser.parse_args(args)
    try:
        ws_arg = getattr(parsed, "workspace_opt", None) or getattr(parsed, "workspace_pos", None) or getattr(parsed, "workspace", None)
        ws = resolve_workspace(ws_arg, require_existing=True)

        if parsed.action == "rubric":
            rub = resolve_review_rubric(
                ws,
                domain_override=parsed.domain,
                venue_override=parsed.venue,
                prompt_override=parsed.prompt,
            )
            print(json.dumps(rub, indent=2, ensure_ascii=False))
            return 0

        if parsed.action == "run":
            custom_p = [x.strip() for x in parsed.personas.split(",") if x.strip()] if parsed.personas else None
            res = run_independent_review(
                ws,
                domain_override=parsed.domain,
                venue_override=parsed.venue,
                prompt_override=parsed.prompt,
                panel_preset=parsed.panel_preset,
                personas=custom_p,
            )
            if parsed.as_json:
                out = {k: v for k, v in res.items() if k != "report_markdown"}
                print(json.dumps(out, indent=2, ensure_ascii=False))
            else:
                print(res["report_markdown"])
                panel_info = f" | Panel Manifest: {res['panel_manifest']}" if res.get("panel_manifest") else ""
                print(f"[Saved] Review JSON: {res['review_file']} | Report: {res['report_file']} | Blind Packet: {res['packet_file']}{panel_info}")
            return 0

        if parsed.action == "prompt":
            res = export_external_review_prompt(
                ws,
                domain_override=parsed.domain,
                venue_override=parsed.venue,
                out_path=parsed.out,
            )
            if parsed.as_json:
                out = {k: v for k, v in res.items() if k != "prompt_markdown"}
                print(json.dumps(out, indent=2, ensure_ascii=False))
            else:
                print(res["prompt_markdown"])
                print(f"[Saved] External review prompt: {res['prompt_file']}")
            return 0

        if parsed.action == "import":
            res = import_external_review(
                ws,
                review_text=parsed.review_text,
                review_file=parsed.review_file,
                reviewer_model=parsed.reviewer_model,
            )
            out = {k: v for k, v in res.items() if k != "review"}
            print(json.dumps(out, indent=2, ensure_ascii=False))
            return 0

        if parsed.action == "record":
            if parsed.panel_file or parsed.panel_dir:
                submissions = _load_panel_submissions_from_path(
                    panel_file=parsed.panel_file,
                    panel_dir=parsed.panel_dir,
                )
                res = record_panel_reviews(
                    ws,
                    parsed.review_id,
                    submissions,
                    execution_mode=parsed.execution_mode,
                )
                print(json.dumps(res, indent=2, ensure_ascii=False))
                return 0
            if not parsed.issues_file:
                raise ValueError("Provide --issues-file, --panel-file, or --panel-dir.")
            payload = load_json(parsed.issues_file)
            if isinstance(payload, list):
                issues_list = payload
                strengths = None
                summary = None
                verdict = None
                falsifications = None
            else:
                issues_list = payload.get("issues", [])
                strengths = payload.get("strengths")
                summary = payload.get("summary")
                verdict = payload.get("verdict")
                falsifications = payload.get("attempted_falsifications")
            res = record_referee_findings(
                ws,
                parsed.review_id,
                issues=issues_list,
                strengths=strengths,
                summary=summary,
                verdict=verdict,
                persona=parsed.persona,
                attempted_falsifications=falsifications,
                execution_mode=parsed.execution_mode,
            )
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0
    except (FileNotFoundError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        return 1
    return 1


def main_revise(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "complete":
        parser = argparse.ArgumentParser(
            prog="easyaris revise complete",
            description="Mark a project-wide revision complete, resolve issues, and re-validate workspace.",
        )
        parser.add_argument("-w", "--workspace", default=None)
        parser.add_argument("--revision-id", required=True)
        parser.add_argument("--summary", required=True)
        parser.add_argument("--resolved", default="", help="Comma-separated issue IDs resolved")
        parser.add_argument("--resolve-all", action="store_true", help="Mark all issues in this revision resolved")
        parsed = parser.parse_args(args[1:])
        try:
            ws = resolve_workspace(parsed.workspace, require_existing=True)
            ids = [x.strip() for x in parsed.resolved.split(",") if x.strip()]
            res = complete_project_revision(
                ws,
                parsed.revision_id,
                summary=parsed.summary,
                resolved_issue_ids=ids,
                resolve_all=parsed.resolve_all,
            )
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0
        except (FileNotFoundError, ValueError) as exc:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
            return 1

    parser = argparse.ArgumentParser(
        prog="easyaris revise",
        description=(
            "Project-wide revision (entire research project, not just writing). "
            "Three modes: (a) --mode internal, (b) --mode external-prompt, (c) --mode external."
        ),
    )
    parser.add_argument("-w", "--workspace", default=None)
    parser.add_argument(
        "-m",
        "--mode",
        default="internal",
        choices=("internal", "external-prompt", "external"),
        help="internal (2a: from internal review), external-prompt (2b: export prompt for external model), external (2b/2c: revise from external review)",
    )
    parser.add_argument("--review-id", default=None, help="Specific PEER_REV-* or EXT_REV-* ID")
    parser.add_argument("--file", dest="external_file", type=Path, default=None, help="External review Markdown/JSON/text file (for --mode external)")
    parser.add_argument("--text", dest="external_text", default=None, help="Inline external review text (for --mode external)")
    parser.add_argument("--model", dest="reviewer_model", default="external_model", help="External model/reviewer name")
    parser.add_argument("--out", type=Path, default=None, help="Output file path (for --mode external-prompt)")
    parser.add_argument("--apply-backtrack", action="store_true", help="Transition/reopen workspace state to deepest affected project layer")
    parser.add_argument("--json", dest="as_json", action="store_true")
    parsed = parser.parse_args(args)

    try:
        ws = resolve_workspace(parsed.workspace, require_existing=True)
        if parsed.mode == "external-prompt":
            res = export_external_review_prompt(ws, out_path=parsed.out)
            if parsed.as_json:
                print(json.dumps({k: v for k, v in res.items() if k != "prompt_markdown"}, indent=2, ensure_ascii=False))
            else:
                print(res["prompt_markdown"])
                print(f"[Saved] External review prompt: {res['prompt_file']}")
            return 0

        res = create_project_revision(
            ws,
            mode=parsed.mode,
            review_id=parsed.review_id,
            external_file=parsed.external_file,
            external_text=parsed.external_text,
            reviewer_model=parsed.reviewer_model,
            apply_backtrack=parsed.apply_backtrack,
        )
        if parsed.as_json:
            print(json.dumps({k: v for k, v in res.items() if k != "plan_markdown"}, indent=2, ensure_ascii=False))
        else:
            print(res["plan_markdown"])
            print(f"[Saved] Plan: {res['plan_file']} | Response Log: {res['response_file']}")
        return 0
    except (FileNotFoundError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        return 1


def main_review_loop(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="easyaris review-loop",
        description=(
            f"Configurable multi-round internal multi-persona review & project-wide revision loop "
            f"(default {DEFAULT_REVIEW_REVISION_ROUNDS} rounds; emits Review Report after each round with manual continue/stop)."
        ),
    )
    sub = parser.add_subparsers(dest="action", required=True)

    p_cfg = sub.add_parser("config", help="View or update workspace default review/revision round count and panel preset")
    p_cfg.add_argument("-w", "--workspace", default=None)
    p_cfg.add_argument("--default-rounds", type=int, default=None, help="New default round count (1-50, built-in default: 5)")
    p_cfg.add_argument("--panel", dest="panel_preset", default=None, choices=VALID_PANEL_PRESETS, help="Default parallel review panel preset (standard, deep, single)")

    p_start = sub.add_parser("start", help="Start a new multi-round review/revision loop and run Round 1")
    p_start.add_argument("-w", "--workspace", default=None)
    p_start.add_argument("-n", "--rounds", type=int, default=None, help="Rounds for this loop (defaults to workspace default, initially 5)")
    p_start.add_argument("--default-rounds", type=int, default=None, help="Also persist a new default round count")
    p_start.add_argument("--domain", default=None)
    p_start.add_argument("--venue", default=None)
    p_start.add_argument("--panel", dest="panel_preset", default=None, choices=VALID_PANEL_PRESETS, help="Parallel review panel preset for this loop")
    p_start.add_argument("--personas", default=None, help="Comma-separated custom reviewer persona IDs overriding --panel")
    p_start.add_argument("--stop-on-pass", action="store_true", help="Finish early ONLY after qualitative panel review passes with zero open blockers/majors/minors and min_rounds reached")
    p_start.add_argument("--min-rounds", type=int, default=None, help="Minimum verified rounds required before --stop-on-pass may converge (default: 2 when --stop-on-pass and rounds >= 2)")
    p_start.add_argument("--json", dest="as_json", action="store_true")

    p_rec = sub.add_parser("record-panel", help="Record parallel persona critiques into the current active loop round")
    p_rec.add_argument("-w", "--workspace", default=None)
    p_rec.add_argument("--persona", default=None, choices=sorted(REVIEWER_PERSONAS), help="Single persona ID to record")
    p_rec.add_argument("--issues-file", type=Path, default=None, help="Single persona findings JSON file")
    p_rec.add_argument("--panel-file", type=Path, default=None, help="Batch JSON file containing all persona findings")
    p_rec.add_argument("--panel-dir", type=Path, default=None, help="Directory of <persona_id>.json review files")
    p_rec.add_argument("--execution-mode", default="parallel_isolated_subagents", choices=VALID_EXECUTION_MODES)

    p_cont = sub.add_parser("continue", help="Continue to the next round after reviewing/revising the current round")
    p_cont.add_argument("-w", "--workspace", default=None)
    p_cont.add_argument("--summary", default=None, help="Summary of project-wide revisions completed in the finished round")
    p_cont.add_argument("--resolved", default="", help="Comma-separated issue IDs resolved in the finished round")
    p_cont.add_argument("--resolve-all", action="store_true", help="Mark all open issues from the finished round resolved")
    p_cont.add_argument("--external-file", type=Path, default=None, help="Optional external review file to use for this round instead of internal review")
    p_cont.add_argument("--external-text", default=None, help="Optional external review text for this round")
    p_cont.add_argument("--model", default="external_model")
    p_cont.add_argument("--json", dest="as_json", action="store_true")

    p_stop = sub.add_parser("stop", help="Manually stop the active review/revision loop and write final summary")
    p_stop.add_argument("-w", "--workspace", default=None)
    p_stop.add_argument("-r", "--reason", default="Stopped manually by user after reviewing round report.")

    p_stat = sub.add_parser("status", help="Show active loop round, remaining rounds, reports, and default config")
    p_stat.add_argument("-w", "--workspace", default=None)
    p_stat.add_argument("--json", dest="as_json", action="store_true")

    parsed = parser.parse_args(argv)
    try:
        ws = resolve_workspace(parsed.workspace, require_existing=True)
        if parsed.action == "config":
            if parsed.default_rounds is not None or parsed.panel_preset is not None:
                res = configure_review_loop(
                    ws,
                    default_rounds=parsed.default_rounds,
                    panel_preset=parsed.panel_preset,
                )
            else:
                res = {
                    "ok": True,
                    "workspace": str(ws),
                    "default_rounds": get_default_review_rounds(ws),
                    "default_panel_preset": get_default_panel_preset(ws),
                }
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0

        if parsed.action == "start":
            custom_p = [x.strip() for x in parsed.personas.split(",") if x.strip()] if parsed.personas else None
            res = start_review_loop(
                ws,
                rounds=parsed.rounds,
                default_rounds=parsed.default_rounds,
                domain_override=parsed.domain,
                venue_override=parsed.venue,
                panel_preset=parsed.panel_preset,
                personas=custom_p,
                stop_on_pass=parsed.stop_on_pass,
                min_rounds=parsed.min_rounds,
            )
            if parsed.as_json:
                print(json.dumps({k: v for k, v in res.items() if k != "report_markdown"}, indent=2, ensure_ascii=False))
            else:
                print(res["report_markdown"])
                print(
                    f"[Loop {res['loop_id']} — Round {res['current_round']}/{res['max_rounds']} | "
                    f"status={res['status']} | qualitative={res['qualitative_review_status']}] "
                    f"Report: {res['report_file']} | Revision Plan: {res['revision_plan_file']}"
                )
            return 0

        if parsed.action == "record-panel":
            if parsed.panel_file or parsed.panel_dir:
                submissions = _load_panel_submissions_from_path(
                    panel_file=parsed.panel_file,
                    panel_dir=parsed.panel_dir,
                )
                res = record_loop_panel_review(
                    ws,
                    submissions=submissions,
                    execution_mode=parsed.execution_mode,
                )
            else:
                if not parsed.persona or not parsed.issues_file:
                    raise ValueError("Provide --panel-file / --panel-dir, OR --persona with --issues-file.")
                payload = load_json(parsed.issues_file)
                if isinstance(payload, list):
                    issues_list = payload
                    strengths = None
                    summary = None
                    verdict = None
                    falsifications = None
                else:
                    issues_list = payload.get("issues", [])
                    strengths = payload.get("strengths")
                    summary = payload.get("summary")
                    verdict = payload.get("verdict")
                    falsifications = payload.get("attempted_falsifications")
                res = record_loop_panel_review(
                    ws,
                    persona=parsed.persona,
                    issues=issues_list,
                    strengths=strengths,
                    summary=summary,
                    verdict=verdict,
                    attempted_falsifications=falsifications,
                    execution_mode=parsed.execution_mode,
                )
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0

        if parsed.action == "continue":
            ids = [x.strip() for x in parsed.resolved.split(",") if x.strip()]
            res = continue_review_loop(
                ws,
                revision_summary=parsed.summary,
                resolved_issue_ids=ids,
                resolve_all=parsed.resolve_all,
                external_review_file=parsed.external_file,
                external_review_text=parsed.external_text,
                reviewer_model=parsed.model,
            )
            if parsed.as_json:
                print(json.dumps({k: v for k, v in res.items() if k != "report_markdown"}, indent=2, ensure_ascii=False))
            else:
                if res.get("report_markdown"):
                    print(res["report_markdown"])
                print(
                    f"[Loop {res['loop_id']} — Round {res['current_round']}/{res['max_rounds']} | "
                    f"status={res['status']}]"
                    + (f" Report: {res['report_file']}" if res.get("report_file") else "")
                    + (f" Final Summary: {res['final_summary_file']}" if res.get("final_summary_file") else "")
                )
            return 0

        if parsed.action == "stop":
            res = stop_review_loop(ws, reason=parsed.reason)
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0

        if parsed.action == "status":
            st = get_review_loop_status(ws)
            if parsed.as_json:
                print(json.dumps(st, indent=2, ensure_ascii=False))
            else:
                print(format_loop_status_markdown(st))
            return 0
    except (FileNotFoundError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main_peer_review())
