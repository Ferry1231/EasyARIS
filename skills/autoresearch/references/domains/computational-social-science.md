# Domain Research & Style Guide: Computational Social Science & Humanities (计算社会科学与人文)

> **#24 · `computational-social-science`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Network/contagion/opinion dynamics modeling, quasi-experimental causal inference (DiD/RDD/matching), text-as-data / LLM measurement validation against human gold labels, and agent-based social simulation.
- **Illustrative Sub-Directions (`direction-driven` examples):** `社会网络动力学`, `计算传播`, `在线社区治理`, `人机协同社会计算`, `社会因果推断`, `social network dynamics`, `computational communication`, `online governance`, `human-ai collaboration`
- **Expected Verification Artifacts:**
  - Explicit measurement-validity & construct-validity audit (inter-annotator reliability / human-validation F1)
  - Causal identification or agent-based sensitivity/parameter-sweep protocol
  - Robustness & placebo/falsification test tables
  - Ethical, privacy & bias/representation audit

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Separate correlation/prediction strictly from causal claims; causal claims require explicit identification strategy (DiD/IV/RDD/randomized) + placebo/pre-trend checks.
2. Validate automated text/LLM measurements against ground-truth labels (precision/recall/F1, Krippendorff's alpha / Cohen's kappa) and correct for measurement error in downstream regressions!
3. For agent-based models (ABMs): sweep initial conditions, network topologies, and behavioral rules across many seeds; avoid cherry-picking one stylized parameter point.
4. ETHICS & PRIVACY GUARDRAIL: Never deanonymize individuals, scrape private personal data, or fabricate human-subject responses.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Run placebo tests (pre-treatment trends, null network rewiring / configuration-model nulls) to rule out structural or temporal confounding.
- Compare complex NLP/LLM classifiers against simple transparent baselines (TF-IDF/logistic regression/validated lexicons) for measurement stability.

## 4. Writing & Figure Conventions
- Clear theoretical social-science hypotheses paired with transparent empirical/simulation tests and effect-size CIs (never p-values alone!).
- Explicit Ethics, Privacy, Construct Validity & Limitations sections.

## 5. Explicit Scope Boundaries
- Theoretical/network/ABM modeling and public/anonymized secondary benchmarks; strictly excludes unauthorized human-subject experimentation or private PII collection.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `cscw` | ACM CSCW (Computer-Supported Cooperative Work and Social Computing) | `conference` | 24 | `double-blind` | [CSCW Guide](../venues/computational-social-science/cscw.md) |
| `icwsm` | AAAI ICWSM (International Conference on Web and Social Media) *(default)* | `conference` | 11 | `double-blind` | [ICWSM Guide](../venues/computational-social-science/icwsm.md) |
| `nature-human-behaviour` | Nature Human Behaviour | `journal` | 10 | `single-blind-refereed` | [Nat. Hum. Behav. Guide](../venues/computational-social-science/nature-human-behaviour.md) |
| `pnas` | PNAS (Proceedings of the National Academy of Sciences) | `journal` | 6 | `single-blind-refereed` | [PNAS Guide](../venues/computational-social-science/pnas.md) |
