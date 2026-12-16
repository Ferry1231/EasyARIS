# Venue Mode Guide: ACM CCS (Computer and Communications Security) (`ACM CCS`)

> **Venue ID:** `ccs` | **Discipline:** [Cryptography & Security (密码学与安全)](../../disciplines/cryptography-security.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `cryptography-security` (Cryptography & Security) |
| **Core Editorial Focus** | Applied cryptography, privacy-enhancing technologies, systems/AI/blockchain/network security, and formal security verification. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Principled security/privacy construction or systematic study with explicit threat model, formal or rigorous empirical security evaluation, and practical performance.
- **Evidence & Verification Emphasis:** Concrete end-to-end latency/bandwidth costs, adaptive attacker stress-testing, formal security analysis, and clear comparison against deployed baselines.
- **Artifact & Reproducibility Expectations:** ACM CCS Open Science & Artifact Evaluation ready.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page ACM two-column format + Ethics & Open Science considerations; clean threat-model section, concrete cost/security trade-off tables.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing adaptive attack evaluation or concrete security parameters
- **Risk:** Unfair comparison against baselines under different security models
- **Risk:** Weak ethical/limitations reflection

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `cryptography-security` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `ACM CCS` standards (Concrete end-to-end latency/bandwidth costs, adaptive attacker stress-testing, formal security analysis, and clear comparison against deployed baselines.).
- [ ] Manuscript respects `ACM CCS` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.
