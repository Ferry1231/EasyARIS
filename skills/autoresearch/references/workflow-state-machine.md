# Workflow State Machine & Checkpoint Protocol

This guide defines the 11-stage research loop, entry/exit criteria, backtracking paths, human oversight checkpoints, budget exhaustion wrap-up, and crash-safe CLI resumption.

---

## 1. State Machine Topology

```text
INIT -> SCOUT -> SELECT -> SPECIFY -> RED_TEAM -> EXECUTE -> VERIFY -> DECIDE
                                         |           ^          |        |
                                         +-> SPECIFY |          +-> EXEC +-> WRITE_MODULAR -> POLISH_WHOLE -> PACKAGE -> STOP
                                         +-> SCOUT   |                   +-> SPECIFY / SCOUT (pivot)
                                                                         +-> PACKAGE (honest negative_result)
                                                                         +-> STOP (budget / blocker halt)
```

Every state transition is validated and persisted atomically by `scripts/state_manager.py` via `.autoresearch/state.json` (write-to-temp + `os.replace`) and appended to `.autoresearch/events.jsonl` *(legacy v1.0 workspaces with root `state.json` are detected automatically; see [workspace-organization.md](workspace-organization.md))*.

### Allowed Transitions

| From State | Allowed Target States |
| :--- | :--- |
| `INIT` | `SCOUT`, `STOP` |
| `SCOUT` | `SELECT`, `STOP` |
| `SELECT` | `SPECIFY`, `SCOUT`, `STOP` |
| `SPECIFY` | `RED_TEAM`, `SELECT`, `SCOUT`, `STOP` |
| `RED_TEAM` | `EXECUTE`, `SPECIFY`, `SCOUT`, `DECIDE`, `STOP` |
| `EXECUTE` | `VERIFY`, `DECIDE`, `STOP` |
| `VERIFY` | `DECIDE`, `EXECUTE`, `STOP` |
| `DECIDE` | `WRITE_MODULAR`, `EXECUTE`, `SPECIFY`, `SCOUT`, `PACKAGE`, `STOP` |
| `WRITE_MODULAR` | `POLISH_WHOLE`, `VERIFY`, `DECIDE`, `STOP` |
| `POLISH_WHOLE` | `PACKAGE`, `WRITE_MODULAR`, `DECIDE`, `STOP` |
| `PACKAGE` | `STOP` |
| `STOP` | _(terminal)_ |

---

## 2. Detailed State Entry & Exit Criteria

### State 1: `INIT`
- **Entry:** User supplies a research prompt (plus optional domain, venue, budgets, template, and mode).
- **Actions:**
  1. Run `ar_cli.py probe --out <workspace>/.autoresearch/environment.json`.
  2. Run `ar_cli.py init ...` (or `easyaris start ...`) to scaffold clean **Layout v2.0** directories (`manuscript/`, `src/`, `experiments/`, `proofs/`, `process/`, `release/`, `.autoresearch/`), `README.md`, `research.yaml`, separated `process/literature/context/research_context.json` (venue-free) vs. quarantined `process/literature/context/venue_context.json`, initial `process/literature/search/research_space.json`, and standalone `process/literature/search/retrieval_brief.md`.
  3. Mark gate `G0_capabilities` (`pass` if core runtime meets domain requirements; `conditional` if optional tools like `pdflatex` or GPU are missing, with explicit fallback noted).
  4. **Do NOT load `references/venues/<domain>/<venue>.md` yet** — defer target venue guides until Stage-2 `SELECT` so `SCOUT` starts completely free of venue bias.
- **Exit:** `.autoresearch/environment.json`, `research.yaml`, `.autoresearch/state.json`, `process/literature/context/research_context.json`, `process/literature/search/retrieval_brief.md`, and `.autoresearch/events.jsonl` exist and validate.

### State 2: `SCOUT` *(Strictly Venue-Blind Global Retrieval & Novelty Audit)*
- **Entry:** `G0_capabilities` recorded and `process/literature/search/retrieval_brief.md` generated (`zero_venue_leakage == true`). See [literature/search-protocol.md](literature/search-protocol.md) and [literature/role-briefs.md](literature/role-briefs.md).
- **Roles:** Standalone Retrieval Unit (`Search Planner` -> `Literature Scout` + `Cross-Domain Scout` -> `Paper Reader` -> `Novelty Reviewer`).
- **Actions (Adapted by `entry_mode` & `progression_mode`):**
  1. **Quarantine `Venue Context`:** NEVER pass `venue_context.json`, `references/venues/*`, or raw submission clauses into retrieval or novelty prompts. Execute retrieval from `process/literature/search/retrieval_brief.md` (or role-specific `easyaris lit brief --role ...`) inside the highest available isolated context (`L3`/`L2`/`L1`, disclosing `L0` honestly if single-context).
  2. **12-Dimension Dynamic Space & Cross-Domain Discovery:** Populate `process/literature/search/research_space.json` across applicable independent dimensions (`problem`, `object`, `method`, `theory`, `mechanism`, `objective`, `assumption`, `equivalence`, `generalization`, `application`, `negative_result`, `historical`) and discover adjacent communities beyond the 24 starter domains.
  3. **Recall-First Search, Dedup & Adversarial Novelty Review:** Search across all conferences, peer-reviewed journals, workshops, monographs, doctoral theses, code repos, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, `TechRxiv`). Log queries (`easyaris lit log-query`), upsert deduplicated papers (`easyaris lit add-paper`), and run an isolated `novelty_reviewer` audit (`easyaris lit novelty`).
  4. Scope candidate generation by `entry_mode` (`Domain -> Direction -> Topic -> Idea`):
     - `domain-driven`: Scout promising sub-directions and 3–7 structurally distinct candidate topics across the domain.
     - `direction-driven`: Skip broad domain scouting; map 3–6 sharp open topics and early ideas inside the specified direction.
     - `topic-driven`: Formulate 2–4 competing concrete technical ideas targeting the stated topic.
     - `idea-driven`: Audit the user's concrete idea directly (closest prior work across all venues/preprints + trivial/static baseline check) without brainstorming unrelated directions.
  5. Register candidate tracks via `ar_cli.py track add` when `progression_mode` is `multi-candidate`, `adaptive`, or `portfolio`.
  6. Run `easyaris lit audit` to verify quantitative coverage, saturation status, and absence of unjustified venue bias (`R_target`, `R_largest`, `H_venue`, query venue-name bias).
- **Exit:** Candidates/tracks logged, `easyaris lit audit` shows zero unjustified major bias flags, and `process/literature/ledger.jsonl` passes `ar_cli.py validate`.

### State 3: `SELECT` *(Stage 1: Scientific Value -> Stage 2: Venue Alignment)*
- **Entry:** Venue-blind candidate list, verified literature ledger, and Stage-1 novelty assessments exist.
- **Roles:** `Research Strategist` (Stage 1 venue-free -> Stage 2 venue-aligned) + `Venue Analyst` + `Supervisor`.
- **Actions:**
  1. **Stage 1 (Venue-Free Value):** Rank candidates purely on unsolved scientific value, verifiability, novelty evidence, and local resource fit.
  2. **Stage 2 (Load Quarantined `Venue Context`):** Now load `process/literature/context/venue_context.json` and `references/venues/<domain>/<venue>.md` via `easyaris lit brief --role venue_analyst` to produce `process/literature/assessment/venue_alignment.md` (audience framing, benchmark/baseline norms, page budget). NEVER drop cross-domain or preprint literature discovered in `SCOUT` and NEVER override a Stage-1 novelty conflict for venue appeal.
  3. Apply `progression_mode`:
     - `focused`: Lock 1 track (`TRK-001`) and record rejected alternatives in `process/verification/decisions/DEC_<round>.json`.
     - `multi-candidate` / `adaptive`: Score tracks (`ar_cli.py track score`), prune refuted/weak tracks (`ar_cli.py track prune`), and (for `adaptive`) converge onto the single winning track (`ar_cli.py track focus`).
     - `portfolio`: Launch isolated child workspaces (`ar_cli.py track init-subproject`) for each independent project track.
  4. Write checkpoint `process/checkpoints/CP_<round>.md`.
  5. **Mode Check:** If `mode == "guided"`, pause cleanly (`ar_cli.py state pause --workspace <ws> --reason "Awaiting human topic/track approval"`, or `easyaris pause "Awaiting human topic/track approval"`). In `review-on-demand` or `autonomous`, proceed to `SPECIFY`.
- **Exit:** Selection/pruning decision recorded; gate `G1_literature` evaluated.

### State 4: `SPECIFY`
- **Entry:** Topic selected.
- **Role:** `Research Architect`.
- **Actions:**
  1. Write `process/planning/plans/PLAN-<id>.json` specifying exact ambient space, quantifiers, definitions, assumptions (`ASM-*`), hypotheses (`CLM-*`), strong cross-venue baselines, proof obligations, compute budgets, and explicit falsification criteria.
  2. Register every assumption and hypothesis in `process/verification/claims/ledger.jsonl` with explicit `depends_on` and `dependency_versions`.
  3. Whenever assumptions, methods, or theorem statements change during `SPECIFY`/`RED_TEAM`/`EXECUTE`, run `easyaris lit update-spec --trigger <event> --summary "..."` to selectively mark impacted novelty verdicts `stale` and execute targeted `refresh` retrieval.
  4. Write `process/checkpoints/CP_<round>.md`.
- **Exit:** `ar_cli.py validate` passes cleanly; gate `G2_specification` set to `pending_red_team`.

### State 5: `RED_TEAM`
- **Entry:** Formal plan and claim ledger exist.
- **Role:** Parallel Multi-Persona Review Panel (`adversarial_skeptic`, `empirical_pragmatist`, `novelty_positioning_referee`, plus optional `constructive_strategist` in `deep` mode — strictly isolated via [handoff-protocol.md](handoff-protocol.md)).
- **Actions:**
  1. Build parallel stripped blind-review packets: `ar_cli.py handoff panel --workspace <ws> --role critical_reviewer --round <r> [--preset standard|deep|single]`.
  2. Dispatch panelists concurrently in isolated contexts (or sequential persona passes disclosing `sequential_role_simulation` on single-thread UIs) searching for same-class bound mismatches, trivial baselines, hidden regularity assumptions, degenerate toy traps, single-venue tunnel vision, and budget/information-model mismatches.
  3. Write one `process/review/reviews/REV-r<r>-<persona>.json` per panelist and synthesize via `ar_cli.py handoff aggregate --workspace <ws> --round <r> --files ...` into `process/review/reviews/REV-r<r>-panel.json` (preserving every unique blocker/major without vote dilution).
- **Exit / Backtrack:**
  - If blockers expose a fatal flaw in topic viability -> backtrack to `SCOUT` (or `DECIDE` to pivot).
  - If blockers expose ambiguous definitions/assumptions -> backtrack to `SPECIFY`, increment assumption versions, and run `ar_cli.py validate --propagate-stale`.
  - Advance to `EXECUTE` with `G2_specification = pass` only after concrete attempts to break the plan, explicit rejection criteria and zero open blockers or majors across the aggregated panel. Return an unfair comparison or unfalsifiable test to `SPECIFY`.

### State 6: `EXECUTE`
- **Entry:** Specification cleared red-team audit.
- **Roles:** `Theory Researcher` and `Execution Agent`.
- **Actions:**
  1. Draft structured proofs in `proofs/` and update `proof_artifacts` in `process/verification/claims/ledger.jsonl` (`theory_status: "draft_proof"`).
  2. Execute reproducible experiments via `experiments/specs/*.yaml` tasks enforcing `float64`, single-threaded BLAS (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`), fixed seeds, and explicit timeouts.
  3. Save raw numeric outputs to `experiments/runs/<run-id>/plot_data/` decoupled from plotting scripts. Keep temporary scratch files strictly inside `.autoresearch/scratch/` (never root `tmp/` or `plot_data/`).
  4. Immediately record completed runs: `ar_cli.py run record --run-dir <ws>/experiments/runs/<run-id> --command "..."`.
  5. Log execution telemetry into `experiments/execution_report_*.json`, increment `execution_runs_used` in `.autoresearch/state.json`, and run `easyaris tidy --check` to verify workspace hygiene.
- **Exit:** Proof drafts and/or recorded experiment runs exist; advance to `VERIFY` (or `DECIDE` if execution hits an irrefutable counterexample early).

### State 7: `VERIFY`
- **Entry:** Execution round produced artifacts.
- **Roles:** `Independent Verifier` and Parallel Multi-Persona Review Panel (isolated).
- **Actions:**
  1. Verify every recorded run manifest and JSON output: `ar_cli.py run check --run-dir <ws>/experiments/runs/<run-id>`.
  2. Re-run deterministic proof/certificate checks (e.g., exact `Fraction` replay, SymPy checks, or multi-seed reproduction) from a clean context.
  3. Build parallel isolated verification/review panel packets (`ar_cli.py handoff panel --role critical_reviewer` / `--role independent_verifier`) and aggregate panel verdicts via `ar_cli.py handoff aggregate`.
  4. Update `process/verification/claims/ledger.jsonl` statuses strictly separating `theory_status` and `experimental_status`.
  5. Run `ar_cli.py validate --workspace <ws> --propagate-stale`.
  6. Write `process/checkpoints/CP_<round>.md`.
- **Exit:** Verification report, aggregated panel synthesis, and updated claim ledger recorded; advance to `DECIDE` (or loop back to `EXECUTE` for missing diagnostics).

### State 8: `DECIDE`
- **Entry:** Verification complete (or triggered by fatal blocker/budget limit).
- **Role:** `Supervisor`.
- **Actions:**
  1. Inspect gates `G0`–`G6`, open blocker counts, stale claims, and remaining budgets.
     - **If in doubt, backtrack.** For each proposed headline, cite the strongest objection and the evidence that answers it. Missing evidence, an open blocker or major, or a stale dependency rules out `proceed`. Record the failed criterion, affected claim IDs and next decisive test. Neither a deadline nor a polished draft lowers the bar.
     - Return to `SCOUT` if prior work subsumes the contribution, to `SPECIFY` for a changed population, assumption, comparator or success criterion, and to `EXECUTE` for a proof gap, leakage, missing ablation or unstable gain under an otherwise valid plan. Revisit `RED_TEAM` after respecification. Repeat `VERIFY` on the new evidence before reconsidering the decision.
  2. Record a `process/verification/decisions/DEC-<id>.json` with one of six canonical decision types:
     - `proceed` -> advance to `WRITE_MODULAR` only after applicable `G0`–`G5` checks and a preliminary claim-to-evidence check. Keep final `G6` pending until the manuscript audit.
     - `revise` -> return to `EXECUTE` to close proof gaps or run missing ablations
     - `narrow_scope` -> return to `SPECIFY`, narrow assumptions, propagate staleness
     - `pivot_topic` -> return to `SCOUT` (pauses for approval in `guided` mode)
     - `stop_negative_result` -> prefer `PACKAGE` with `--outcome negative_result` over a weak positive paper when a checked counterexample or valid recorded experiment meets the precommitted failure criterion. Preserve the failed hypothesis, scope and denominator. Use `WRITE_MODULAR` for a negative-result note only when its own claims pass verification.
     - `stop_budget` -> advance to `PACKAGE` with `--outcome incomplete_budget_stop` and then `STOP`. An unfinished proof, unavailable comparator or inconclusive interval alone cannot establish refutation.
- **Exit:** Transition executed via `ar_cli.py state transition`.

### State 9: `WRITE_MODULAR`
- **Entry:** Hard-gated by `state_manager.py`: zero open `blocker` review issues, zero `stale` claims, and every manuscript theorem/proposition/lemma/corollary has verified `theory_status` + `proof_artifacts`.
- **Role:** `Paper Writer / Editor`.
- **Actions:** Follow [paper-pipeline.md](paper-pipeline.md) Units 0–3 strictly (Notation lock -> Appendix proofs -> Programmatic tables & Figure Studio 300 DPI QA with intermediate QA passes in `.autoresearch/scratch/figure_qa/` -> Section-by-section drafting ending with Title & Abstract).
- **Exit:** All manuscript units drafted and figures have completed >= 2 visual QA passes.

### State 10: `POLISH_WHOLE`
- **Entry:** All modular units complete.
- **Role:** `Paper Writer / Editor` + `Independent Verifier`.
- **Actions:**
  1. Follow [paper-pipeline.md](paper-pipeline.md) Unit 4 (micro-typography, page-budget fit without margin/font hacks, float hygiene).
  2. Run `ar_cli.py paper-audit --workspace <ws>`.
  3. Cross-check `manuscript/claim_evidence.md` for every abstract and introduction result, theorem, figure and table entry against current ledger IDs and verified proofs or recorded runs.
  4. Run `easyaris tidy --clean-build` to clean auxiliary LaTeX/cache clutter while keeping `manuscript/main.log` intact for auditing.
  5. Return purely editorial errors to `WRITE_MODULAR`. Route scientific discrepancies from either writing state through `DECIDE` to the affected upstream step. Never repair missing evidence with softer adjectives.
- **Exit:** Zero audit blockers; `G6_claim_evidence = pass`.

### State 11: `PACKAGE` / `STOP`
- **Entry:** Manuscript audited OR honest negative-result / budget-exhaustion wrap-up triggered.
- **Actions:**
  1. In `guided` mode, pause before final packaging for human sign-off.
  2. Run `easyaris pack --tidy` (or `ar_cli.py pack --workspace <ws> --tidy`) to clean build clutter, refresh workspace `README.md`, assemble standardized `release/{paper,code,proofs,results,reports,README.md,manifest.json}`, and export the portable `release/<project_id>_deliverables.zip` (pass `--include-process` to archive `process/` alongside deliverables).
  3. Check the assembled files, evidence links, `release/manifest.json` inventory, and actual bundle classification against the decision. Mark `G7_deliverables = pass` only for an accurate, complete, and clean record of that outcome (`easyaris tidy --check` clean). A negative or incomplete bundle must disclose unresolved issues and cannot certify stale claims. On a mismatch, fail the gate and withhold delivery.
  4. Write final checkpoint `process/checkpoints/CP_final.md` with the gate outcome and transition to `STOP`.

---

## 3. Checkpoint Protocol (3 Oversight Modes)

| Milestone | `guided` | `review-on-demand` (Default) | `autonomous` |
| :--- | :--- | :--- | :--- |
| After `SELECT` | Write `CP_*.md` & **PAUSE** for approval | Write `CP_*.md` & continue | Log event & continue |
| After `SPECIFY` | Write `CP_*.md` & continue to `RED_TEAM` | Write `CP_*.md` & continue | Log event & continue |
| Major Scope Pivot (`DECIDE -> SCOUT/SPECIFY`) | Write `CP_*.md` & **PAUSE** for approval | Write `CP_*.md` & continue | Log decision & continue |
| After `VERIFY` | Write `CP_*.md` & continue | Write `CP_*.md` & continue | Log event & continue |
| Pre-`PACKAGE` | Write `CP_*.md` & **PAUSE** for approval | Write `CP_*.md` & proceed to `PACKAGE` | Proceed to `PACKAGE` |
| Budget Exhausted / Missing Permissions | **STOP** gracefully & package partial bundle | **STOP** gracefully & package partial bundle | **STOP** gracefully & package partial bundle |

Every `process/checkpoints/CP_<round>.md` MUST be <= 40 lines and include:
1. Current state, round number, and budget consumption (`rounds_used / max_rounds`, `wall_seconds_used`, `execution_runs_used`, `tokens_used: unknown` if unavailable).
2. Gate summary (`G0`–`G7`).
3. Key verified findings, newly recorded runs, and any negative results or downgraded claims.
4. Exact next step (or decision requested if paused).

---

## 4. Crash Recovery & Session Resumption

Because subscription CLIs and IDE sessions can time out or close mid-run, never rely on conversation history to reconstruct project state:
1. Run `ar_cli.py state resume --workspace <ws>`.
2. Inspect the returned JSON/summary: `current_state`, `paused`, `open_blockers`, `stale_claims`, `budget_remaining`, and `recommended_next_action`.
3. Verify previously recorded runs with `ar_cli.py run check` before launching new work.
4. Resume cleanly from the recorded state without re-running completed runs.

---

## 5. Graceful Budget-Exhaustion Wrap-Up

When `rounds_used >= max_rounds`, `wall_seconds_used >= max_wall_seconds`, or `execution_runs_used >= max_execution_runs`:
1. Do **not** fabricate remaining experiments or rush unverified theorems into a manuscript.
2. Record `decision_type: "stop_budget"`. Follow the allowed transitions through `DECIDE` where available and enter `PACKAGE` with `--outcome incomplete_budget_stop` when permitted. Never bypass validation, broken run artifacts or unverified theorem promotions. If no legal packaging route remains, checkpoint the blocker and transition to `STOP`.
3. In `PACKAGE`, run `easyaris pack --tidy` (or `ar_cli.py release --workspace <ws>`). Verify the `incomplete_budget_stop` classification and check `release/reports/limitations.md` against the unresolved work. Record the next decisive test in the final checkpoint.
4. Transition to `STOP`.
