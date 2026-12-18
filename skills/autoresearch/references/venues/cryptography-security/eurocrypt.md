# Venue Style Guide: IACR EUROCRYPT (`EUROCRYPT`)

> **Venue ID:** `eurocrypt` | **Domain:** [Cryptography & Security (密码学与安全)](../../domains/cryptography-security.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `EUROCRYPT` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `EUROCRYPT` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 30 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `cryptography-security` (Cryptography & Security) |
| **Core Editorial Focus** | Foundational and applied cryptography, symmetric/asymmetric cryptanalysis, lattice/isogeny/code-based crypto, ZK proofs, and secure computation. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous cryptographic innovation or concrete cryptanalytic break supported by complete formal proofs or verified attack simulations.
- **Evidence & Verification Emphasis:** Exact tightness, concrete bit-security parameter validation, clean modularity of primitives, and transparent impossibility/lower-bound contrast.
- **Artifact & Reproducibility Expectations:** Parameter estimation scripts & reference benchmarks where concrete efficiency is claimed.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** LNCS format with clear Technical Overview, formal security games, full proofs in body/appendix, concrete comparison table.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unchecked edge cases in malicious-adversary simulator
- **Risk:** Concrete parameters fail standard lattice/cryptanalytic security estimates
- **Risk:** Unclear distinction from prior constructions

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `cryptography-security` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `EUROCRYPT`).
- [ ] Evidence balance matches `EUROCRYPT` standards (Exact tightness, concrete bit-security parameter validation, clean modularity of primitives, and transparent impossibility/lower-bound contrast.).
- [ ] Manuscript respects `EUROCRYPT` length/structure conventions (30 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
