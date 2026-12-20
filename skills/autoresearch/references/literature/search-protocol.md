# Venue-Independent Literature Retrieval & Novelty Assessment Protocol

> **Core Separation Principle:** Always answer four scientific questions in strict order:
> 1. **What has been done?** *(Global, cross-disciplinary literature retrieval — Venue Context FORBIDDEN)*
> 2. **What remains unsolved?** *(Evidence-grounded gap & barrier analysis — Venue Context FORBIDDEN)*
> 3. **What can we contribute?** *(Adversarial novelty audit & standalone scientific value — Venue Context FORBIDDEN)*
> 4. **Where should we publish?** *(Stage-2 Venue Alignment, baselines, formatting & submission framing — Venue Context ALLOWED)*
>
> **Target venues govern presentation, baseline framing, and submission strategy ONLY. Global prior art governs novelty.**

---

## 1. Hard Context Separation (`Research Context` vs. `Venue Context`)

Telling an LLM *"do not restrict search to ICML"* while `ICML`, `"targeting ICML"`, and `references/venues/.../icml.md` sit inside its active prompt still creates severe **Venue Bias**. EasyARIS eliminates this leak structurally at `INIT`:

| Context File | Stored Location (Layout v2.0) | Contents | Who May Read It |
| :--- | :--- | :--- | :--- |
| **Research Context** *(venue-free)* | `process/literature/context/research_context.json` | `spec_version`, `domain_id`, `direction`, `topic`, `idea`, venue-stripped `research_problem_statement`, `research_questions`, `mathematical_definitions`, `assumptions`, `proposed_methods`, `expected_contributions`, `resource_constraints` | All retrieval, reading, novelty, and strategy roles |
| **Venue Context** *(quarantined)* | `process/literature/context/venue_context.json` | `venue_id`, `target_venue`, `venue_guide_path`, `page_limit`, `review_criteria`, `writing_guidelines`, `historical_papers` | **FORBIDDEN** during `INIT -> SCOUT` general retrieval & novelty review. Loaded ONLY in Stage-2 (`Research Strategist` Stage 2, `Venue Analyst`, `Paper Writer`, `Venue Reviewer`) |

### Mandatory Timing Rule
- **During `INIT` and `SCOUT`:** NEVER load `references/venues/<domain>/<venue>.md` or `process/literature/context/venue_context.json`.
- **Before searching:** Generate and inspect the standalone venue-blind retrieval brief (`process/literature/search/retrieval_brief.md` via `easyaris lit brief`) and run retrieval from that brief inside the highest available isolated context (see Section 4).
- **Explicit Venue-Scoped Exception:** Only if the user explicitly asks *"survey only past ICML papers"* may you run `easyaris lit brief --venue-scoped-only`. That mode stamps `global_novelty_sufficient: false` and cannot establish global novelty.

### Concrete Example: Breaking Venue Tunnel Vision
Suppose the user asks: *"Complete a study on Markov process estimation under Wasserstein distance in optimal transport targeting ICML."*
- **Wrong (venue-anchored):** `Wasserstein Markov estimation ICML`, `Optimal transport Markov NeurIPS`, `ICML optimal transport theory`
- **Right (venue-blind, cross-community):** `Adapted Wasserstein distance statistical estimation`, `Nested distance empirical convergence`, `Bicausal optimal transport estimation`, `Markov transition kernel minimax estimation`, `Nonparametric autoregressive estimation under mixing conditions`, `Scenario tree approximation convergence`, `Quantization of stochastic processes` — spanning Optimal Transport, Probability Theory, Nonparametric Statistics, Stochastic Processes, Time Series, Stochastic Optimization, Operations Research, Econometrics, and Learning Theory.

---

## 2. Dynamic 12-Dimension Research Space Mapping

The 24 built-in disciplines are a **starting compass, never a retrieval whitelist**. Before broad querying, map the problem into `process/literature/search/research_space.json` (`easyaris lit space`) across all applicable independent dimensions (never recycle one keyword string with reordered words):

| Dimension | What to Search |
| :--- | :--- |
| `problem` | The core scientific or mathematical problem under standard and alternative phrasings |
| `object` | The underlying mathematical, physical, data, or algorithmic object |
| `method` | Algorithmic, statistical, or analytical technique |
| `theory` | Foundational theorems, inequalities, duality, or complexity theory |
| `mechanism` | Core technical mechanism or structural trick |
| `objective` | Optimization objective, loss, estimand, or evaluation metric |
| `assumption` | Key structural, regularity, independence, mixing, or budget assumptions |
| `equivalence` | Mathematically equivalent or isomorphic problems under different field names |
| `generalization` | More general frameworks or theorems that could directly subsume the claim |
| `application` | Identical core problem studied in an adjacent application domain |
| `negative_result` | Counterexamples, minimax lower bounds, impossibility theorems, failed baselines |
| `historical` | Classical papers, doctoral theses, monographs, and older terminology |

Update `research_space.json` recursively whenever reading a paper uncovers a new community, synonym, or equivalent formulation.

---

## 3. Standalone Retrieval Unit & Eight Logical Roles

See [role-briefs.md](role-briefs.md) for the complete prompt mandate and handoff rules of every role.

| Role (`easyaris lit brief --role ...`) | Research Context | Venue Context | Isolation Priority |
| :--- | :---: | :---: | :--- |
| `standalone_retrieval` *(default SCOUT unit)* | Allowed | **Forbidden** | Strongly recommended |
| `search_planner` | Allowed | **Forbidden** | Recommended |
| `literature_scout` | Allowed | **Forbidden** | Recommended |
| `cross_domain_scout` | Allowed *(abstracted)* | **Forbidden** | Strongly recommended |
| `paper_reader` | On-demand *(paper only)* | **Forbidden** | Recommended |
| `novelty_reviewer` | Allowed *(bias-stripped)* | **Forbidden** | Strongly recommended |
| `citation_verifier` | On-demand *(claims + sources)* | **Forbidden** | Strongly recommended |
| `research_strategist` | Allowed | Stage 1: **Forbidden** / Stage 2: Allowed | Recommended |
| `venue_analyst` | Allowed | Allowed *(Stage 2 only)* | Strongly recommended |

These are **logical roles**, not mandatory 8-agent spawns on every prompt. Scale execution to the active budget mode (Section 6) and software capability (Section 4).

---

## 4. Context Isolation Tiers Across AI Software (`L3`–`L0`)

Different AI software tools provide different session-isolation mechanisms. Select the highest available tier and record it honestly:

| Tier | Execution Mechanism | Isolation Strength | Required Disclosure |
| :---: | :--- | :---: | :--- |
| **L3** | Independent fresh agent/CLI session receiving ONLY `retrieval_brief.md` (or role brief) | High | Note same-model shared-prior caveat |
| **L2** | Native subagent spawned with stripped brief only (no parent conversation history) | Moderately high | Note same-model shared-prior caveat |
| **L1** | Context reset / fresh chat restored strictly from structured files | Medium | Record brief ID & path |
| **L0** | Sequential role execution inside a single conversation context | Low | **Must disclose as role simulation — never claim true independent review** |

Prioritize **L2/L3** isolation for `cross_domain_scout`, `novelty_reviewer`, and `citation_verifier`. Remember that multiple sessions of the same underlying model still share training knowledge and blind spots; consensus never replaces verifiable citations and proofs.

---

## 5. Quantitative Coverage, Venue Bias Detection & Saturation States

Never end retrieval with an unsupported claim like *"literature search is sufficient"*. Run `easyaris lit audit` to generate `process/literature/search/coverage_report.json` and `process/literature/verification/venue_bias_report.json`.

### Quantitative Venue Bias Diagnostics (Post-Hoc Only)
Only inside `easyaris lit audit` is `venue_context.json` inspected to measure:
- **Target-venue share (`r_target`):** Fraction of known-venue papers from the target conference/journal. Heuristic alert when `r_target > 0.40` (with >= 5 known-venue papers) or `100%` target-venue tunnel vision (with >= 3 papers).
- **Single-source share (`r_largest`):** Largest single publication source fraction. Heuristic alert when `r_largest > 0.50` (with >= 5 sources).
- **Venue Herfindahl Index (`h_venue`):** Sum of squared venue shares across known sources (`sum(p_i^2)`). Heuristic alert when `h_venue > 0.45`.
- **Query Venue-Name Bias (`query_venue_leak_rate`):** Fraction of logged queries in `search_history.jsonl` that explicitly typed the target venue name. Alert when `> 25%` (`>= 2` queries).
- **Additional heuristics:** Single author group only, recency-only cluster (zero classical roots on a theoretical topic), or single community.

> **Anti-Padding Rule:** Heuristic alerts trigger **supplementary venue-blind retrieval** (`easyaris lit brief --role cross_domain_scout`). NEVER pad irrelevant papers just to lower `r_target` or `h_venue`. If a newly emerging or highly specialized topic is genuinely concentrated, record an evidence-backed explanation via `easyaris lit audit --justify-concentration "..."`.

### Saturation & Termination States
Every audit classifies retrieval status explicitly:
- `SATURATED`: Full-text, cross-domain, multi-dimension, and multi-venue coverage met with zero unjustified bias flags, zero stale novelty verdicts, and zero pending search tasks.
- `COMPLETE`: Core budget-mode evidence thresholds met across multiple venues/preprints with zero unjustified bias flags or stale items.
- `PARTIALLY_COMPLETE`: Missing cross-domain/full-text depth, open bias flag, pending search task, or stale novelty assessment.
- `BUDGET_EXHAUSTED`: Stopped cleanly at preset query/token/time budget with pending tasks preserved for resumption.
- `TOOL_LIMITED`: Web search, full-text access, or citation databases unavailable; missing verification scope disclosed transparently.
- `INSUFFICIENT_EVIDENCE`: Zero logged papers or zero `verified_full_text` papers.

---

## 6. Subscription-Friendly Retrieval Budget Modes

| Mode (`--mode`) | When to Use | Suggested Queries | Suggested Candidates | Suggested Full-Text Reads |
| :--- | :--- | :---: | :---: | :---: |
| `scout` | Initial domain / direction exploration | 8–15 | 20–50 | 3–5 |
| `screen` | Early candidate idea screening / pruning | 5–12 | 15–40 | 3–8 |
| `deep` | Selected topic specification & baseline lock | 30–60 | 80–200 | 10–25 |
| `adversarial` | Independent `novelty_reviewer` conflict hunt | 10–30 | 30–100 | 5–15 |
| `targeted` | Specific lemma, counterexample, or baseline hurdle | 3–10 | 10–25 | 2–8 |
| `refresh` | Incremental update after assumption/method change | Dynamic | Dynamic | Dynamic |
| `exhaustive` | High-risk theory / conjecture / archival survey | Until saturation | Until saturation | Saturation-driven |

Always deduplicate papers via `easyaris lit add-paper` / `easyaris lit dedup` (DOI, canonical arXiv ID stripping `vN`, and normalized title linking preprint + published versions) and cache extracted notes under `literature/library/reading_notes/`.

---

## 7. Continuous Incremental Retrieval & Versioned Novelty Staleness

Literature review is **continuous**, not one-shot. Whenever the project changes during `SPECIFY`, `RED_TEAM`, `EXECUTE`, `VERIFY`, or `WRITE_MODULAR`, run `easyaris lit update-spec --trigger <event> --summary "..."` so ONLY affected novelty verdicts in `literature/assessment/novelty_assessments.jsonl` become `stale: true` and targeted `refresh` tasks enqueue automatically:

| Workflow Trigger | Automatic Incremental Action |
| :--- | :--- |
| New research direction / assumption added | Expand `research_space.json` and check theory/assumptions |
| New algorithm or core mechanism proposed | Run `cross_domain_scout` for isomorphic or classical algorithms |
| Mathematical counterexample or proof blocker found | Search impossibility theorems, lower bounds, and transferable proof tools |
| Core theorem statement tightened or weakened | Mark dependent `novelty_assessments` stale; re-check subsuming theorems |
| Experiments finish or new SOTA baseline suspected | Check latest preprints and stronger cross-venue baselines |
| Final contributions locked / writing / pre-release | Build Related Work evidence set; run 3-way `citation_verifier` audit |
