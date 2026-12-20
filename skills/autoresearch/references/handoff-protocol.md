# Structured Handoff & Blind-Review Isolation Protocol

Manual copy-pasting between chat tabs injects confirmation bias, drops exact hypotheses, and drifts numbers. This protocol replaces ad-hoc prompting with structured on-disk handoff artifacts and deterministic context stripping.

---

## 1. Canonical Handoff Artifacts

Every role boundary writes and reads versioned files in the workspace:

| Transition / Boundary | Request / Input Artifact | Response / Output Artifact | Template Path |
| :--- | :--- | :--- | :--- |
| `SELECT -> SPECIFY` | `process/planning/topics/candidates.json` | `process/planning/plans/PLAN-<id>.json` | `assets/templates/research_plan.json` |
| `SPECIFY / VERIFY -> RED_TEAM` | `process/review/handoffs/r<N>_critical_reviewer.md` (+ `.json`) | `process/review/reviews/REV-<id>.json` | `assets/templates/review_report.json` |
| `Architect / Theory -> Executor` | `experiments/specs/exp_<id>_task.yaml` | `experiments/exp_<id>_report.json` | `assets/templates/execution_task.yaml`, `execution_report.json` |
| `Theory / Executor -> Verifier` | `process/review/handoffs/r<N>_independent_verifier.md` (+ `.json`) | `process/review/reviews/VER-<id>.json` | `assets/templates/review_report.json` |
| `VERIFY -> DECIDE` | `process/verification/claims/ledger.jsonl` + `process/review/reviews/*.json` | `process/verification/decisions/DEC-<id>.json` | `assets/templates/decision_record.json` |

### Proof Obligation Format (`process/planning/plans/proof_obligation_<id>.yaml`)
When handing a mathematical claim from `Research Architect` to `Theory Researcher` or `Independent Verifier`, specify:
```yaml
obligation_id: "PO-001"
claim_id: "CLM-001"
required_assumptions:
  - "ASM-001"
exact_quantifiers: "For all integers r >= 2 and all x in [-1, 1]"
target_artifact: "proofs/clm_001_proof.md"
verification_checks:
  - "Check boundary cases r=2 and endpoint x = +-1"
  - "Replay rational identity via stdlib fractions.Fraction"
```

---

## 2. Single-Model Blind-Review Isolation Protocol

When the same model writes and reviews a result, author confidence, prior verdicts and sunk effort can anchor the review. Use both layers below. A stripped packet alone cannot guarantee independence.

### Layer A: Deterministic Packet Stripping (`handoff_builder.py`)
Always construct critic and verifier inputs via:

```bash
python3 <skill_dir>/scripts/ar_cli.py handoff build \
  --workspace ./research_workspace \
  --role critical_reviewer \
  --round 1
```

Repeat with `--role independent_verifier` for verification. Treat the generated Markdown and companion JSON as one packet. Check both files against the source before dispatch. The JSON contains the fuller record, including:
- Exact claim statements, assumptions, dependency DAG, and current `theory_status` / `experimental_status` from `process/verification/claims/ledger.jsonl`.
- Problem specification, baselines, and falsification criteria from `process/planning/plans/PLAN-*.json`.
- Reported numbers, commands, and metrics from recorded `experiments/runs/*/run_manifest.json` and `metrics.json`. Verify them independently.
- Literature entries from `process/literature/ledger.jsonl` and paths and sizes for proof drafts and run manifests. Use `--artifact` for additional files the reviewer must inspect.

The builder filters known fields and phrases. **Manually check** the packet and referenced excerpts for remaining cues:
- Author self-praise and confidence hype (`"novel breakthrough"`, `"groundbreaking"`, `"elegant proof"`, `"clearly beats SOTA"`, `"obviously holds"`).
- Venue-tier speculation and simulated review scores (`"Strong Accept"`, `"Oral"`, `"Spotlight"`, `"Score: 9/10"`, `"Guaranteed NeurIPS/ICML accept"`).
- Persuasive conversation history, agent chain-of-thought, and meta-commentary arguing why a flaw should be overlooked.

Before dispatch:

1. Remove self-congratulation, leading questions, desired conclusions, prior votes and appeals to effort. Replace "Confirm our robust gain" with "What is the paired difference at each matched budget, and how sensitive is it to seed choice?"
2. Compare the packet against the source. Preserve assumptions, precommitted failure criteria, negative seeds, null results, exclusions and counterexamples with the same prominence as favorable evidence. Check that filtering did not remove facts embedded in promotional sentences. If required material is missing or biased, rebuild from neutral inputs or request an unbiased supplement. Never overwrite recorded run outputs or silently patch a review packet.
3. Record the `packet_id` and actual `isolation_mode` in `process/review/reviews/REV-*.json` or the verifier report. Confirm all referenced workspace artifacts exist and match the packet snapshot. Withhold `pass` on a missing decisive artifact or unresolved contradiction.

### Independent first reading

Withhold earlier verdicts, author responses and automated findings during the first reading. For peer packets or external prompts that include pre-audit notes, defer those sections until the second reading. Treat visible ledger statuses and promotion labels as assertions to check. Write down a failure prediction for each central claim, test it against the raw evidence and record a provisional verdict. Only then compare with prior judgments. Log unavoidable prior exposure and seek a fresh review for affected claims. Never describe a same-thread reset as independent replication.

### Layer B: Software-Adapted Context Isolation

Select the strongest isolation mechanism supported by your active AI coding software:

1. **Native Isolated Subagent (`isolation_mode: "subagent"`) — Preferred:**
   - **Claude Code:** Invoke the bundled `critical-reviewer` or `independent-verifier` agent defined in `plugins/claude-code/agents/` passing ONLY the generated `process/review/handoffs/r<N>_*.md` path.
   - **Antigravity:** Invoke a clean read-only subagent or isolated review task pointing strictly to the handoff packet path.
2. **Fresh Non-Interactive CLI Session (`isolation_mode: "headless_cli"`):**
   - **Antigravity CLI:** `agy -p "Act strictly as an adversarial Critical Reviewer. Read ONLY <ws>/process/review/handoffs/r01_critical_reviewer.md and referenced artifacts. Write <ws>/process/review/reviews/REV-001.json following review_report.json schema."`
   - **Codex CLI:** Launch a separate `codex exec` invocation reading only the handoff packet.
   - **Claude Code CLI:** `claude -p "Read ONLY <ws>/process/review/handoffs/r01_critical_reviewer.md ..."`
   - **DeepSeek Harness (`dsh`):** Spawn a clean worker turn scoped only to the handoff packet.
3. **Counterexample-First Adversarial Reset (`isolation_mode: "adversarial_reset"`) — Fallback for Single-Thread UIs:**
   When a software GUI (such as a single-tab IDE chat or WorkBuddy session) cannot spawn an isolated process:
   - Explicitly declare a context boundary: *"Switching to isolated Critical Reviewer mode. Ignoring all prior author rationale; reading ONLY `process/review/handoffs/r<N>_critical_reviewer.md`."*
   - Execute a **mandatory 5-probe counterexample protocol** before issuing a verdict. Record what was tested and why any inapplicable probe does not bear on the claim.
     1. Attempt to construct a smallest concrete counterexample (`n=1, 2`, `r=2`, degenerate 2-atom distribution, boundary parameters).
     2. Check whether upper and lower bounds operate on the exact same model/regularity class.
     3. Try a static or analytical baseline (Jensen, constant cap, linear plug-in) and the strongest recent alternative. Check leakage, seed selection and tuning parity.
     4. Verify that every cited comparison in `process/literature/ledger.jsonl` is `verified_full_text` and uses identical definitions.
     5. Inspect whether any claimed theorem relies on numerical PGD/grid agreement instead of a complete proof.

---

## 3. Resolution & Closure Rules

- A `blocker` issue in `process/review/reviews/REV-*.json` can NEVER be closed by arguing that "reviewers will likely accept it anyway" or by adding a simulated acceptance score.
- Apply the following closure rules to both `blocker` and `major` findings:
  1. `status: "resolved"` — cite the old failure and changed evidence in `resolution_note` (a verified comparison, a diff to `proofs/` or `process/planning/plans/`, or a newly recorded run `experiments/runs/<new-run-id>/`). Require an independent retest of the original objection and its observed outcome.
  2. `status: "wontfix_downgraded"` — accompanied by explicitly downgrading the affected claim in `process/verification/claims/ledger.jsonl` (e.g., from `allowed_in_manuscript_as: "theorem"` to `"conjecture"`, `"negative_result"`, or `"excluded"`) and recording a `process/verification/decisions/DEC-*.json` entry.
- Check the downgraded scope against [quality-gates.md](quality-gates.md), propagate staleness and remove unsupported dependent claims. A downgrade does not validate the original result.
