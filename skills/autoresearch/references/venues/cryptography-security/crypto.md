# Venue Style Guide: IACR CRYPTO (Annual International Cryptology Conference) (`CRYPTO`)

> **Venue ID:** `crypto` | **Domain:** [Cryptography & Security (密码学与安全)](../../domains/cryptography-security.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `CRYPTO` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `CRYPTO` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 30 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `cryptography-security` (Cryptography & Security) |
| **Core Editorial Focus** | Premier theoretical and foundational cryptography: foundations, ZK, MPC, FHE, post-quantum/lattices, cryptanalysis, and quantum cryptography. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Breakthrough cryptographic primitive, tighter reduction, new feasibility/impossibility result, or major cryptanalysis with completely airtight game-hopping/simulation proofs.
- **Evidence & Verification Emphasis:** Exact security definitions, tight reduction losses, standard-model or clearly justified ROM/QROM proofs, and explicit parameter/asymptotic comparison table.
- **Artifact & Reproducibility Expectations:** Complete proofs required; concrete prototype benchmarks optional unless claiming practical speedups.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** LNCS full paper (<= 30 pages main + unlimited appendix); Technical Overview with intuitive attack-and-fix story -> Formal Definitions -> Construction -> Hybrid Proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Flaw in hybrid indistinguishability or extractor rewinding argument
- **Risk:** Hidden non-standard or circular hardness assumption
- **Risk:** Incremental efficiency tweak without conceptual cryptographic novelty

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `cryptography-security` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `CRYPTO`).
- [ ] Evidence balance matches `CRYPTO` standards (Exact security definitions, tight reduction losses, standard-model or clearly justified ROM/QROM proofs, and explicit parameter/asymptotic comparison table.).
- [ ] Manuscript respects `CRYPTO` length/structure conventions (30 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
