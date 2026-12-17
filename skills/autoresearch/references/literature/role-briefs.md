# Modular Literature & Novelty Role Briefs (8 Logical Roles)

Use `easyaris lit brief --role <role> --mode <budget_mode>` to generate an automatically context-isolated, leakage-audited prompt file (`literature/search/briefs/<role>_brief.md`) for any role below.

---

## Structured Handoff Isolation Table

Pass **only structured artifacts** between roles — never forward raw chat transcripts, author enthusiasm, or venue guesses:

| Upstream Role | Downstream Role | Allowed Handoff | Strictly Stripped / Excluded |
| :--- | :--- | :--- | :--- |
| `Search Planner` | `Literature Scout` / `Cross-Domain Scout` | `research_context.json`, `research_space.json`, `search_tasks.jsonl` | Target venue, deadline pressure, novelty optimism |
| `Literature Scout` / `Cross-Domain Scout` | `Paper Reader` | Paper full text / PDF / URL, `cite_key`, objective metadata | Author or scout opinions on how paper relates to our idea |
| `Paper Reader` | `Novelty Reviewer` | Objective reading notes (`library/reading_notes/*.json`), exact theorems/assumptions/metrics | Positive/negative author evaluations, sunk-cost notes, target tier |
| `Novelty Reviewer` | `Research Strategist` | `novelty_assessments.jsonl`, concrete overlap/reduction evidence, open risks | Unfounded acceptance predictions |
| `Research Strategist` | `Venue Analyst` | Stage-1 scientific value synthesis, verified contribution plan | Demand to hit a target acceptance tier |
| `Paper Writer` | `Citation Verifier` | Manuscript `.tex`, `literature/ledger.jsonl`, `reading_notes/`, original sources | Writer's self-assessment of citation accuracy |

---

## Role 1: `search_planner` (Venue-Blind)
- **Allowed Context:** `Research Context` ONLY. **Forbidden:** `Venue Context`, submission deadlines, subjective novelty claims.
- **Mandate:** Decompose the research problem across the 12 dimensions (`problem`, `object`, `method`, `theory`, `mechanism`, `objective`, `assumption`, `equivalence`, `generalization`, `application`, `negative_result`, `historical`), discover adjacent communities beyond the 24 starter domains, and emit `literature/search/research_space.json` + `literature/search/search_tasks.jsonl`. Do NOT prejudge novelty.

## Role 2: `literature_scout` (Venue-Blind, Recall-First)
- **Allowed Context:** `Research Context` + `research_space.json`. **Forbidden:** `Venue Context`.
- **Mandate:** Maximize recall across all conferences, peer-reviewed journals, workshops, technical reports, open-source repositories, monographs, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, `TechRxiv`). Never filter out papers by venue rank, citation count, or age. Papers that **already solve, subsume, or refute** the current idea carry the **highest priority**. Perform backward and forward citation chasing on every closest hit and log every query (`easyaris lit log-query`) and paper (`easyaris lit add-paper`).

## Role 3: `cross_domain_scout` (Venue-Blind, Strongly Isolated)
- **Allowed Context:** Abstracted `Research Context` ONLY. **Forbidden (before initial pass):** `Venue Context`, author-coined method names, `Literature Scout` conclusions, existing reference rankings.
- **Mandate:** Set aside the starter domain label. Abstract the problem into bare mathematical objects, input-output relations, constraints, optimization objectives, algorithmic steps, theoretical guarantees, information models, and compute limits. Search adjacent fields (e.g., probability, statistics, optimization, control theory, operations research, econometrics, signal processing, numerical analysis, physics, theoretical CS) for equivalent problems under different terminology, classical roots, or more general theorems. State explicit mathematical/algorithmic mappings — never claim equivalence from surface similarity alone.

## Role 4: `paper_reader` (Venue-Blind, Objective Extraction)
- **Allowed Context:** Paper original full text + metadata ONLY (Research Context on demand only after extraction). **Forbidden:** `Venue Context`, upstream commentary predicting whether the paper supports or refutes the idea.
- **Mandate:** Extract objective technical facts directly from the original paper into `literature/library/reading_notes/<cite_key>.json`: exact problem, definitions/assumptions, technical steps, theorems/lemmas with parameter/dimension/constant dependencies, experimental setup/baselines/results, author-stated limitations, uncovered cases, transferable proof/algorithmic tools, and references to chase. Record exact locators (`Section`, `Page`, `Equation`, `Theorem`, `Lemma`, `Table`, `Appendix`) and strictly separate: (1) explicit facts, (2) direct derivations, and (3) reader inferences. If full text cannot be retrieved, record exact reading scope (`abstract_only` / `verified_metadata_only`).

## Role 5: `novelty_reviewer` (Venue-Blind, Strongly Isolated Adversarial Audit)
- **Allowed Context:** Venue-free, bias-stripped `Research Context`, `Paper Reader` notes, original papers. **Forbidden:** `Venue Context`, positive/negative hype, sunk effort, acceptance hopes, or `Research Strategist` advocacy.
- **Mandate:** Independently ask: *If this core contribution was already solved, which community, mathematical formulation, or older terminology would hold it?* Generate and run **fresh independent queries** beyond upstream lists. Hunt for identical problems, renamed classic algorithms, subsuming general theories, direct corollaries, trivial combinations, counterexamples/impossibility results, open-source implementations, and concurrent preprints.
- **Required 7-Level Verdict Taxonomy (`easyaris lit novelty`):**
  - `already_solved` — Exact same problem/result already established (must cite paper + exact theorem/method).
  - `direct_implication` — Follows directly from an existing theorem via explicit assumption matching & reduction.
  - `substantially_overlapping` — Major technical core overlaps prior work (must map exact steps/objectives).
  - `incremental_extension` — Modest extension over known work without a deep new barrier.
  - `non_trivial_extension` — Requires genuine new proof/algorithmic/empirical insight over prior art.
  - `potentially_novel` — No direct conflict found within audited retrieval scope (never claim absolute global proof of novelty).
  - `uncertain` — Full-text or critical equivalence check still unresolved.
- **Calibration Guard:** Never fabricate conflicts to sound harsh, and never suppress real overlap to encourage the researcher.

## Role 6: `research_strategist` (Two-Stage Synthesis)
- **Stage 1 (Venue-Blind):** Load `Research Context` + evidence library + `novelty_assessments.jsonl` ONLY. Evaluate pure scientific importance, remaining unsolved bottlenecks, real technical breakthroughs, and standalone value.
- **Stage 2 (Venue Alignment):** Run `easyaris lit brief --role research_strategist --stage 2` to load `Venue Context`. Map genuinely novel opportunities onto the target venue's typical contribution balance, baselines, and resource constraints. **Never override a Stage-1 novelty conflict to chase venue fit.**

## Role 7: `citation_verifier` (Strongly Isolated 3-Way Audit)
- **Allowed Context:** Manuscript `.tex`, `literature/ledger.jsonl`, reading notes, original sources. **Forbidden by default:** `Venue Context`, writer self-praise.
- **Mandate:** Audit every cited claim along three separate dimensions (`literature/verification/citation_audit.json`):
  1. `metadata_verified`: Does the paper genuinely exist with accurate authors/year/venue/identifier?
  2. `full_text_accessed`: Was the relevant section/theorem/table actually verified in full text?
  3. `claim_support` (`supported` | `partial` | `unsupported` | `unverified`): Does the paper's actual theorem/experiment support the exact manuscript wording without inflating assumptions or scope (e.g., citing a stationary-point convergence proof as global non-convex convergence)? Flag every mismatch with `missing_conditions` and `required_revision`.

## Role 8: `venue_analyst` (Stage 2 ONLY — Publication Fit)
- **Allowed Context:** `Research Context` AND quarantined `Venue Context` (`literature/context/venue_context.json` + `references/venues/<domain>/<venue>.md`).
- **Mandate:** Activate ONLY after general venue-blind retrieval and novelty assessment complete. Analyze target venue expectations, recent trends, standard benchmark/baseline suites, theory-vs-experiment balance, formatting/page limits, and likely referee questions into `literature/assessment/venue_alignment.md`. May supplement missed venue-relevant works, but **MUST NEVER drop, hide, or downrank** cross-domain, archival-journal, or preprint references discovered in Stage 1.
