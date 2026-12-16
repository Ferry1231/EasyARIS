# Independent Paper/Research Review, Project-Wide Revision & Multi-Round Loop Protocol

Load this reference whenever the user requests:
1. A **paper/research-grade independent review** of the completed deliverables (`easyaris peer-review`),
2. A **project-wide revision** across problem scope, literature, proofs, code, experiments, and manuscript (`easyaris revise`), or
3. An **automated multi-round review/revision loop** (default **5 rounds**, customizable, with a Review Report and manual stop/continue gate after every round via `easyaris review-loop`).

---

## 1. Independent Paper/Research-Grade Review (`peer-review`)

1. **Auto-Route to Domain & Venue Requirements:**
   - Run `easyaris peer-review` (or `easyaris peer-review run --domain <id> --venue <id>` / `--prompt "..."`).
   - The script automatically routes the review rubric from `state.json` (or overrides) across the 24 built-in domains (or workspace auto-customized domain) and 97 venues:
     - **Theory / Math / Formal Methods / Optimization:** prioritizes proof completeness, quantifiers, edge-case counterexamples, sharpness vs. lower bounds, and symbolic/numerical checks.
     - **Systems / Databases / PL / EDA / Graphics / Robotics:** prioritizes workload realism, tuned production baselines, tail-latency/overhead breakdowns, scaling, and artifact sealing.
     - **Empirical AI / ML:** prioritizes falsifiable hypotheses, compute-matched baselines, multi-seed error bars, ablations, leakage controls, and claim-to-evidence alignment.
     - **Natural / Life / Earth Sciences:** prioritizes physical/mechanistic validity, conservation/invariance checks, leakage-free splits, uncertainty quantification, and explicit wet-lab/clinical boundaries.
     - **Statistics / Economics / Finance / Social Science:** prioritizes identification/estimand clarity, asymptotic + finite-sample calibration, placebo/sensitivity checks, and causal vs. associational precision.
2. **Execute Isolated Scholarly Critique:**
   - Read the bias-stripped packet at `reviews/packets/PEER_REV-XXX_packet.md` inside an isolated subagent / fresh non-interactive CLI session whenever supported (or after a Counterexample-First Adversarial Reset).
   - Audit the **entire workspace** (`plans/`, `literature/`, `claims/`, `proofs/`, `src/`, `runs/`, `manuscript/`, `release/`) against the routed domain & venue criteria.
   - Persist qualitative referee findings via `easyaris peer-review record --review-id PEER_REV-XXX --issues-file <findings.json>` (never rely on simulated scores such as `"Strong Accept"` or `"Oral"` to waive blockers).
   - Deliver the generated Markdown Review Report (`reviews/PEER_REV-XXX_report.md`) to the user.

---

## 2. Project-Wide Revision (`revise`) — Entire Project, Not Just Writing

**Critical rule:** Revision operates on the **entire research project** in strict upstream-to-downstream order:
1. `problem_scope` (`SPECIFY`) — tighten assumptions, definitions, and scope; propagate stale claims.
2. `literature` (`SCOUT`) — verify missing prior work to `verified_full_text` and update novelty comparisons.
3. `theory_proofs` (`EXECUTE` / `VERIFY`) — repair proof gaps, test counterexamples, or honestly downgrade unproved theorems.
4. `experiments_baselines` (`EXECUTE` / `VERIFY`) — add missing baselines, ablations, seeds, or stress tests.
5. `code_runs` (`EXECUTE` / `VERIFY`) — fix code bugs, create new runs, and seal every finalized run via `easyaris seal create`.
6. `manuscript_figures` (`WRITE_MODULAR` / `POLISH_WHOLE`) — update paper prose, tables, figures, and `claim_evidence.md` **only after** upstream layers pass verification.

### Three Explicit Revision Modes

| Mode | User Choice | Exact Command |
| :--- | :--- | :--- |
| **Mode A (`internal`)** | Revise the entire project using Feature 1's internal independent review | `easyaris revise --mode internal [--review-id PEER_REV-001] [--apply-backtrack]` |
| **Mode B (`external-prompt` + import)** | Export a copy-paste prompt for an external model, then feed its review back in | 1) `easyaris revise --mode external-prompt` -> copy `reviews/external_prompts/EXT_PROMPT-001.md` to external model<br>2) `easyaris revise --mode external --file ./ext_review.md --model "<model>" [--apply-backtrack]` |
| **Mode C (`external`)** | Directly supply an external review (file or pasted text) and revise the whole project | `easyaris revise --mode external --file ./reviewer_comments.md [--apply-backtrack]` (or `--text "..."`) |

After executing the upstream project changes and syncing the manuscript, record completion and re-validate:

```bash
easyaris check
easyaris audit
easyaris revise complete --revision-id REVISION-001 --summary "Added missing baseline run_003 (sealed), closed Lemma 2 gap, and synced manuscript" --resolve-all
```

---

## 3. Configurable Multi-Round Review / Revision Loop (`review-loop`)

- **Default round count:** **`5`** rounds (`state.json["review_revision_config"]["default_rounds"] = 5`).
- **User customization:** Change the workspace default anytime with `easyaris review-loop config --default-rounds <N>`, or override per run with `easyaris review-loop start --rounds <N>`.
- **Default reviewer inside loop:** Uses **Feature 1's internal independent review** on every round (users may also inject an external review for a specific round via `--external-file` / `--external-text` on `continue`).
- **Mandatory per-round Review Report + Human Continue / Stop Gate:**
  1. Run `easyaris review-loop start` (runs Round 1 internal independent review -> emits `reviews/LOOP-001_R01_report.md` and `revisions/REVISION-001_plan.md` -> pauses in `awaiting_user_decision`).
  2. Present the Round `k` Review Report clearly to the user (showing verdict, round-over-round delta, blockers/majors/minors by project layer, and remaining rounds).
  3. **Always ask the user** whether to:
     - **Stop manually** (`easyaris review-loop stop --reason "..."`) -> writes `reviews/LOOP-001_FINAL_SUMMARY.md` and exits cleanly, OR
     - **Execute Round `k` project-wide revision & continue** -> perform upstream project edits + manuscript sync, then run `easyaris review-loop continue --summary "..." --resolve-all` to trigger Round `k+1` and emit the next Review Report.
  4. Never silently loop through all 5 rounds without delivering each round's Review Report and allowing the user to stop or continue.
