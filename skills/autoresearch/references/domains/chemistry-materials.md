# Domain Research & Style Guide: Computational Chemistry & Materials Science (计算化学与材料科学)

> **#18 · `chemistry-materials`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Quantum chemistry / electronic structure theory, ML interatomic potentials (MLIPs), molecular dynamics / enhanced sampling, crystal/property prediction, and thermodynamic/kinetic modeling.
- **Illustrative Sub-Directions (`direction-driven` examples):** `机器学习力场`, `分子动力学`, `电子结构理论`, `晶体材料设计`, `催化反应建模`, `ml interatomic potentials`, `molecular dynamics`, `electronic structure`, `crystal design`
- **Expected Verification Artifacts:**
  - Symmetry & physical conservation checks (E(3)/SE(3) equivariance, conservative forces F=-grad E)
  - Strict scaffold/composition/out-of-distribution generalization splits
  - Chemical-accuracy error tables (kcal/mol, meV/atom, meV/A) + MD stability logs
  - Reproducible benchmark & convergence plot_data

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Enforce exact physical symmetries (translational/rotational/permutational invariance or E(3) equivariance) and energy-force consistency (F = -nabla_R E) for potentials.
2. Report exact chemical units (eV vs. kcal/mol vs. Hartree; Angstrom vs. Bohr) consistently everywhere.
3. Use leak-free chemical splits (scaffold split, unseen composition/polymorph/temperature split — NEVER random splits of correlated MD frames!).
4. For MLIPs / MD simulations: verify long-trajectory energy drift and structural stability (RDF, diffusivity), NOT just static force MAE.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Compare against standard physics/chemistry baselines (classical force fields, standard DFT functional reference, standard equivariant/invariant MLIPs) on identical splits.
- Check dissociation limits, short-range Pauli repulsion, and size-extensivity (E(A+B) = E(A) + E(B) at large separation).

## 4. Writing & Figure Conventions
- Explicit computational protocol section (functional/basis set/pseudopotential/cutoff/timestep/thermostat).
- Parity plots, learning curves, RDF/energy-drift curves, and clear unit-labeled tables.

## 5. Explicit Scope Boundaries
- Theoretical/computational chemistry, molecular/crystal modeling, and public benchmark datasets; explicitly excludes wet-lab synthesis, hazardous chemical recipes, or unverified experimental synthesis claims.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `jacs` | Journal of the American Chemical Society | `journal` | 12 | `single-blind-refereed` | [JACS Guide](../venues/chemistry-materials/jacs.md) |
| `jcp-chem` | The Journal of Chemical Physics | `journal` | 15 | `single-blind-refereed` | [J. Chem. Phys. Guide](../venues/chemistry-materials/jcp-chem.md) |
| `jctc` | Journal of Chemical Theory and Computation *(default)* | `journal` | 15 | `single-blind-refereed` | [JCTC Guide](../venues/chemistry-materials/jctc.md) |
| `npj-computational-materials` | npj Computational Materials | `journal` | 12 | `single-blind-refereed` | [npj Comput. Mater. Guide](../venues/chemistry-materials/npj-computational-materials.md) |
