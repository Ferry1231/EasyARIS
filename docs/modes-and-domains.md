# Usage Modes, Four-Level Entry Hierarchy & 24-Domain Style Catalog

**English** | [Chinese](zh/modes-and-domains.md)

EasyARIS separates **how you start** (`entry_mode`), **how closely you supervise** (`mode`), **how many idea tracks run** (`progression_mode`), and **which discipline/venue style applies** (`domain_id` + `venue_id`) — while requiring **only one natural-language sentence** from the user.

> **Core Philosophy:** The **agent itself drives genuine scientific discovery, ideation, proof construction, and execution**. The 24 Domain style guides and 97 Venue style guides (plus any automatically customized guides) calibrate research style, verification gates, baseline standards, and manuscript rhythm.

---

## 1. Single-Sentence Zero-Friction Contract

Never fill out a multi-field configuration form. Any single sentence at any clarity level works immediately:

```bash
# Inspect auto-inferred modes without writing files
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI"

# Initialize workspace directly from one sentence (auto-customizes unlisted domains/venues)
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research \
  --prompt "Help me conduct research in artificial intelligence targeting NeurIPS"
```

---

## 2. Four-Level Entry Hierarchy (`Domain -> Direction -> Topic -> Idea`)

| Domain (First-Level Discipline) | Direction (Sub-Field) | Topic (Concrete Problem) | Idea (Proposed Method / Proof) |
| :--- | :--- | :--- | :--- |
| Artificial Intelligence | Multimodal LLMs | Visual Hallucination | Cross-modal consistency gating for hallucination suppression |
| Artificial Intelligence | AI Agents | Continual Learning | Adaptive experience selection from historical interaction feedback |
| Mathematics | Combinatorics | Extremal Hypergraph Theory | Sparse SOS certificates improving Turan density upper bounds |
| Theoretical Physics | Quantum Information | Entanglement Measures | Computable upper and lower entanglement bounds for structured states |
| Computer Systems | LLM Inference Systems | KV Cache Management | Access-pattern-predictive dynamic KV cache scheduling |
| Operations Research | Optimal Transport | Multi-Marginal Martingale OT | Data-driven certified bounds via chained sparse SOS hierarchies |

### How Each Entry Mode Adapts the Pipeline

| Entry Mode | Granularity | `SCOUT` & `SELECT` Behavior | Default Progression |
| :--- | :--- | :--- | :--- |
| **`domain-driven`** | L1: Broad first-level domain | Scouts promising **Directions** and **Topics** calibrated to the domain and venue; runs cheap baseline/resource triage before narrowing. | `adaptive` |
| **`direction-driven`** | L2: Research sub-field / direction | Skips broad discipline scouting; maps 3–6 sharp open **Topics** and early **Ideas** inside that direction, auditing closest prior art. | `adaptive` |
| **`topic-driven`** | L3: Specific research problem | Formulates and stress-tests 2–4 competing **Ideas** targeting that exact problem, pruning weaker approaches via early objective evidence. | `multi-candidate` |
| **`idea-driven`** | L4: Concrete proposed idea | Skips unrelated brainstorming; runs targeted novelty + trivial-baseline checks directly on your idea and fast-tracks to `SPECIFY -> RED_TEAM`. | `focused` |

---

## 3. Human Oversight Modes (`mode`)

| Oversight Mode | Human Interaction Pattern | Best For |
| :--- | :--- | :--- |
| **`guided`** | Writes `checkpoints/CP_*.md` and **pauses** for human sign-off after `SELECT`, before major pivots/pruning, and before `PACKAGE`. | High-stakes theory or papers where you actively steer direction. |
| **`review-on-demand`** *(default)* | Runs autonomously while emitting crisp milestone checkpoints after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. | Everyday research: inspect or intervene whenever convenient. |
| **`autonomous`** | Runs end-to-end inside hard budgets (`max_rounds`, `max_wall_seconds`, `max_execution_runs`); halts only on exhaustion or external blockers. | Overnight unattended exploration inside deterministic guardrails. |

---

## 4. Idea Progression Strategies (`progression_mode`)

Managed deterministically via `ar_cli.py track` (`tracks/tracks.json`):

| Strategy | Working Style | CLI Lifecycle |
| :--- | :--- | :--- |
| **`focused`** | Locks 1 idea track (`TRK-001`) and drills deep end-to-end. | `track add` (blocks > 1 active track) |
| **`multi-candidate`** | Explores multiple candidate ideas concurrently and prunes weaker/refuted ones strictly by objective early evidence. | `track add` -> `track score` -> `track prune` |
| **`adaptive`** | Explores multiple candidates with bounded budget, scores objectively, prunes weak candidates, then focuses 100% of remaining resources on the winner. | `track add` -> `track score` -> `track prune` -> `track focus` |
| **`portfolio`** | Maintains multiple independent research projects simultaneously under `tracks/<track-id>/` with isolated ledgers, seals, and release bundles. | `track add` -> `track init-subproject` |

---

## 5. Automatic Out-of-Catalog Domain & Venue Onboarding

If your prompt specifies a field outside the 24 built-in domains (e.g., *Precision Agriculture*, *Astrobiology*, *Computational Archaeology*, *Food Science*, *Aerospace Propulsion*) or a conference/journal outside the 97 built-in venues (e.g., *Computers and Electronics in Agriculture*, *AAAI*, *CoRL*):

1. **`ar_cli.py infer` detects it cleanly:** Sets `domain_in_catalog: false` and/or `venue_in_catalog: false`, extracts the requested domain/venue phrase, infers an appropriate starter methodological paradigm (analytical-formal, engineering-systems, humanities-social, or natural-empirical), and outputs structured `detected_unlisted_domain` / `detected_unlisted_venue` proposals instead of misrouting into `artificial-intelligence`.
2. **`ar_cli.py init --prompt "..."` auto-scaffolds complete templates & guides:** Automatically creates tailored JSON specs and complete Markdown style guides inside `<workspace>/.autoresearch/custom_registry/` (without mutating the global skill installation), wires their paths into `research.yaml` and `state.json["mode_guides"]`, and logs a `custom_mode_auto_created` event.
3. **Agent refinement during `INIT`:** Before leaving `INIT` for `SCOUT`, the agent reviews and enriches the auto-generated `.md` guide with domain-specific baselines, evaluation metrics, verification rigor, and real venue norms (without fabricating citations).

### Manual Reusable Custom Registration

To register a reusable custom domain or venue globally (or in a shared `--custom-dir`), use:

```bash
python3 skills/autoresearch/scripts/ar_cli.py catalog add-domain --from-json examples/custom_mode_example/custom_domain_spec.json
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue --from-json examples/custom_mode_example/custom_venue_spec.json
```

See [examples/custom_mode_example/README.md](../examples/custom_mode_example/README.md) for a complete walkthrough.

---

## 6. All 24 Built-In First-Level Domains & 97 Flagship Venues

| # | Domain ID | Domain | Flagship Conference / Journal Modes |
| :-: | :--- | :--- | :--- |
| 1 | `mathematics` | Mathematics | `annals-of-mathematics`, `jams`, `inventiones`, `advances-in-mathematics` |
| 2 | `physics` | Theoretical & Computational Physics | `prl`, `jhep`, `prd`, `jcp-physics` |
| 3 | `artificial-intelligence` | Artificial Intelligence | `neurips`, `icml`, `iclr`, `acl`, `cvpr` |
| 4 | `computer-systems` | Computer Systems & Networking | `osdi`, `sosp`, `sigcomm`, `nsdi` |
| 5 | `data-mining-databases` | Data Mining & Databases | `sigmod`, `vldb`, `kdd`, `icde` |
| 6 | `algorithms-learning-theory` | Algorithms & Learning Theory | `stoc`, `focs`, `soda`, `colt` |
| 7 | `operations-research` | Operations Research & Optimization | `operations-research`, `management-science`, `mathematical-programming`, `siam-jopt` |
| 8 | `statistics-causal-inference` | Statistics & Causal Inference | `annals-of-statistics`, `jasa`, `jrssb`, `biometrika` |
| 9 | `numerical-analysis` | Computational Math & Numerical Analysis | `siam-jnum`, `siam-sisc`, `math-comp`, `numerische-mathematik` |
| 10 | `information-theory-communications` | Information Theory & Communications | `ieee-tit`, `isit`, `ieee-jsac`, `ieee-tcom` |
| 11 | `control-theory` | Control Theory | `ieee-tac`, `automatica`, `siam-jco`, `cdc` |
| 12 | `pl-software-engineering` | PL & Software Engineering | `popl`, `pldi`, `icse`, `fse` |
| 13 | `formal-methods` | Formal Methods & Automated Reasoning | `cav`, `lics`, `itp`, `tacas` |
| 14 | `cryptography-security` | Cryptography & Security | `crypto`, `eurocrypt`, `ieee-sp`, `ccs` |
| 15 | `computational-economics` | Computational Economics & Game Theory | `acm-ec`, `econometrica`, `games-econ-behavior`, `wine` |
| 16 | `computational-finance` | Computational Finance | `mathematical-finance`, `finance-and-stochastics`, `siam-jfm`, `journal-of-finance` |
| 17 | `computer-graphics` | Computer Graphics | `siggraph`, `tog`, `eurographics`, `ieee-tvcg` |
| 18 | `chemistry-materials` | Computational Chemistry & Materials | `jctc`, `jcp-chem`, `npj-computational-materials`, `jacs` |
| 19 | `computational-biology-medicine` | Computational Biology & Medicine | `nature-methods`, `nature-medicine`, `ismb-bioinformatics`, `recomb` |
| 20 | `computational-neuroscience` | Computational Neuroscience | `nature-neuroscience`, `plos-comp-bio`, `journal-of-neuroscience`, `neural-computation` |
| 21 | `eda-architecture` | EDA & Computer Architecture | `isca`, `micro`, `asplos`, `dac` |
| 22 | `robotics-engineering` | Robotics & Engineering Simulation | `rss`, `icra`, `ijrr`, `ieee-tro` |
| 23 | `earth-space-sciences` | Computational Earth & Space Sciences | `james`, `grl`, `apj`, `gmd` |
| 24 | `computational-social-science` | Computational Social Science & Humanities | `pnas`, `nature-human-behaviour`, `icwsm`, `cscw` |
