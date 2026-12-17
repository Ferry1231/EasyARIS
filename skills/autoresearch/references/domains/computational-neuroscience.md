# Domain Research & Style Guide: Computational Neuroscience (计算神经科学)

> **#20 · `computational-neuroscience`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Biophysical & rate/spiking circuit dynamics (mean-field, low-rank RNNs, attractors, plasticity), neural encoding/decoding & latent-variable models, and normative/Bayesian theories of neural computation.
- **Illustrative Sub-Directions (`direction-driven` examples):** `脉冲神经网络`, `神经环路动力学`, `神经编码与解码`, `突触可塑性`, `spiking neural networks`, `neural circuit dynamics`, `neural decoding`, `synaptic plasticity`
- **Expected Verification Artifacts:**
  - Dynamical-systems / mean-field stability & bifurcation analysis
  - Deterministic ODE/SDE spiking/rate circuit simulations (float64)
  - Trial/session/subject-isolated encoding/decoding benchmarks
  - Phase portraits, raster/PSTH & latent-trajectory Matplotlib figures

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Enforce trial/session/subject-level splits for neural decoding/encoding models (preventing temporal autocorrelation leakage across adjacent time bins!).
2. Verify dynamical stability, firing-rate plausibility (Hz, refractory/E-I balance constraints), and timestep convergence for spiking/ODE simulations.
3. Include null/shuffled-control models (e.g., circular time-shift null, linear/GLM baseline, untrained/random RNN baseline) to verify non-trivial explanatory power.
4. Clearly separate normative/mechanistic model predictions from confirmed in-vivo biological fact.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Test whether a simple linear GLM / ridge regression / PCA baseline already explains the same variance as a deep neural model.
- Formulate explicit falsifiable experimental predictions that distinguish the proposed circuit mechanism from competing hypotheses.

## 4. Writing & Figure Conventions
- Clean TikZ circuit/connectivity schematics (distinct excitatory vs. inhibitory synapses) + Matplotlib raster/firing-rate/bifurcation/variance-explained plots.
- Report biological units (ms, mV, Hz), trial counts, and subject/seed error bars explicitly.

## 5. Explicit Scope Boundaries
- Theoretical/computational circuit modeling and analysis of public/synthetic neural benchmarks; excludes animal/human wet-lab intervention.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `journal-of-neuroscience` | The Journal of Neuroscience | `journal` | 15 | `single-blind-refereed` | [J. Neurosci. Guide](../venues/computational-neuroscience/journal-of-neuroscience.md) |
| `nature-neuroscience` | Nature Neuroscience | `journal` | 10 | `single-blind-refereed` | [Nat. Neurosci. Guide](../venues/computational-neuroscience/nature-neuroscience.md) |
| `neural-computation` | Neural Computation | `journal` | 30 | `single-blind-refereed` | [Neural Comput. Guide](../venues/computational-neuroscience/neural-computation.md) |
| `plos-comp-bio` | PLOS Computational Biology *(default)* | `journal` | Flexible / Archival | `single-blind-refereed` | [PLOS Comp. Biol. Guide](../venues/computational-neuroscience/plos-comp-bio.md) |
