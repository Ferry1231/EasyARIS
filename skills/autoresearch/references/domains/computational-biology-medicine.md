# Domain Research & Style Guide: Computational Biology & Medicine (计算生物学与医学)

> **#19 · `computational-biology-medicine`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Sequence/structure/omics algorithms, statistical genetics, single-cell/spatial analysis, biomedical ML & survival/clinical modeling with strict patient/sequence-homology split isolation.
- **Illustrative Sub-Directions (`direction-driven` examples):** `单细胞组学`, `蛋白质结构预测`, `统计遗传学`, `计算药物发现`, `临床预测建模`, `single-cell omics`, `protein modeling`, `statistical genetics`, `clinical ai`
- **Expected Verification Artifacts:**
  - Patient-level / sequence-identity / batch-isolated benchmark splits
  - Calibration, AUROC/AUPRC, C-index & subgroup-fairness evaluation tables
  - Batch-effect / confounding / external-cohort validation tests
  - Reproducible Methods & Ethics/Data-Governance statement

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. IRONCLAD LEAKAGE PREVENTION: Enforce patient-level splits (clinical/imaging), sequence-identity/homology clustering splits (proteins/DNA, e.g., <= 30% identity), or batch/donor splits (single-cell) — NEVER naive random splits!
2. Report class-imbalance-appropriate metrics (AUPRC, sensitivity at fixed specificity, calibration Brier/ECE) alongside AUROC and 95% bootstrap CIs.
3. Test robustness to batch effects, site shifts, and biological confounders (age, sex, sequencing depth, library size).
4. ETHICS & SAFETY GUARDRAIL: Never fabricate patient/clinical records, never expose PHI/private health data, and never claim clinical readiness without prospective validation.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Compare against strong domain-standard baselines (BLAST/MMseqs2/HMMer, Cox proportional hazards, logistic/GBDT on clinical features, Scanpy/Harmony/scVI).
- Run permutation/label-shuffle negative controls to verify no batch-label leakage drives predictive accuracy.

## 4. Writing & Figure Conventions
- Nature/bioinformatics multi-panel figures with clear biological interpretation, p-value/effect-size annotations (multiple-testing FDR corrected!), and exact sample sizes n.
- Explicit Methods & Data Availability section specifying cohort filtering, preprocessing, and software versions.

## 5. Explicit Scope Boundaries
- Computational algorithms, bioinformatics, and public/synthetic biomedical benchmarks; strictly excludes wet-lab protocols, clinical diagnosis, or biosecurity hazards.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `ismb-bioinformatics` | ISMB / Bioinformatics *(default)* | `conference` | 9 | `double-blind` | [ISMB Guide](../venues/computational-biology-medicine/ismb-bioinformatics.md) |
| `nature-medicine` | Nature Medicine | `journal` | 10 | `single-blind-refereed` | [Nat. Med. Guide](../venues/computational-biology-medicine/nature-medicine.md) |
| `nature-methods` | Nature Methods | `journal` | 10 | `single-blind-refereed` | [Nat. Methods Guide](../venues/computational-biology-medicine/nature-methods.md) |
| `recomb` | RECOMB (Research in Computational Molecular Biology) | `conference` | 15 | `double-blind` | [RECOMB Guide](../venues/computational-biology-medicine/recomb.md) |
