# Venue Style Guide: IEEE ISIT (International Symposium on Information Theory) (`ISIT`)

> **Venue ID:** `isit` | **Domain:** [Information Theory & Communications (信息论与通信理论)](../../domains/information-theory-communications.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ISIT` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ISIT` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 5 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `information-theory-communications` (Information Theory & Communications) |
| **Core Editorial Focus** | Flagship annual conference across all areas of information theory, coding, privacy/security IT, and statistical inference limits. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Crisp, fresh, mathematically sound theorem or coding construction cleanly presented in 5 two-column pages (+ optional appendix/extended version).
- **Evidence & Verification Emphasis:** Sharp, immediately verifiable main theorem, clear proof sketch of key steps, and exact comparison to benchmark bounds.
- **Artifact & Reproducibility Expectations:** Companion complete proofs in proofs/ + reproducible numerical bound scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Tight 5-page IEEE two-column format; zero wasted prose, state main theorem by Page 2, clear proof sketch with full details in companion proof artifact.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Crowded unreadable 5-page dump with missing key proof steps
- **Risk:** Theorem hypotheses ambiguous or hidden
- **Risk:** Insufficient novelty over prior ISIT/TIT results

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `information-theory-communications` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ISIT`).
- [ ] Evidence balance matches `ISIT` standards (Sharp, immediately verifiable main theorem, clear proof sketch of key steps, and exact comparison to benchmark bounds.).
- [ ] Manuscript respects `ISIT` length/structure conventions (5 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
