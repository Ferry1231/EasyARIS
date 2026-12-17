# Domain Research & Style Guide: Computer Graphics (计算机图形学)

> **#17 · `computer-graphics`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Physically based rendering, discrete differential geometry, physics-based animation/simulation (FEM/MPM/XPBD), neural/differentiable rendering, and visual-quality vs. frame-time/memory trade-offs.
- **Illustrative Sub-Directions (`direction-driven` examples):** `物理渲染`, `几何处理`, `物理仿真`, `神经渲染`, `可微渲染`, `physically based rendering`, `geometry processing`, `physics-based simulation`, `neural rendering`
- **Expected Verification Artifacts:**
  - Geometric/physical conservation & energy-stability analysis
  - Equal-time / equal-sample / equal-memory quantitative rendering/simulation benchmarks
  - PSNR/SSIM/LPIPS/Chamfer/Hausdorff metrics + zoom-in visual insets
  - TikZ rendering/geometry pipeline diagrams

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Render and compare methods under EQUAL compute/sample budget (equal-time or equal-SPP for rendering; equal-DOF/timestep for simulation).
2. For physics simulation: check energy/momentum conservation, stability under large timesteps, non-interpenetration, and mesh-resolution convergence.
3. For geometry processing: verify manifoldness, watertightness, invariance to rigid transforms/re-meshing, and topological edge cases.
4. Include quantitative metrics alongside zoom-in crop visual comparisons and explicit failure cases.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Test challenging geometric/optical edge cases (thin shells, sharp creases, grazing angles, glossy caustics, high-stiffness contacts).
- Never evaluate visual quality solely on cherry-picked smooth shapes without quantitative error maps.

## 4. Writing & Figure Conventions
- High-craft visual teaser + side-by-side zoom-in inset comparison figures with difference heatmaps and per-scene timings.
- Explicit complexity, memory footprint, and frame-time breakdown tables.

## 5. Explicit Scope Boundaries
- Rendering/geometry/simulation algorithms and CPU/GPU benchmarks runnable locally; clearly report hardware specs when timing.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `eurographics` | Eurographics (Computer Graphics Forum) | `conference` | 12 | `double-blind` | [Eurographics Guide](../venues/computer-graphics/eurographics.md) |
| `ieee-tvcg` | IEEE Transactions on Visualization and Computer Graphics | `journal` | 14 | `single-blind-refereed` | [IEEE TVCG Guide](../venues/computer-graphics/ieee-tvcg.md) |
| `siggraph` | ACM SIGGRAPH *(default)* | `conference` | 12 | `double-blind` | [SIGGRAPH Guide](../venues/computer-graphics/siggraph.md) |
| `tog` | ACM Transactions on Graphics | `journal` | 16 | `double-blind` | [ACM TOG Guide](../venues/computer-graphics/tog.md) |
