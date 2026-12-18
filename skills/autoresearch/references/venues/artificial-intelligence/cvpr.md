# Venue Style Guide: CVPR (IEEE/CVF Conference on Computer Vision and Pattern Recognition) (`CVPR`)

> **Venue ID:** `cvpr` | **Domain:** [Artificial Intelligence (人工智能)](../../domains/artificial-intelligence.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `CVPR` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `CVPR` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 8 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `artificial-intelligence` (Artificial Intelligence) |
| **Core Editorial Focus** | Computer vision, 3D reconstruction, multimodal perception, generative visual models, and embodied visual understanding. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Strong quantitative SOTA or clear efficiency/quality Pareto gain backed by crisp visual comparisons, detailed component ablations, and inference-cost reporting.
- **Evidence & Verification Emphasis:** Fair backbone/resolution/FLOPs matching, clean qualitative visual side-by-sides (including failure cases), and strong ablations isolating each architectural component.
- **Artifact & Reproducibility Expectations:** Exact backbone/resolution configs, evaluation scripts, and deterministic metric logs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 8-page two-column format; high-impact Page-1 visual teaser, concise Related Work, comprehensive benchmark & ablation tables, visual failure gallery.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Comparing stronger backbone/pretraining against weaker baseline backbones
- **Risk:** Cherry-picked qualitative visuals with no failure cases
- **Risk:** Missing FLOPs/FPS/memory overhead reporting

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `artificial-intelligence` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `CVPR`).
- [ ] Evidence balance matches `CVPR` standards (Fair backbone/resolution/FLOPs matching, clean qualitative visual side-by-sides (including failure cases), and strong ablations isolating each architectural component.).
- [ ] Manuscript respects `CVPR` length/structure conventions (8 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
