# Venue Style Guide: ACM SIGCOMM (`SIGCOMM`)

> **Venue ID:** `sigcomm` | **Domain:** [Computer Systems & Networking (网络与计算机系统)](../../domains/computer-systems.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `SIGCOMM` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `SIGCOMM` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computer-systems` (Computer Systems & Networking) |
| **Core Editorial Focus** | Computer networking, congestion control, datacenter fabrics, programmable switches, routing, Internet measurements, and networked ML. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep networking insight supported by theoretical/control-theoretic stability analysis, packet-level simulation + testbed/prototype evaluation, and realistic traffic matrices.
- **Evidence & Verification Emphasis:** Flow completion time (FCT) across short/long flows, fairness/convergence under dynamic churn, line-rate feasibility, and robustness to packet loss/reordering.
- **Artifact & Reproducibility Expectations:** Packet traces, simulator configs (ns-3/custom), and reproducible plotting pipelines.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Clear network problem characterization, protocol state machine / packet header TikZ diagram, FCT CDFs and fairness/stability time-series plots.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Evaluating only homogeneous synthetic flows without realistic bursty/heavy-tailed distributions
- **Risk:** Ignoring fairness/coexistence with legacy protocols (TCP/CUBIC/DCQCN)
- **Risk:** Missing control-loop stability analysis

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-systems` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `SIGCOMM`).
- [ ] Evidence balance matches `SIGCOMM` standards (Flow completion time (FCT) across short/long flows, fairness/convergence under dynamic churn, line-rate feasibility, and robustness to packet loss/reordering.).
- [ ] Manuscript respects `SIGCOMM` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
