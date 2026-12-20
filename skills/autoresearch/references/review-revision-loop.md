# Independent Paper/Research Review, Project-Wide Revision & Multi-Round Loop Protocol

Load this reference whenever the user requests:
1. A **paper/research-grade independent review** of the completed deliverables (`easyaris peer-review`),
2. A **project-wide revision** across problem scope, literature, proofs, code, experiments, and manuscript (`easyaris revise`), or
3. An **automated multi-round review/revision loop** (default **5 rounds**, customizable, with a Review Report and manual stop/continue gate after every round via `easyaris review-loop`).

---

## 1. Independent Paper/Research-Grade Review (`peer-review`)

1. **Auto-Route to Domain & Venue Requirements:**
   - Run `easyaris peer-review` (or `easyaris peer-review run --domain <id> --venue <id>` / `--prompt "..."`).
   - The script automatically routes the review rubric from `.autoresearch/state.json` (or legacy `state.json` / overrides) across the 24 built-in domains (or workspace auto-customized domain) and 97 venues:
     - **Theory / Math / Formal Methods / Optimization:** prioritizes proof completeness, quantifiers, edge-case counterexamples, sharpness vs. lower bounds, and symbolic/numerical checks.
     - **Systems / Databases / PL / EDA / Graphics / Robotics:** prioritizes workload realism, tuned production baselines, tail-latency/overhead breakdowns, scaling, and artifact reproducibility.
     - **Empirical AI / ML:** prioritizes falsifiable hypotheses, compute-matched baselines, multi-seed error bars, ablations, leakage controls, and claim-to-evidence alignment.
     - **Natural / Life / Earth Sciences:** prioritizes physical/mechanistic validity, conservation/invariance checks, leakage-free splits, uncertainty quantification, and explicit wet-lab/clinical boundaries.
     - **Statistics / Economics / Finance / Social Science:** prioritizes identification/estimand clarity, asymptotic + finite-sample calibration, placebo/sensitivity checks, and causal vs. associational precision.
2. **Execute Isolated Scholarly Critique:**
   - Read the bias-stripped packet at `process/review/reviews/packets/PEER_REV-XXX_packet.md` inside an isolated subagent / fresh non-interactive CLI session whenever supported (or after a Counterexample-First Adversarial Reset).
   - Audit the **entire workspace** (`process/planning/plans/`, `process/literature/`, `process/verification/claims/`, `proofs/`, `src/`, `experiments/runs/`, `manuscript/`, `release/`) against the routed domain & venue criteria. Form independent objections before consulting pre-audit findings or previous verdicts. Follow [handoff-protocol.md](handoff-protocol.md) for isolation.
   - Persist qualitative referee findings via `easyaris peer-review record --review-id PEER_REV-XXX --issues-file <findings.json>` (never rely on simulated scores such as `"Strong Accept"` or `"Oral"` to waive blockers).
   - Deliver the generated Markdown Review Report (`process/review/reviews/PEER_REV-XXX_report.md`) to the user.

### Referee decision standard

Apply a top-venue bar to internal, external and loop reviews. Start by trying to reject the central contribution on technical grounds. For each headline, give the strongest rival explanation, a concrete falsification attempt and its outcome. Cite the claim ID, exact artifact location, consequence and minimum decisive repair. Do not invent defects or offset a validity failure with polished writing.

| Severity | Decision rule |
| :--- | :--- |
| **Blocker** (`blocker`) | The central conclusion fails or cannot be checked. Examples include a counterexample, test leakage or a missing proof of the main theorem. |
| **Major** (`major`) | A substantive result needs new analysis, evidence or a narrower specification even if the central contribution survives. |
| **Minor** (`minor`) | A local presentation defect whose repair changes no scientific meaning, evidence or reproducibility. |

A **weak baseline**, **unproved claim** presented as established, **missing ablation for a core component**, **overclaimed generality**, or **single-venue literature tunnel vision** (searching/citing only prior editions of the target conference/journal while missing relevant work in other venues, journals, or preprints such as arXiv/OpenReview/bioRxiv/SSRN/ePrint) is always Blocker or Major, never Minor. Use Blocker when the headline depends on it. Apply this floor even if an imported review rates it lower.

Reject a refuted central claim as stated. Request `revise` for repairable defects. Withhold `pass` until every decisive test has been performed, the evidence supports the stated scope and no blocker or major remains. An automatic `pass` is provisional until this review is complete.

---

## 2. Project-Wide Revision (`revise`) — Entire Project, Not Just Writing

For both `revise` and `review-loop`, return to the earliest affected research step. **Forbid prose-only repairs** to defects in scope, literature, theory, baselines, experiments or code. Follow the allowed transitions in [workflow-state-machine.md](workflow-state-machine.md). A generated plan or state change alone repairs nothing.

1. `problem_scope` (`SPECIFY`) — tighten assumptions, definitions, and scope; propagate stale claims.
2. `literature` (`SCOUT`) — verify missing prior work to `verified_full_text` and update novelty comparisons.
3. `theory_proofs` (`EXECUTE` / `VERIFY`) — repair proof gaps, test counterexamples, or honestly downgrade unproved theorems.
4. `experiments_baselines` (`EXECUTE` / `VERIFY`) — add missing baselines, ablations, seeds, or stress tests.
5. `code_runs` (`EXECUTE` / `VERIFY`) — fix code bugs, create new runs under `experiments/runs/`, and record every finalized run via `easyaris run record`.
6. `manuscript_figures` (`WRITE_MODULAR` / `POLISH_WHOLE`) — update paper prose, tables, figures, and `claim_evidence.md` **only after** upstream layers pass verification.

If the specification changes, repeat `RED_TEAM`. Re-audit changed proof steps and every dependent conclusion. For any change affecting measured results, return to `EXECUTE`, rerun affected methods and controls under the same protocol, assign fresh run IDs, record outputs with `easyaris run record`, and repeat `VERIFY`. Preserve the original failures. If repair is infeasible, downgrade or withdraw the claim and record the loss of scope separately from a successful fix.

### Three Explicit Revision Modes

| Mode | User Choice | Exact Command |
| :--- | :--- | :--- |
| **Mode A (`internal`)** | Revise the entire project using Feature 1's internal independent review | `easyaris revise --mode internal [--review-id PEER_REV-001] [--apply-backtrack]` |
| **Mode B (`external-prompt` + import)** | Export a copy-paste prompt for an external model, then feed its review back in | 1) `easyaris revise --mode external-prompt` -> copy `process/review/reviews/external_prompts/EXT_PROMPT-001.md` to external model<br>2) `easyaris revise --mode external --file ./ext_review.md --model "<model>" [--apply-backtrack]` |
| **Mode C (`external`)** | Directly supply an external review (file or pasted text) and revise the whole project | `easyaris revise --mode external --file ./reviewer_comments.md [--apply-backtrack]` (or `--text "..."`) |

For Mode B, include the following mandate with the external prompt. For Mode C, check the returned review against it before relying on the verdict.

> Try to falsify each headline. Give the exact premise or control tested, input, expected failure, observed outcome and evidence location. Rate weak baselines, unsupported claims, missing core ablations and excess scope at least Major. List inaccessible artifacts and unperformed checks. Withhold `pass` if all you saw was an excerpt or aggregate score.

### Evidence required for closure

Before updating issue statuses, preserve the original findings. Include one row per issue in the round report or accompanying review record.

| Issue and claim ID | Previous evidence and failure | Changed evidence | Independent retest | Disposition |
| :--- | :--- | :--- | :--- | :--- |
| Original IDs and any replacements | Prior proof line, plan version or run ID and failed criterion | Revised derivation, verified source, versioned plan or new recorded run IDs | Same challenge, observed result and verifier reference | Open, resolved or downgraded with reason |

Mark a scientific issue `resolved` only when the underlying evidence has changed and an independent repeat of the original challenge confirms the fix. A renamed run, rewritten paragraph, or smaller issue count supplies no such evidence. For a purely editorial minor, show the corrected passage or rendered figure and a repeat inspection. A downgrade is `wontfix_downgraded`, never a successful repair.

After verification and manuscript sync, run `easyaris check` and `easyaris audit`. Use `--resolved` with comma-separated IDs for individually verified fixes. The following full-closure example applies **only** if every issue has its own verified change:

```bash
easyaris check
easyaris audit
easyaris revise complete --revision-id REVISION-001 --summary "Added missing baseline run_003, closed Lemma 2 gap, and synced manuscript" --resolve-all
```

---

## 3. Configurable Multi-Round Review / Revision Loop (`review-loop`)

- **Default round count:** **`5`** rounds (`.autoresearch/state.json["review_revision_config"]["default_rounds"] = 5`).
- **User customization:** Change the workspace default anytime with `easyaris review-loop config --default-rounds <N>`, or override per run with `easyaris review-loop start --rounds <N>`.
- **Default reviewer inside loop:** Uses **Feature 1's internal independent review** on every round (users may also inject an external review for a specific round via `--external-file` / `--external-text` on `continue`).
- **Mandatory per-round Review Report + Human Continue / Stop Gate:**
  1. Run `easyaris review-loop start` for Round 1. Inspect `process/review/reviews/LOOP-001_R01_report.md` and `process/review/revisions/REVISION-001_plan.md`.
  2. Present the Round `k` Review Report with verdict, severity by layer, remaining rounds and the evidence changes above. Reconcile new, persistent, reopened, downgraded and resolved issues by claim and failure mode even if IDs change. Carry missing or unverified fixes forward as open.
  3. In `awaiting_user_decision`, **always ask the user** whether to:
     - **Stop manually** (`easyaris review-loop stop --reason "..."`) -> writes `process/review/reviews/LOOP-001_FINAL_SUMMARY.md` and exits cleanly, OR
     - **Execute Round `k` project-wide revision & continue** -> repair and verify upstream work, then sync the manuscript. Run `easyaris review-loop continue --summary "..." --resolve-all` only for verified full closure. For partial progress use `--resolved` with verified IDs only, omitting both resolution flags if none qualify.
  4. Never silently loop through all 5 rounds. A stop, round limit or automatic convergence does not resolve issues. Deliver the final report with outstanding defects and withhold scientific sign-off if any required evidence is missing.
