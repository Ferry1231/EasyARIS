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

Every state transition is validated and persisted atomically by `scripts/state_manager.py` via `state.json` (write-to-temp + `os.replace`) and appended to `events.jsonl`.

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
- **Entry:** User supplies a coarse domain (plus optional profile, venue, budgets, and mode).
- **Actions:**
  1. Run `ar_cli.py probe --out <workspace>/environment_capabilities.json`.
  2. Run `ar_cli.py init ...` to scaffold standard directories and `research.yaml`.
  3. Mark gate `G0_capabilities` (`pass` if core runtime meets domain requirements; `conditional` if optional tools like `pdflatex` or GPU are missing, with explicit fallback noted).
- **Exit:** `environment_capabilities.json`, `research.yaml`, `state.json`, and `events.jsonl` exist and validate.

### State 2: `SCOUT`
- **Entry:** `G0_capabilities` recorded (and active discipline/venue mode guides resolved in `state.json["mode_guides"]`; see [usage-modes.md](usage-modes.md)).
- **Role:** `Topic Scout` (see [role-prompts.md](role-prompts.md)).
- **Actions (Adapted by `entry_mode` & `progression_mode`):**
  1. **Venue-Agnostic Literature Survey:** Search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the web — **NEVER restrict retrieval to the target conference/journal** unless the user explicitly asks to. Log every inspected paper (with its real `venue` or preprint server and explicit `verification_status`) into `literature/ledger.jsonl`.
  2. Scope candidate generation by `entry_mode` (`Domain -> Direction -> Topic -> Idea`):
     - `domain-driven`: Scout promising sub-directions and 3–7 structurally distinct candidate topics across the domain.
     - `direction-driven`: Skip broad domain scouting; map 3–6 sharp open topics and early ideas inside the specified direction.
     - `topic-driven`: Formulate 2–4 competing concrete technical ideas targeting the stated topic.
     - `idea-driven`: Audit the user's concrete idea directly (closest prior work across all venues/preprints + trivial/static baseline check) without brainstorming unrelated directions.
  3. Register candidate tracks via `ar_cli.py track add` when `progression_mode` is `multi-candidate`, `adaptive`, or `portfolio`.
  4. Score each candidate on objective early criteria (`verifiability`, `baseline_beat`, `novelty`, `resource_fit`) and flag open uncertainties. Compare even a user-supplied idea with the strongest recent alternative across all venues and preprints under [quality-gates.md](quality-gates.md).
- **Exit:** Candidates/tracks logged and `literature/ledger.jsonl` passes `ar_cli.py validate` (with zero single-venue tunnel-vision warnings).

### State 3: `SELECT`
- **Entry:** Candidate list / early tracks exist.
- **Role:** `Supervisor` + `Research Architect`.
- **Actions:**
  1. Apply `progression_mode`:
     - `focused`: Lock 1 track (`TRK-001`) and record rejected alternatives in `decisions/DEC_<round>.json`.
     - `multi-candidate` / `adaptive`: Score tracks (`ar_cli.py track score`), prune refuted/weak tracks (`ar_cli.py track prune`), and (for `adaptive`) converge onto the single winning track (`ar_cli.py track focus`).
     - `portfolio`: Launch isolated child workspaces (`ar_cli.py track init-subproject`) for each independent project track.
  2. Write checkpoint `checkpoints/CP_<round>.md`.
  3. **Mode Check:** If `mode == "guided"`, pause cleanly (`ar_cli.py state pause --workspace <ws> --reason "Awaiting human topic/track approval"`, or `easyaris pause "Awaiting human topic/track approval"`). In `review-on-demand` or `autonomous`, proceed to `SPECIFY`.
- **Exit:** Selection/pruning decision recorded; gate `G1_literature` evaluated.

### State 4: `SPECIFY`
- **Entry:** Topic selected.
- **Role:** `Research Architect`.
- **Actions:**
  1. Write `plans/PLAN-<id>.json` specifying exact ambient space, quantifiers, definitions, assumptions (`ASM-*`), hypotheses (`CLM-*`), strong baselines, proof obligations, compute budgets, and explicit falsification criteria.
  2. Register every assumption and hypothesis in `claims/ledger.jsonl` with explicit `depends_on` and `dependency_versions`.
  3. Write `checkpoints/CP_<round>.md`.
- **Exit:** `ar_cli.py validate` passes cleanly; gate `G2_specification` set to `pending_red_team`.

### State 5: `RED_TEAM`
- **Entry:** Formal plan and claim ledger exist.
- **Role:** `Critical Reviewer` (strictly isolated via [handoff-protocol.md](handoff-protocol.md)).
- **Actions:**
  1. Build a stripped blind-review packet: `ar_cli.py handoff build --workspace <ws> --role critical_reviewer --round <r>`.
  2. Execute isolated critique searching for same-class bound mismatches, trivial baselines, hidden regularity assumptions, degenerate toy traps, and budget/information-model mismatches.
  3. Write `reviews/REV-<id>.json` with structured issues (`blocker`, `major`, `minor`).
- **Exit / Backtrack:**
  - If blockers expose a fatal flaw in topic viability -> backtrack to `SCOUT` (or `DECIDE` to pivot).
  - If blockers expose ambiguous definitions/assumptions -> backtrack to `SPECIFY`, increment assumption versions, and run `ar_cli.py validate --propagate-stale`.
  - Advance to `EXECUTE` with `G2_specification = pass` only after concrete attempts to break the plan, explicit rejection criteria and zero open blockers or majors. Return an unfair comparison or unfalsifiable test to `SPECIFY`.

### State 6: `EXECUTE`
- **Entry:** Specification cleared red-team audit.
- **Roles:** `Theory Researcher` and `Execution Agent`.
- **Actions:**
  1. Draft structured proofs in `proofs/` and update `proof_artifacts` in `claims/ledger.jsonl` (`theory_status: "draft_proof"`).
  2. Execute reproducible experiments via `experiments/*.yaml` tasks enforcing `float64`, single-threaded BLAS (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`), fixed seeds, and explicit timeouts.
  3. Save raw numeric outputs to `runs/<run-id>/plot_data/` decoupled from plotting scripts.
  4. Immediately seal completed runs: `ar_cli.py seal create --run-dir <ws>/runs/<run-id>`.
  5. Log execution telemetry into `experiments/execution_report_*.json` and increment `execution_runs_used` in `state.json`.
- **Exit:** Proof drafts and/or sealed experiment runs exist; advance to `VERIFY` (or `DECIDE` if execution hits an irrefutable counterexample early).

### State 7: `VERIFY`
- **Entry:** Execution round produced artifacts.
- **Roles:** `Independent Verifier` and `Critical Reviewer` (isolated).
- **Actions:**
  1. Verify every sealed run hash: `ar_cli.py seal verify --run-dir <ws>/runs/<run-id>`.
  2. Re-run deterministic proof/certificate checks (e.g., exact `Fraction` replay, SymPy checks, or multi-seed reproduction) from a clean context.
  3. Build an isolated verification/review packet (`ar_cli.py handoff build --role independent_verifier` / `critical_reviewer`).
  4. Update `claims/ledger.jsonl` statuses strictly separating `theory_status` and `experimental_status`.
  5. Run `ar_cli.py validate --workspace <ws> --propagate-stale`.
  6. Write `checkpoints/CP_<round>.md`.
- **Exit:** Verification report and updated claim ledger recorded; advance to `DECIDE` (or loop back to `EXECUTE` for missing diagnostics).

### State 8: `DECIDE`
- **Entry:** Verification complete (or triggered by fatal blocker/budget limit).
- **Role:** `Supervisor`.
- **Actions:**
  1. Inspect gates `G0`–`G6`, open blocker counts, stale claims, and remaining budgets.
     - **If in doubt, backtrack.** For each proposed headline, cite the strongest objection and the evidence that answers it. Missing evidence, an open blocker or major, or a stale dependency rules out `proceed`. Record the failed criterion, affected claim IDs and next decisive test. Neither a deadline nor a polished draft lowers the bar.
     - Return to `SCOUT` if prior work subsumes the contribution, to `SPECIFY` for a changed population, assumption, comparator or success criterion, and to `EXECUTE` for a proof gap, leakage, missing ablation or unstable gain under an otherwise valid plan. Revisit `RED_TEAM` after respecification. Repeat `VERIFY` on the new evidence before reconsidering the decision.
  2. Record a `decisions/DEC-<id>.json` with one of six canonical decision types:
     - `proceed` -> advance to `WRITE_MODULAR` only after applicable `G0`–`G5` checks and a preliminary claim-to-evidence check. Keep final `G6` pending until the manuscript audit.
     - `revise` -> return to `EXECUTE` to close proof gaps or run missing ablations
     - `narrow_scope` -> return to `SPECIFY`, narrow assumptions, propagate staleness
     - `pivot_topic` -> return to `SCOUT` (pauses for approval in `guided` mode)
     - `stop_negative_result` -> prefer `PACKAGE` with `--outcome negative_result` over a weak positive paper when a checked counterexample or valid sealed test meets the precommitted failure criterion. Preserve the failed hypothesis, scope and denominator. Use `WRITE_MODULAR` for a negative-result note only when its own claims pass verification.
     - `stop_budget` -> advance to `PACKAGE` with `--outcome incomplete_budget_stop` and then `STOP`. An unfinished proof, unavailable comparator or inconclusive interval alone cannot establish refutation.
- **Exit:** Transition executed via `ar_cli.py state transition`.

### State 9: `WRITE_MODULAR`
- **Entry:** Hard-gated by `state_manager.py`: zero open `blocker` review issues, zero `stale` claims, and every manuscript theorem/proposition/lemma/corollary has verified `theory_status` + `proof_artifacts`.
- **Role:** `Paper Writer / Editor`.
- **Actions:** Follow [paper-pipeline.md](paper-pipeline.md) Units 0–3 strictly (Notation lock -> Appendix proofs -> Programmatic tables & Figure Studio 300 DPI QA -> Section-by-section drafting ending with Title & Abstract).
- **Exit:** All manuscript units drafted and figures have completed >= 2 visual QA passes.

### State 10: `POLISH_WHOLE`
- **Entry:** All modular units complete.
- **Role:** `Paper Writer / Editor` + `Independent Verifier`.
- **Actions:**
  1. Follow [paper-pipeline.md](paper-pipeline.md) Unit 4 (micro-typography, page-budget fit without margin/font hacks, float hygiene).
  2. Run `ar_cli.py paper-audit --workspace <ws>`.
  3. Cross-check `manuscript/claim_evidence.md` for every abstract and introduction result, theorem, figure and table entry against current ledger IDs and verified proofs or sealed runs.
  4. Return purely editorial errors to `WRITE_MODULAR`. Route scientific discrepancies from either writing state through `DECIDE` to the affected upstream step. Never repair missing evidence with softer adjectives.
- **Exit:** Zero audit blockers; `G6_claim_evidence = pass`.

### State 11: `PACKAGE` / `STOP`
- **Entry:** Manuscript audited OR honest negative-result / budget-exhaustion wrap-up triggered.
- **Actions:**
  1. In `guided` mode, pause before final packaging for human sign-off.
  2. Run `ar_cli.py release --workspace <ws>` to assemble `release/` (`README.md`, `limitations.md`, `disclosure.md`, `reproduction.md`, `claim_evidence.md`, `manifest.json`).
  3. Check the assembled files, evidence links, manifest hashes and actual bundle classification against the decision. Mark `G7_deliverables = pass` only for an accurate, complete record of that outcome. A negative or incomplete bundle must disclose unresolved issues and cannot certify stale claims. On a mismatch, fail the gate and withhold delivery.
  4. Write final checkpoint `checkpoints/CP_final.md` with the gate outcome and transition to `STOP`.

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

Every `checkpoints/CP_<round>.md` MUST be <= 40 lines and include:
1. Current state, round number, and budget consumption (`rounds_used / max_rounds`, `wall_seconds_used`, `execution_runs_used`, `tokens_used: unknown` if unavailable).
2. Gate summary (`G0`–`G7`).
3. Key verified findings, newly sealed runs, and any negative results or downgraded claims.
4. Exact next step (or decision requested if paused).

---

## 4. Crash Recovery & Session Resumption

Because subscription CLIs and IDE sessions can time out or close mid-run, never rely on conversation history to reconstruct project state:
1. Run `ar_cli.py state resume --workspace <ws>`.
2. Inspect the returned JSON/summary: `current_state`, `paused`, `open_blockers`, `stale_claims`, `budget_remaining`, and `recommended_next_action`.
3. Verify all previously sealed runs with `ar_cli.py seal verify` before launching new work.
4. Resume cleanly from the recorded state without re-running completed sealed runs.

---

## 5. Graceful Budget-Exhaustion Wrap-Up

When `rounds_used >= max_rounds`, `wall_seconds_used >= max_wall_seconds`, or `execution_runs_used >= max_execution_runs`:
1. Do **not** fabricate remaining experiments or rush unverified theorems into a manuscript.
2. Record `decision_type: "stop_budget"`. Follow the allowed transitions through `DECIDE` where available and enter `PACKAGE` with `--outcome incomplete_budget_stop` when permitted. Never bypass validation, tampered seals or unverified theorem promotions. If no legal packaging route remains, checkpoint the blocker and transition to `STOP`.
3. In `PACKAGE`, run `ar_cli.py release --workspace <ws>`. Verify the `incomplete_budget_stop` classification and check `release/limitations.md` against the unresolved work. Record the next decisive test in the final checkpoint.
4. Transition to `STOP`.
