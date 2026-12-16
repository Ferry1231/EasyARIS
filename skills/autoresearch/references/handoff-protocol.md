# Structured Handoff & Blind-Review Isolation Protocol

Manual copy-pasting between chat tabs injects confirmation bias, drops exact hypotheses, and drifts numbers. This protocol replaces ad-hoc prompting with structured on-disk handoff artifacts and deterministic context stripping.

---

## 1. Canonical Handoff Artifacts

Every role boundary writes and reads versioned files in the workspace:

| Transition / Boundary | Request / Input Artifact | Response / Output Artifact | Template Path |
| :--- | :--- | :--- | :--- |
| `SELECT -> SPECIFY` | `topics/candidates.json` | `plans/PLAN-<id>.json` | `assets/templates/research_plan.json` |
| `SPECIFY / VERIFY -> RED_TEAM` | `handoffs/r<N>_critical_reviewer.md` (+ `.json`) | `reviews/REV-<id>.json` | `assets/templates/review_report.json` |
| `Architect / Theory -> Executor` | `experiments/exp_<id>_task.yaml` | `experiments/exp_<id>_report.json` | `assets/templates/execution_task.yaml`, `execution_report.json` |
| `Theory / Executor -> Verifier` | `handoffs/r<N>_independent_verifier.md` (+ `.json`) | `reviews/VER-<id>.json` | `assets/templates/review_report.json` |
| `VERIFY -> DECIDE` | `claims/ledger.jsonl` + `reviews/*.json` | `decisions/DEC-<id>.json` | `assets/templates/decision_record.json` |

### Proof Obligation Format (`plans/proof_obligation_<id>.yaml`)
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

When the same AI subscription model authors a proof or experiment and then reviews it in the same chat thread, sycophancy and sunk-cost persuasion systematically hide flaws. Eliminate confirmation bias in two layers:

### Layer A: Deterministic Packet Stripping (`handoff_builder.py`)
Always construct critic and verifier inputs via:

```bash
python3 <skill_dir>/scripts/ar_cli.py handoff build \
  --workspace ./research_workspace \
  --role critical_reviewer \
  --round 1
```

What `handoff_builder.py` **INCLUDES**:
- Exact claim statements, assumptions, dependency DAG, and current `theory_status` / `experimental_status` from `claims/ledger.jsonl`.
- Problem specification, baselines, and falsification criteria from `plans/PLAN-*.json`.
- Raw verified numbers, metrics, and SHA-256 hashes from sealed `runs/*/seal_manifest.json` and `metrics.json`.
- Exact file paths and SHA-256 digests of proof drafts and literature entries (`literature/ledger.jsonl`).

What `handoff_builder.py` **STRIPS AUTOMATICALLY**:
- Author self-praise and confidence hype (`"novel breakthrough"`, `"groundbreaking"`, `"elegant proof"`, `"clearly beats SOTA"`, `"obviously holds"`).
- Venue-tier speculation and simulated review scores (`"Strong Accept"`, `"Oral"`, `"Spotlight"`, `"Score: 9/10"`, `"Guaranteed NeurIPS/ICML accept"`).
- Persuasive conversation history, agent chain-of-thought, and meta-commentary arguing why a flaw should be overlooked.

Every generated packet is hashed (`packet_sha256`), and the resulting `reviews/REV-*.json` MUST record that exact `packet_sha256` and `isolation_mode`.

### Layer B: Software-Adapted Context Isolation

Select the strongest isolation mechanism supported by your active AI coding software:

1. **Native Isolated Subagent (`isolation_mode: "subagent"`) — Preferred:**
   - **Claude Code:** Invoke the bundled `critical-reviewer` or `independent-verifier` agent defined in `plugins/claude-code/agents/` passing ONLY the generated `handoffs/r<N>_*.md` path.
   - **Antigravity:** Invoke a clean read-only subagent or isolated review task pointing strictly to the handoff packet path.
2. **Fresh Non-Interactive CLI Session (`isolation_mode: "headless_cli"`):**
   - **Antigravity CLI:** `agy -p "Act strictly as an adversarial Critical Reviewer. Read ONLY <ws>/handoffs/r01_critical_reviewer.md and referenced artifacts. Write <ws>/reviews/REV-001.json following review_report.json schema."`
   - **Codex CLI:** Launch a separate `codex exec` invocation reading only the handoff packet.
   - **Claude Code CLI:** `claude -p "Read ONLY <ws>/handoffs/r01_critical_reviewer.md ..."`
   - **DeepSeek Harness (`dsh`):** Spawn a clean worker turn scoped only to the handoff packet.
3. **Counterexample-First Adversarial Reset (`isolation_mode: "adversarial_reset"`) — Fallback for Single-Thread UIs:**
   When a software GUI (such as a single-tab IDE chat or WorkBuddy session) cannot spawn an isolated process:
   - Explicitly declare a context boundary: *"Switching to isolated Critical Reviewer mode. Ignoring all prior author rationale; reading ONLY `handoffs/r<N>_critical_reviewer.md`."*
   - Execute a **mandatory 5-probe counterexample protocol** BEFORE writing any praise:
     1. Attempt to construct a smallest concrete counterexample (`n=1, 2`, `r=2`, degenerate 2-atom distribution, boundary parameters).
     2. Check whether upper and lower bounds operate on the exact same model/regularity class.
     3. Test whether a simple static or analytical baseline (Jensen, constant cap, linear plug-in, unregularized baseline) already matches or beats the claimed improvement.
     4. Verify that every cited comparison in `literature/ledger.jsonl` is `verified_full_text` and uses identical definitions.
     5. Inspect whether any claimed theorem relies on numerical PGD/grid agreement instead of a complete proof.

---

## 3. Resolution & Closure Rules

- A `blocker` issue in `reviews/REV-*.json` can NEVER be closed by arguing that "reviewers will likely accept it anyway" or by adding a simulated acceptance score.
- Valid closures for a `blocker`:
  1. `status: "resolved"` — accompanied by a concrete diff to `proofs/`, `plans/`, or a newly sealed run `runs/<new-run-id>/`, confirmed by re-verification.
  2. `status: "wontfix_downgraded"` — accompanied by explicitly downgrading the affected claim in `claims/ledger.jsonl` (e.g., from `allowed_in_manuscript_as: "theorem"` to `"conjecture"`, `"negative_result"`, or `"excluded"`) and recording a `decisions/DEC-*.json` entry.
