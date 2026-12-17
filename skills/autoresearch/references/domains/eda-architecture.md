# Domain Research & Style Guide: EDA & Computer Architecture (芯片设计与计算机体系结构)

> **#21 · `eda-architecture`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Microarchitecture & hardware accelerator design, analytical/cycle-accurate performance-power-area (PPA) modeling, and EDA algorithms (placement, routing, logic synthesis, timing, formal equivalence).
- **Illustrative Sub-Directions (`direction-driven` examples):** `AI加速器架构`, `物理设计布局布线`, `逻辑综合`, `软硬件协同设计`, `存算一体`, `ai accelerators`, `physical design`, `logic synthesis`, `hardware-software co-design`
- **Expected Verification Artifacts:**
  - Exact PPA model (Latency/Throughput, Energy/Power, Area/LUTs/WNS/TNS)
  - Cycle-accurate / RTL / analytical roofline evaluation harness
  - Architecture block & dataflow TikZ diagrams
  - Iso-area / iso-power / iso-technology baseline comparisons

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Enforce ISO-RESOURCE fairness (iso-area, iso-power, iso-bandwidth, and matched process node e.g. 7nm/28nm — NEVER compare unscaled nodes!).
2. Report ALL THREE PPA axes (Performance, Power/Energy, Area) — never claim speedup while hiding 3x area or SRAM bloat.
3. For EDA algorithms (placement/routing/synthesis): report standard quality metrics (HPWL, WNS, TNS, congestion/DRC, area/delay) AND solver runtime with exact seeds.
4. Clearly disclose simulation/modeling fidelity (analytical roofline vs. cycle-accurate simulator vs. synthesized RTL).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Compare against strong architecture/EDA baselines (e.g., systolic array/Eyeriss/Gemmini-style baselines, DREAMPlace/ABC/OpenROAD-style baselines) under identical area/memory budgets.
- Run sensitivity sweeps across memory bandwidth, SRAM size, sparsity/workload mix, and clock frequency.

## 4. Writing & Figure Conventions
- Crisp TikZ microarchitecture/dataflow/NoC diagrams (no cluttered unreadable pin dumps) + Roofline & normalized speedup/energy-breakdown stacked bar plots.
- Explicit Hardware Configuration Table listing technology node, frequency, SRAM, DRAM bandwidth, PE count.

## 5. Explicit Scope Boundaries
- Analytical/cycle-level architecture modeling, RTL/open-source EDA prototyping, and algorithmic EDA benchmarks; clearly state when silicon tape-out is out of scope.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `asplos` | ACM ASPLOS | `conference` | 12 | `double-blind` | [ASPLOS Guide](../venues/eda-architecture/asplos.md) |
| `dac` | ACM/IEEE DAC (Design Automation Conference) | `conference` | 6 | `double-blind` | [DAC Guide](../venues/eda-architecture/dac.md) |
| `isca` | ISCA (International Symposium on Computer Architecture) *(default)* | `conference` | 12 | `double-blind` | [ISCA Guide](../venues/eda-architecture/isca.md) |
| `micro` | IEEE/ACM MICRO (International Symposium on Microarchitecture) | `conference` | 12 | `double-blind` | [MICRO Guide](../venues/eda-architecture/micro.md) |
