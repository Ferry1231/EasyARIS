# Structured Handoff & Blind-Review Isolation Protocol

Manual copy-pasting between chat tabs injects confirmation bias, drops exact hypotheses, and drifts numbers. This protocol replaces ad-hoc prompting with structured on-disk handoff artifacts and deterministic context stripping.

---

## 1. Canonical Handoff Artifacts

Every role boundary writes and reads versioned files in the workspace:

| Transition / Boundary | Request / Input Artifact | Response / Output Artifact | Template Path |
| :--- | :--- | :--- | :--- |
| `SELECT -> SPECIFY` | `process/planning/topics/candidates.json` | `process/planning/plans/PLAN-<id>.json` | `assets/templates/research_plan.json` |
| `SPECIFY / VERIFY -> RED_TEAM` | `process/review/handoffs/r<N>_critical_reviewer_panel/<persona>.md` (+ `panel_manifest.json`) | `process/review/reviews/REV-r<N>-<persona>.json` + `REV-r<N>-panel.json` | `assets/templates/review_report.json` |
| `Architect / Theory -> Executor` | `experiments/specs/exp_<id>_task.yaml` | `experiments/exp_<id>_report.json` | `assets/templates/execution_task.yaml`, `execution_report.json` |
| `Theory / Executor -> Verifier` | `process/review/handoffs/r<N>_independent_verifier_panel/<persona>.md` (or single `r<N>_independent_verifier.md`) | `process/review/reviews/VER-r<N>-<persona>.json` + `VER-r<N>-panel.json` | `assets/templates/review_report.json` |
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

## 2. Single-Model Blind-Review Isolation & Parallel Persona Panels

When the same model writes and reviews a result, author confidence, prior verdicts, sunk effort, and a single uniform reviewing habit can anchor the review. Use both layers below and run **parallel multi-persona panels** by default. A stripped packet alone cannot guarantee independence.

### Layer A: Deterministic Packet Stripping & Parallel Panel Builder (`handoff_builder.py`)
Construct parallel blind-review panel packets (`standard` = 3 personas, `deep` = 4 personas, or `single`) via:

```bash
# Preferred: generate parallel blind packets for distinct reviewing temperaments
python3 <skill_dir>/scripts/ar_cli.py handoff panel \
  --workspace ./research_workspace \
  --role critical_reviewer \
  --round 1 \
  --preset standard

# After parallel panelists finish, aggregate with zero-averaging rules
python3 <skill_dir>/scripts/ar_cli.py handoff aggregate \
  --workspace ./research_workspace \
  --round 1 \
  --files process/review/reviews/REV-r01-adversarial_skeptic.json,process/review/reviews/REV-r01-empirical_pragmatist.json,process/review/reviews/REV-r01-novelty_positioning_referee.json \
  --execution-mode parallel_isolated_subagents

# Single-packet build (still supported for lightweight single-persona or non-blind handoffs)
python3 <skill_dir>/scripts/ar_cli.py handoff build \
  --workspace ./research_workspace \
  --role independent_verifier \
  --round 1
```

Every panelist receives the **exact same bias-stripped scientific payload** (claims, assumptions, dependency DAG, plans, recorded run manifests/metrics, literature entries, and referenced artifact paths) paired with its distinct persona mandate (`adversarial_skeptic`, `empirical_pragmatist`, `novelty_positioning_referee`, `constructive_strategist`). Check both Markdown and companion JSON against source files before dispatch.

The builder filters known fields and phrases. **Manually check** the packet and referenced excerpts for remaining cues:
- Author self-praise and confidence hype (`"novel breakthrough"`, `"groundbreaking"`, `"elegant proof"`, `"clearly beats SOTA"`, `"obviously holds"`).
- Venue-tier speculation and simulated review scores (`"Strong Accept"`, `"Oral"`, `"Spotlight"`, `"Score: 9/10"`, `"Guaranteed NeurIPS/ICML accept"`).
- Persuasive conversation history, agent chain-of-thought, and meta-commentary arguing why a flaw should be overlooked.

Before dispatch:

1. Remove self-congratulation, leading questions, desired conclusions, prior votes and appeals to effort. Replace "Confirm our robust gain" with "What is the paired difference at each matched budget, and how sensitive is it to seed choice?"
2. Compare the packet against the source. Preserve assumptions, precommitted failure criteria, negative seeds, null results, exclusions and counterexamples with the same prominence as favorable evidence. Check that filtering did not remove facts embedded in promotional sentences. If required material is missing or biased, rebuild from neutral inputs or request an unbiased supplement. Never overwrite recorded run outputs or silently patch a review packet.
3. Record the `packet_id`, `reviewer_persona`, `execution_mode`, and actual `isolation_mode` in each `REV-*.json` or `VER-*.json`. Confirm all referenced workspace artifacts exist and match the packet snapshot. Withhold `pass` on a missing decisive artifact or unresolved contradiction.

### Independent first reading & Zero-Averaging Panel Synthesis

Withhold earlier verdicts, author responses, other panelists' drafts, and automated findings during the first reading. For peer packets or external prompts that include pre-audit notes, defer those sections until the second reading. Treat visible ledger statuses and promotion labels as assertions to check. Write down a failure prediction for each central claim, test it against the raw evidence, record `attempted_falsifications`, and issue a provisional verdict. Only then aggregate via `handoff aggregate` (inner) or `peer-review record --panel-file` (outer). **Never average away or vote down a concrete evidence-backed `blocker` or `major` found by a single persona** — preserve the union of valid defects and surface all verdict disagreements explicitly.

### Layer B: Software-Adapted Parallel Context Isolation

Select the strongest isolation mechanism supported by your active AI coding software:

1. **Native Parallel Isolated Subagents (`isolation_mode: "subagent"`, `execution_mode: "parallel_isolated_subagents"`) — Preferred:**
   - **Claude Code:** Launch bundled persona agents (`reviewer-skeptic`, `reviewer-pragmatist`, `reviewer-novelty`, and `reviewer-strategist` in `plugins/claude-code/agents/`) **concurrently**, passing each subagent ONLY its own `process/review/handoffs/r<N>_*_panel/<persona>.md` packet path.
   - **Antigravity:** Invoke parallel read-only subagents pointing strictly to each persona's blind packet path.
2. **Parallel Fresh Non-Interactive CLI Sessions (`isolation_mode: "headless_cli"`, `execution_mode: "parallel_isolated_subagents"`):**
   - **Antigravity CLI (`agy -p`), Codex CLI (`codex exec`), Claude Code CLI (`claude -p`), DeepSeek Harness (`dsh`), Qoder CLI:** Spawn independent worker turns in parallel, one per persona packet, writing separate `REV-r<N>-<persona>.json` files, then merge with `easyaris handoff aggregate`.
3. **Sequential Isolated Persona Passes (`isolation_mode: "adversarial_reset"`, `execution_mode: "sequential_role_simulation"`) — Fallback for Single-Thread UIs:**
   When a software GUI (such as a single-tab IDE chat or WorkBuddy session) cannot spawn concurrent processes:
   - Run each persona sequentially with an explicit context-boundary reset reading ONLY that persona's packet, and honestly record `"execution_mode": "sequential_role_simulation"` (never claim true parallel isolation).
   - Execute a **mandatory 5-probe counterexample protocol** before issuing any `pass`:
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
