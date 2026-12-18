# Usage Modes, Research Starting Points & 24-Domain Style Catalog

`autoresearch-skill` organizes every research session along **three independent operational dimensions** plus **24 first-level Domain style guides × 97 flagship Venue guides** — with **automatic setup for unlisted custom domains and venues** — while requiring **only a single natural-language sentence** from the user.

> **Core Design Principle:** The **agent itself drives scientific inquiry, topic ideation, hypothesis formulation, and technical execution**. The 24 Domain guides and 97 Venue guides (and any auto-customized guides) exist specifically to calibrate **research style, progression discipline, baseline/verification rigor, and manuscript conventions** — **they NEVER restrict literature search**. Regardless of target conference or journal, literature retrieval and novelty/baseline comparisons MUST span all relevant conferences, journals, monographs, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the web.

---

## 1. One-Sentence Entry

**NEVER force the user to fill out a multi-field configuration form.** A single sentence at any starting point is sufficient:
- *"Help me conduct research in artificial intelligence targeting NeurIPS."*
- *"Help me work in the LLM inference systems direction of computer systems targeting OSDI."*
- *"Help me study extremal hypergraph theory targeting Advances in Mathematics."*
- *"Use chained sparse sum-of-squares certificates for data-driven certified bounds in multi-marginal martingale optimal transport targeting Mathematical Programming."*

Run deterministic inference or direct initialization:
```bash
python3 <skill_dir>/scripts/ar_cli.py infer --prompt "<user sentence>"
python3 <skill_dir>/scripts/ar_cli.py init --workspace ./research_workspace --prompt "<user sentence>"
```

---

## 2. Dimension 1: Research Starting Point (`entry_mode`)

Research requests naturally start at one of **4 research starting points (`Domain -> Direction -> Topic -> Idea`)**:

| Domain (First-Level Discipline) | Direction (Research Sub-Field) | Topic (Concrete Research Problem) | Idea (Proposed Method / Proof) |
| :--- | :--- | :--- | :--- |
| Artificial Intelligence | Multimodal LLMs | Visual Hallucination | Cross-modal consistency gating for hallucination suppression |
| Artificial Intelligence | AI Agents | Continual Learning | Adaptive experience selection from historical interaction feedback |
| Mathematics | Combinatorics | Extremal Hypergraph Theory | Sparse SOS certificates improving Turan density upper bounds |
| Theoretical Physics | Quantum Information | Entanglement Measures | Computable upper and lower entanglement bounds for structured states |
| Computer Systems | LLM Inference Systems | KV Cache Management | Access-pattern-predictive dynamic KV cache scheduling |
| Operations Research | Optimal Transport | Multi-Marginal Martingale OT | Data-driven certified bounds via chained sparse SOS hierarchies |

| Entry Mode | Research Starting Point | How `SCOUT` & `SELECT` Adapt | Auto-Paired Progression |
| :--- | :--- | :--- | :--- |
| **`domain-driven`** | L1: Broad first-level domain | Explore promising **Directions** & **Topics** across the domain (searching literature across all venues & preprints; calibrating rigor/style to target venue); run simple-baseline & resource-fit checks. | `adaptive` |
| **`direction-driven`** | L2: Research sub-field / direction | Skip broad discipline exploration; map 3–6 well-scoped open **Topics** & early **Ideas** inside that exact direction, checking closest prior art across all venues/preprints & strong baselines. | `adaptive` |
| **`topic-driven`** | L3: Specific research problem | Focus directly on formulating & testing 2–4 competing **Ideas** (mechanisms/proofs/algorithms) that solve the exact stated topic. | `multi-candidate` |
| **`idea-driven`** | L4: Concrete proposed idea | Do **not** brainstorm unrelated topics. Run a targeted novelty check across all venues/preprints, closest prior-theorem comparison, and simple-baseline check directly on the user's idea, then move straight to `SPECIFY` -> `RED_TEAM`. | `focused` |

---

## 3. Axis 2: Human Oversight Mode (`mode`)

| Oversight Mode | Milestone Behavior | Stops / Pauses |
| :--- | :--- | :--- |
| **`guided`** | Writes `checkpoints/CP_*.md` and **pauses** for human approval at key junctions. | Pauses after `SELECT` (topic/track lock), before major scope pivots or portfolio pruning, and before `PACKAGE`. |
| **`review-on-demand`** *(default)* | Runs autonomously while writing clean `checkpoints/CP_*.md` after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. | Continues smoothly; human inspects, steers, or pauses anytime. |
| **`autonomous`** | Executes end-to-end inside strict `max_rounds`, `max_wall_seconds`, and `max_execution_runs` budgets. | Stops only on budget exhaustion (`incomplete_budget_stop`), missing permissions, or irreplaceable external blockers. |

---

## 4. Axis 3: Idea Progression Strategy (`progression_mode`)

Managed deterministically by `scripts/track_manager.py` (`ar_cli.py track ...`) via `tracks/tracks.json`:

| Strategy | Working Mechanism | CLI Lifecycle (`ar_cli.py track ...`) | Best For |
| :--- | :--- | :--- | :--- |
| **`focused`** | Lock **1** idea track (`TRK-001`) and drill deep end-to-end. | `track add` (auto-promotes single track; blocks > 1 active track). | `idea-driven` runs or tight compute budgets. |
| **`multi-candidate`** | Explore **multiple** candidate ideas concurrently, run cheap early falsification probes, and **prune weaker/refuted directions** strictly by early objective evidence. | `track add` (multiple) -> early probes -> `track score` -> `track prune --reason ...`. | `topic-driven` problems with several competing technical approaches. |
| **`adaptive`** | **Explore** multiple candidates early with bounded budget, score objectively (`verifiability`, `baseline_beat`, `novelty`, `resource_fit`, `falsification_status`), prune weak tracks, then call `track focus` to concentrate 100% of remaining resources on the strongest surviving direction. | `track add` -> `track score` -> `track prune` -> `track focus --id TRK-00X`. | `domain-driven` and `direction-driven` discovery balancing breadth and depth. |
| **`portfolio`** | Maintain **multiple independent research projects** simultaneously under `tracks/<track-id>/`, each with isolated `state.json`, `claims/ledger.jsonl`, recorded `runs/`, and `release/` bundles. | `track add` -> `track init-subproject --id TRK-001` (and `TRK-002`, ...). | Parallel multi-paper agendas or overnight independent explorations. |

**Integrity Rule:** Never prune or promote tracks using simulated reviewer scores (`"Oral"`, `"9/10"`). Pruned and parked tracks are preserved transparently in `tracks/tracks.json` and `release/limitations.md`.

---

## 5. 24 First-Level Domains (Style Guides) & 97 Venue Modes

Every built-in domain lives in `registry/domains.json` with a dedicated style guide in `references/domains/<domain-id>.md`, and every built-in conference/journal lives in `registry/venues.json` with a dedicated guide in `references/venues/<domain-id>/<venue-id>.md`.

| # | Domain ID | First-Level Domain | Built-In Venue Options |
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

Always load **ONLY** the 1 active domain style guide and 1 active venue style guide listed in `state.json["mode_guides"]`.

---

## 6. Automatic Out-of-Catalog Detection & User-Defined Custom Modes

### A. Automatic Detection & Scaffolding (`init --prompt "..."`)
When a user's prompt specifies a domain not among the 24 built-in (or registered custom) domains — or a target conference/journal not among the 97 built-in venues:
1. `ar_cli.py infer --prompt "..."` sets `domain_in_catalog: false` and/or `venue_in_catalog: false` and returns structured `detected_unlisted_domain` / `detected_unlisted_venue` proposals instead of silently falling back to `artificial-intelligence`.
2. `ar_cli.py init --workspace <ws> --prompt "..."` (or `infer --auto-create-custom`) automatically writes a tailored custom domain/venue JSON entry and complete Markdown style guide into `<ws>/.autoresearch/custom_registry/` (or `--custom-dir`), recording `custom_registry_dir` and `mode_guides` in both `research.yaml` and `state.json`.
3. During `INIT` (before `SCOUT`), the agent inspects the auto-scaffolded guide(s), refines domain-specific baselines, evaluation metrics, verification gates, and genuine venue conventions, and notifies the user cleanly.

### B. Explicit Reusable Registration (`catalog add-domain` / `add-venue`)
Promote any custom field or target journal/conference into a reusable mode manually:

```bash
# Add a custom domain (via flags or --from-json assets/templates/custom_domain_spec.json)
python3 <skill_dir>/scripts/ar_cli.py catalog add-domain \
  --from-json <skill_dir>/assets/templates/custom_domain_spec.json

# Add a custom conference or journal under any built-in or custom domain
python3 <skill_dir>/scripts/ar_cli.py catalog add-venue \
  --from-json <skill_dir>/assets/templates/custom_venue_spec.json

# Inspect or cleanly remove custom entries
python3 <skill_dir>/scripts/ar_cli.py catalog show --domain quantum-information-engineering --venue prx-quantum
python3 <skill_dir>/scripts/ar_cli.py catalog remove-custom --venue prx-quantum
```

Pass `--custom-dir <path>` to store custom modes inside a project workspace without mutating the global skill directory.
