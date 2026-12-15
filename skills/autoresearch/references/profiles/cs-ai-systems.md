# Domain Profile: Computer Science, AI & Systems (`cs-ai-systems`)

Use this profile for machine learning algorithms, LLM/agent workflows, optimization heuristics, retrieval/indexing methods, systems benchmarks, and empirical AI evaluations.

---

## 1. Domain-Specific Guardrails

1. **Strict Leak-Free Data Splits:**
   - Enforce ironclad separation between `train`, `validation`, and `test` splits (plus temporal or group stratification where leakage across users/documents/timestamps could occur).
   - Never tune prompts, hyperparameters, thresholds, or architectural choices on the held-out test set. Record split hashes inside `runs/<run-id>/seal_manifest.json`.
2. **Compute-, Token-, and Wall-Clock-Matched Strong Baselines:**
   - Compare against **strong, fairly tuned baselines** under matched budgets: identical hardware, matched FLOPs/epochs/wall-clock time, or matched inference token/tool-call budgets for agent methods.
   - Include a **simple/static baseline** (e.g., linear probe, BM25, zero-shot single-pass prompt, standard greedy/best-of-N baseline) to verify that added complexity genuinely earns its cost.
3. **Multi-Seed Variance, Confidence Intervals & Statistical Testing:**
   - Never report a single lucky seed as a scientific improvement. Run multiple fixed seeds (minimum 3–5 for heavy training; >= 10 for lightweight benchmarks/simulators) and report mean +/- standard error or 95% bootstrap/t-interval alongside paired significance tests (e.g., paired bootstrap or Wilcoxon signed-rank).
   - Report exact denominators (`passed / total`) and separate timeout/crash failures from accuracy errors.
4. **Mandatory Ablations & Error Analysis:**
   - Every multi-component system MUST include an ablation study removing or replacing each core module one at a time, plus a categorized failure-mode breakdown on errors.
5. **Reproducibility Manifest & Honest Cost Accounting:**
   - Record Python version, package versions, hardware (`environment_capabilities.json`), exact seeds, CLI flags, wall-clock runtime, and (for LLM/agent runs) token counts when measurable — or explicitly `"unknown"` when a subscription host does not expose token telemetry. Never fabricate `$0` or invented token counts.

---

## 2. Mandatory Verification Gates

| Check | Requirement |
| :--- | :--- |
| **Leakage Audit** | `RED_TEAM` and `VERIFY` verify zero overlap between train/val/test IDs and zero test-set tuning. |
| **Budget Parity Audit** | Every baseline runs under documented matched compute/token/wall-clock limits in single-threaded or identically configured hardware. |
| **Multi-Seed Stability** | Claims of improvement require confidence intervals or paired statistical checks across all seeds — including negative seeds! |
| **Ablation Attribution** | Main performance delta is demonstrably attributable to the proposed mechanism rather than extra compute, prompt length, or data augmentation. |

---

## 3. Recommended Artifacts & Figures
- `runs/<run-id>/plot_data/per_seed_metrics.json`: Raw per-seed, per-task scores decoupled from plotting.
- **Figures:** Native TikZ system/agent pipeline diagram (clean block primitives, zero text walls) + decoupled Matplotlib scaling/Pareto frontier plots (accuracy vs. wall-clock/tokens) with shaded CI bands and distinct markers/linestyles.
