# Venue Style Guide: IEEE Symposium on Security and Privacy (S&P / Oakland) (`IEEE S&P`)

> **Venue ID:** `ieee-sp` | **Domain:** [Cryptography & Security (密码学与安全)](../../domains/cryptography-security.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `IEEE S&P` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `IEEE S&P` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 13 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `cryptography-security` (Cryptography & Security) |
| **Core Editorial Focus** | Systems security, applied cryptography, privacy/DP, ML security, software/hardware security, and network/web security. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clear, realistic threat model addressing a high-stakes security/privacy problem, backed by strong defensive/analytical guarantees, thorough evaluation, and ethical rigor.
- **Evidence & Verification Emphasis:** Explicit threat model & trust assumptions, adaptive/strong attacker evaluation (never weak strawman attacks!), overhead/false-positive analysis, and Ethics Considerations.
- **Artifact & Reproducibility Expectations:** Artifact Evaluation encouraged; mandatory ethical/safety guardrails.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 13-page IEEE two-column format: Motivation -> Threat Model -> Design & Security Analysis -> Evaluation (Security + Performance) -> Ethics & Limitations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unrealistic or shifting threat model
- **Risk:** Evaluating defenses only against weak/non-adaptive adversaries
- **Risk:** Missing Ethics Considerations or responsible disclosure discussion

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `cryptography-security` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `IEEE S&P`).
- [ ] Evidence balance matches `IEEE S&P` standards (Explicit threat model & trust assumptions, adaptive/strong attacker evaluation (never weak strawman attacks!), overhead/false-positive analysis, and Ethics Considerations.).
- [ ] Manuscript respects `IEEE S&P` length/structure conventions (13 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
