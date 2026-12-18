# AI Assistance & Scientific Integrity Disclosure

This project was developed using the **autoresearch-skill** workflow with explicit separation between AI-assisted ideation/drafting and deterministic local verification.

## Scope of AI Involvement
- **Software / Model(s) Used:** `<fill exact AI software and model version>`
- **Oversight Mode:** `<guided | review-on-demand | autonomous>`
- **AI-Assisted Activities:** Literature triage, theorem proof drafting, experiment script implementation, blind critical review passes, figure layout refinement, and modular manuscript editing.

## Deterministic & Human Verification Safeguards
1. **No Fabricated Citations or Numbers:** Every bibliography entry was logged in `literature/ledger.jsonl` with its verification status; all numeric tables and plots were generated from recorded local runs (`runs/*/run_manifest.json`).
2. **Hard Verification Gates:** No simulated review score was used to waive proof checking, baseline fairness, or run completeness checks.
3. **Negative Results Preserved:** Any failed hypothesis or scope narrowing is explicitly recorded in `decisions/` and `limitations.md`.
4. **Submission Responsibility:** No automated submission to conferences, journals, or preprint servers was performed. The human author(s) assume full responsibility for reviewing and approving all claims before any external dissemination.
