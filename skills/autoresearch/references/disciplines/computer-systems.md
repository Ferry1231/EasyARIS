# Discipline Mode Guide: Computer Systems & Networking (网络与计算机系统)

> **#4 · `computer-systems`** | **Origin:** Built-in First-Level Discipline | **Base Integrity Profile:** `cs-ai-systems`

Load this playbook when operating in this discipline. Pair it with the selected target venue guide below for venue-calibrated research design, page budget, and writing tone.

---

## 1. Research Paradigm & Primary Artifacts
- **Core Paradigm:** Real systems architecture design, bottleneck characterization, prototype implementation, microbenchmarks + end-to-end macrobenchmarks, and tail-latency/throughput analysis.
- **Expected Verification Artifacts:**
  - System architecture TikZ diagram
  - Deterministic micro/macro benchmark suite with hardware/kernel spec
  - Tail-latency (p50/p95/p99/p99.9) & throughput plot_data
  - Resource utilization & breakdown profiling

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Hardware/OS/kernel/CPU pinning/thread-count environment fully captured in environment_capabilities.json.
2. Report tail latencies (p95, p99, p99.9) and throughput under realistic load curves — never averages alone.
3. Fair comparison against tuned production/state-of-the-art systems baselines under identical hardware and workload traces.
4. Include bottleneck breakdown (CPU, memory, network, serialization, lock contention) and overhead/failure-recovery tests.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Verify every speedup via flamegraph/stage-latency breakdown; confirm gains come from the claimed design rather than skipping safety/durability checks.
- Test adversarial workloads (skewed Zipf keys, bursty traffic, node/link failures, memory pressure).

## 4. Writing & Figure Conventions
- Motivating empirical characterization (Section 2) showing the real bottleneck BEFORE proposing the architecture.
- Clean TikZ system architecture / data-path diagrams + CDF / throughput-vs-tail-latency Matplotlib plots.

## 5. Explicit Scope Boundaries
- Prototype implementations, emulators/simulators, trace-driven evaluations, and local multi-process/container benchmarks; clearly distinguish emulated/simulated results from bare-metal cluster measurements.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, proof/experiment balance, and manuscript structure:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `nsdi` | USENIX NSDI (Networked Systems Design and Implementation) | `conference` | 12 | `double-blind` | [NSDI Guide](../venues/computer-systems/nsdi.md) |
| `osdi` | USENIX OSDI (Operating Systems Design and Implementation) *(default)* | `conference` | 12 | `double-blind` | [OSDI Guide](../venues/computer-systems/osdi.md) |
| `sigcomm` | ACM SIGCOMM | `conference` | 12 | `double-blind` | [SIGCOMM Guide](../venues/computer-systems/sigcomm.md) |
| `sosp` | ACM SOSP (Symposium on Operating Systems Principles) | `conference` | 12 | `double-blind` | [SOSP Guide](../venues/computer-systems/sosp.md) |
