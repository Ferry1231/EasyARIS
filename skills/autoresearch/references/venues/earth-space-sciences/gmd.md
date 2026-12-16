# Venue Mode Guide: Geoscientific Model Development (`GMD`)

> **Venue ID:** `gmd` | **Discipline:** [Computational Earth & Space Sciences (计算地球与空间科学)](../../disciplines/earth-space-sciences.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 25 main-body pages |
| **Review Model** | `open-interactive-review` |
| **Parent Discipline** | `earth-space-sciences` (Computational Earth & Space Sciences) |
| **Core Editorial Focus** | Numerical models of Earth systems, model descriptions, verification benchmarks, coupling frameworks, and open reproducible geoscientific software. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Complete, transparent mathematical + algorithmic model specification backed by canonical verification tests, convergence/conservation diagnostics, and mandatory versioned code.
- **Evidence & Verification Emphasis:** Exact reproducibility, versioned code/data archive, canonical idealized test cases (Held-Suarez, baroclinic wave, Williamson tests), and clear computational cost profiling.
- **Artifact & Reproducibility Expectations:** Mandatory GMD Code & Data Availability policy (exact scripts, configs, hashes).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** EGU GMD format with mandatory Model Version in title/body and dedicated Code & Data Availability section.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Code not archived/reproducible or exact model equations incomplete
- **Risk:** Missing canonical verification benchmark tests
- **Risk:** Conservation or numerical stability undocumented

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `earth-space-sciences` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `GMD` standards (Exact reproducibility, versioned code/data archive, canonical idealized test cases (Held-Suarez, baroclinic wave, Williamson tests), and clear computational cost profiling.).
- [ ] Manuscript respects `GMD` length/structure conventions (25 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
