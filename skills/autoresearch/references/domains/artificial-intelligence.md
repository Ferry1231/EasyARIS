# Domain Research & Style Guide: Artificial Intelligence (人工智能)

> **#3 · `artificial-intelligence`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Novel learning algorithms, architectures, reasoning/agent mechanisms, theoretical-empirical bridges, and rigorous compute-matched benchmark evaluations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `多模态大模型`, `Agent`, `智能体`, `大语言模型`, `强化学习`, `计算机视觉`, `自然语言处理`, `生成式模型`, `扩散模型`, `multimodal llm`
- **Expected Verification Artifacts:**
  - Leak-free benchmark harness with multi-seed CIs
  - Compute/token/wall-clock matched strong baselines
  - Systematic ablations & failure-mode breakdown
  - TikZ method teaser + decoupled Matplotlib scaling/Pareto plots

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Strict train/val/test split isolation with zero test-set hyperparameter/prompt tuning.
2. Matched compute, parameter, token, or wall-clock budgets across proposed method and strong baselines.
3. Multi-seed mean +/- std/95% CI and paired statistical significance tests; report exact pass/fail denominators.
4. Every multi-module architecture requires component-wise ablations and honest negative/failure case analysis.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Always test a simple/static baseline (linear probe, greedy decoding, zero-shot single-pass, standard ERM) before celebrating gains.
- Never claim universal generalization from one synthetic toy dataset or one lucky seed.

## 4. Writing & Figure Conventions
- Crisp 1-page Introduction with high-craft 3-panel TikZ teaser figure illustrating mechanism and key tradeoff.
- Tables with captions strictly ABOVE tabular, best/second-best clearly formatted, zero raw code variable names.

## 5. Explicit Scope Boundaries
- Local/sandboxed reproducible ML/AI models, algorithms, and benchmarks within probed CPU/GPU hardware; never fabricate training runs or unavailable GPU telemetry.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `acl` | ACL (Annual Meeting of the Association for Computational Linguistics) | `conference` | 8 | `double-blind-arr` | [ACL Guide](../venues/artificial-intelligence/acl.md) |
| `cvpr` | CVPR (IEEE/CVF Conference on Computer Vision and Pattern Recognition) | `conference` | 8 | `double-blind` | [CVPR Guide](../venues/artificial-intelligence/cvpr.md) |
| `iclr` | ICLR (International Conference on Learning Representations) | `conference` | 10 | `double-blind-openreview` | [ICLR Guide](../venues/artificial-intelligence/iclr.md) |
| `icml` | ICML (International Conference on Machine Learning) | `conference` | 8 | `double-blind` | [ICML Guide](../venues/artificial-intelligence/icml.md) |
| `neurips` | NeurIPS (Conference on Neural Information Processing Systems) *(default)* | `conference` | 9 | `double-blind` | [NeurIPS Guide](../venues/artificial-intelligence/neurips.md) |
