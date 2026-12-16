# Discipline Mode Guide: Data Mining & Databases (数据挖掘与数据库)

> **#5 · `data-mining-databases`** | **Origin:** Built-in First-Level Discipline | **Base Integrity Profile:** `cs-ai-systems`

Load this playbook when operating in this discipline. Pair it with the selected target venue guide below for venue-calibrated research design, page budget, and writing tone.

---

## 1. Research Paradigm & Primary Artifacts
- **Core Paradigm:** Query optimization, indexing/storage engines, transaction processing, scalable graph/tabular mining, and end-to-end throughput/accuracy scaling on real + synthetic workloads.
- **Expected Verification Artifacts:**
  - Complexity/correctness analysis (ACID/serializability/approximation error)
  - Scalability benchmarks (data size, concurrency, selectivity, skew)
  - Memory/I/O/cache-miss breakdown
  - Sealed query/dataset plot_data

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Prove or verify correctness invariants (exact query equivalence, serializability/isolation level, or approximation error bounds).
2. Benchmark across BOTH real-world datasets and controlled synthetic scalability sweeps (size, dimensionality, skew, selectivity).
3. Report build time, index memory footprint, query latency (p50/p99), and update/maintenance cost together — never query latency alone.
4. Enforce single-threaded vs. multi-threaded parity and cold-cache vs. warm-cache disclosure.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Compare against strong classic indexes/engines (B+Tree, LSM-tree, HNSW, PostgreSQL/DuckDB-style baselines) rather than naive scans.
- Test heavy-skew and dynamic insert/delete workloads where learned or static structures often degrade.

## 4. Writing & Figure Conventions
- Explicit complexity table (time, space, I/O, update cost) contrasting proposed structure vs. baselines.
- Clean TikZ index/execution-plan trees + decoupled Matplotlib scalability & memory-latency Pareto plots.

## 5. Explicit Scope Boundaries
- Local database/indexing/mining prototypes and reproducible benchmarks within available RAM/disk; explicitly disclose dataset scale.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, proof/experiment balance, and manuscript structure:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `icde` | IEEE ICDE (International Conference on Data Engineering) | `conference` | 12 | `double-blind` | [ICDE Guide](../venues/data-mining-databases/icde.md) |
| `kdd` | ACM SIGKDD | `conference` | 9 | `double-blind` | [KDD Guide](../venues/data-mining-databases/kdd.md) |
| `sigmod` | ACM SIGMOD | `conference` | 12 | `double-blind` | [SIGMOD Guide](../venues/data-mining-databases/sigmod.md) |
| `vldb` | PVLDB / VLDB *(default)* | `conference` | 12 | `double-blind` | [VLDB Guide](../venues/data-mining-databases/vldb.md) |
