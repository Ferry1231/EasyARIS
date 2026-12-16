# Quickstart Prompts: Research Starting Points & Unlisted Domain Setup

**English** | [Chinese](quickstart_prompts_zh.md)

You never need to fill out a configuration form. Start with one natural sentence from whichever starting point you currently have — the router infers the research starting point (`entry_mode`), oversight mode, progression strategy, domain style guide, and target venue guide automatically, and auto-customizes unlisted domains or venues.

---

## 1. The Four Research Starting Points

| Domain (First-Level Discipline) | Direction (Sub-Field) | Topic (Concrete Problem) | Idea (Proposed Method / Proof) |
| :--- | :--- | :--- | :--- |
| Artificial Intelligence | Multimodal LLMs | Visual Hallucination | Cross-modal consistency gating for hallucination suppression |
| Artificial Intelligence | AI Agents | Continual Learning | Adaptive experience selection from historical interaction feedback |
| Mathematics | Combinatorics | Extremal Hypergraph Theory | Sparse SOS certificates improving Turan density upper bounds |
| Theoretical Physics | Quantum Information | Entanglement Measures | Computable upper and lower entanglement bounds for structured states |
| Computer Systems | LLM Inference Systems | KV Cache Management | Access-pattern-predictive dynamic KV cache scheduling |
| Operations Research | Optimal Transport | Multi-Marginal Martingale OT | Data-driven certified bounds via chained sparse SOS hierarchies |

---

## 2. Single-Sentence Prompt Examples (Try with `easyaris infer` or `ar_cli.py infer`)

### Level 1 — `domain-driven` (Broad First-Level Domain)
```text
Help me conduct research in artificial intelligence targeting NeurIPS.
```
- **Auto-inferred:** `entry_mode=domain-driven` · `mode=review-on-demand` · `progression_mode=adaptive` · `domain=artificial-intelligence` · `venue=neurips`
- **Agent behavior:** Uses the AI + NeurIPS style guides to explore high-value Directions and Topics, runs early baseline and feasibility checks, prunes weak directions, and converges onto the strongest surviving topic.

### Level 2 — `direction-driven` (Specific Sub-Field / Direction)
```text
Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI.
```
```text
Help me conduct research in the direction of multimodal large language models targeting CVPR.
```
- **Auto-inferred:** `entry_mode=direction-driven` · `mode=review-on-demand` · `progression_mode=adaptive`
- **Agent behavior:** Skips broad discipline brainstorming, maps 3–6 well-scoped open Topics within that Direction, evaluates early falsification and baseline evidence, and concentrates resources on the best Topic.

### Level 3 — `topic-driven` (Concrete Research Problem)
```text
Help me study KV cache scheduling in LLM inference systems targeting OSDI.
```
```text
Help me study visual hallucination in multimodal large language models targeting NeurIPS.
```
- **Auto-inferred:** `entry_mode=topic-driven` · `mode=review-on-demand` · `progression_mode=multi-candidate`
- **Agent behavior:** Formulates 2–4 competing Ideas (mechanisms, proofs, or algorithms) targeting that exact Topic and prunes weaker ideas strictly on early objective evidence.

### Level 4 — `idea-driven` (Concrete Proposed Method or Proof)
```text
I propose using cross-modal consistency gating to suppress visual hallucination targeting NeurIPS.
```
```text
I propose using sparse sum-of-squares certificates to improve extremal hypergraph Turan density bounds targeting JAMS.
```
- **Auto-inferred:** `entry_mode=idea-driven` · `mode=review-on-demand` · `progression_mode=focused`
- **Agent behavior:** Skips unrelated brainstorming — runs a targeted novelty and simple-baseline check directly on your idea, then moves straight into `SPECIFY -> RED_TEAM -> EXECUTE -> VERIFY`.

---

## 3. Automatic Setup for Unlisted Domains & Venues

If your field is outside the 24 built-in domains (or your journal/conference is outside the 97 built-in venues):

```text
Help me conduct research in precision agriculture on crop disease hyperspectral monitoring targeting Computers and Electronics in Agriculture.
```
```text
Help me conduct research in computational archaeology targeting Journal of Archaeological Science.
```
```text
Help me do research in robotics targeting CoRL.
```

- **`ar_cli.py infer`:** Marks `domain_in_catalog: false` and/or `venue_in_catalog: false` cleanly instead of misrouting into `artificial-intelligence`.
- **`ar_cli.py init --workspace ./my_ws --prompt "..."`:** Automatically creates tailored custom JSON specifications and `.md` style guides under `./my_ws/.autoresearch/custom_registry/` and wires them directly into `state.json["mode_guides"]`.

---

## 4. Controlling Oversight & Progression Naturally in One Sentence

- **Guided oversight (`guided`):** `"Guided mode: help me conduct research in quantum information within theoretical physics targeting PRL with step-by-step approval."`
- **Autonomous portfolio (`autonomous` + `portfolio`):** `"Autonomous portfolio: maintain multiple independent research projects in cryptography targeting CRYPTO."`
- **Inspect inference locally without creating files:**
  ```bash
  python3 skills/autoresearch/scripts/ar_cli.py infer \
    --prompt "Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture"
  ```
