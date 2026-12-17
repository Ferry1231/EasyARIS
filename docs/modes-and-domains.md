# Usage Modes, Research Starting Points & 24-Domain Style Catalog

**English** | [Chinese](zh/modes-and-domains.md)

EasyARIS separates **your research starting point** (`entry_mode`), **how closely you supervise** (`mode`), **how many candidate ideas run in parallel** (`progression_mode`), and **which discipline/venue style applies** (`domain_id` + `venue_id`) — while requiring **only one natural-language sentence** from the user.

> **Core Philosophy:** The **agent itself drives genuine scientific inquiry, ideation, proof construction, and execution**. The 24 Domain style guides and 97 Venue style guides (plus any automatically customized guides) calibrate each discipline's research conventions, verification checks, baseline standards, and writing structure — **never** the scope of literature search. Even when targeting a specific conference or journal (e.g., ICML, OSDI, PRL), literature retrieval always stays **venue-agnostic** (`literature_search_scope: "all_venues_and_preprints"`), covering all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the web unless you explicitly ask to restrict to a single venue.

---

## 1. One-Sentence Quickstart

Never fill out a multi-field configuration form. A single sentence at any starting point works immediately (using either concise `easyaris` / `./easyaris` or direct `python3 skills/autoresearch/scripts/ar_cli.py`):

```bash
# Preview auto-inferred modes without writing files
easyaris infer "Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI"

# Initialize workspace directly from one sentence (auto-customizes unlisted domains/venues, binds template & sets up <ws>/.venv)
easyaris start "Help me research KV cache compression targeting ICML using ./icml2026.zip template" -w ./my_research
```

### Zero-Friction LaTeX Templates & Tiered Auto-Environment Setup

- **Prompt-specified conference templates (`easyaris template`):** Mention a local `.zip`/folder/`.tex` path, a named class/venue (such as `IEEEtran`, `acmart`, `NeurIPS`, or `ICML`), or a template URL right inside your prompt. Local paths and locally installed TeX classes are wired into `manuscript/` automatically; missing venue styles scaffold an immediately compilable layout-matched starter (`single` or `two` column + venue page limit); remote template URLs always require one-time user confirmation (`--allow-network`).
- **Workspace `.venv` auto-setup (`easyaris env` / `ar_cli.py setup-env`):** Missing Python packages (`numpy`, `scipy`, `matplotlib`, `pytest`, domain solvers such as `sympy`/`cvxpy`/`z3-solver`, plus `pypdfium2` as a no-sudo 300 DPI fallback when `pdftoppm` is absent) are installed **automatically inside isolated `<workspace>/.venv`** without modifying global Python. Any system package manager command (`sudo`, `apt`, `brew`, `winget`, TeX Live/Tectonic) is never executed silently — EasyARIS presents the exact plan once for user approval or degrades gracefully.

---

## 2. Four Research Starting Points (`Domain -> Direction -> Topic -> Idea`)

| Domain (First-Level Discipline) | Direction (Sub-Field) | Topic (Concrete Problem) | Idea (Proposed Method / Proof) |
| :--- | :--- | :--- | :--- |
| Artificial Intelligence | Multimodal LLMs | Visual Hallucination | Cross-modal consistency gating for hallucination suppression |
| Artificial Intelligence | AI Agents | Continual Learning | Adaptive experience selection from historical interaction feedback |
| Mathematics | Combinatorics | Extremal Hypergraph Theory | Sparse SOS certificates improving Turan density upper bounds |
| Theoretical Physics | Quantum Information | Entanglement Measures | Computable upper and lower entanglement bounds for structured states |
| Computer Systems | LLM Inference Systems | KV Cache Management | Access-pattern-predictive dynamic KV cache scheduling |
| Operations Research | Optimal Transport | Multi-Marginal Martingale OT | Data-driven certified bounds via chained sparse SOS hierarchies |

### How Each Research Starting Point Adapts the Workflow

| Entry Mode | Research Starting Point | Initial Exploration & Selection Behavior | Default Progression |
| :--- | :--- | :--- | :--- |
| **`domain-driven`** | L1: Broad first-level domain | Explores promising **Directions** and **Topics** calibrated to the domain and venue; runs quick baseline and resource feasibility checks before narrowing. | `adaptive` |
| **`direction-driven`** | L2: Research sub-field / direction | Skips broad discipline exploration; maps 3–6 well-scoped open **Topics** and early **Ideas** inside that direction, auditing closest prior work. | `adaptive` |
| **`topic-driven`** | L3: Specific research problem | Formulates and tests 2–4 competing **Ideas** targeting that exact problem, pruning weaker approaches via early objective evidence. | `multi-candidate` |
| **`idea-driven`** | L4: Concrete proposed idea | Skips unrelated brainstorming; runs targeted novelty and simple-baseline checks directly on your idea, then moves straight to `SPECIFY -> RED_TEAM`. | `focused` |

---

## 3. Human Oversight Modes (`mode`)

| Oversight Mode | Human Interaction Pattern | Best For |
| :--- | :--- | :--- |
| **`guided`** | Writes `checkpoints/CP_*.md` and **pauses** for human approval after `SELECT`, before major pivots or pruning, and before `PACKAGE`. | High-stakes theory or papers where you actively steer every major decision. |
| **`review-on-demand`** *(default)* | Runs autonomously while emitting concise milestone summaries after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. | Everyday research: inspect or intervene whenever convenient. |
| **`autonomous`** | Runs end-to-end inside preset budgets (`max_rounds`, `max_wall_seconds`, `max_execution_runs`); stops only on budget exhaustion or external blockers. | Overnight unattended exploration inside strict automated verification checks. |

---

## 4. Idea Progression Strategies (`progression_mode`)

Managed deterministically via `ar_cli.py track` (`tracks/tracks.json`):

| Strategy | Working Style | CLI Lifecycle |
| :--- | :--- | :--- |
| **`focused`** | Locks 1 research branch (`TRK-001`) and investigates it in depth end-to-end. | `track add` (allows 1 active branch) |
| **`multi-candidate`** | Explores multiple candidate ideas concurrently and prunes weaker or refuted ones strictly on early objective evidence. | `track add` -> `track score` -> `track prune` |
| **`adaptive`** | Explores multiple candidates within a bounded budget, evaluates objectively, prunes weak candidates, then focuses all remaining resources on the strongest branch. | `track add` -> `track score` -> `track prune` -> `track focus` |
| **`portfolio`** | Maintains multiple independent research projects simultaneously under `tracks/<track-id>/` with isolated claim records, archived runs, and release bundles. | `track add` -> `track init-subproject` |

---

## 5. Automatic Setup for Unlisted Domains & Venues

If your prompt specifies a field outside the 24 built-in domains (e.g., *Precision Agriculture*, *Astrobiology*, *Computational Archaeology*, *Food Science*, *Aerospace Propulsion*) or a conference/journal outside the 97 built-in venues (e.g., *Computers and Electronics in Agriculture*, *AAAI*, *CoRL*):

1. **`ar_cli.py infer` detects it accurately:** Sets `domain_in_catalog: false` and/or `venue_in_catalog: false`, extracts the requested domain/venue name, selects an appropriate methodological paradigm (analytical-formal, engineering-systems, humanities-social, or natural-empirical), and outputs structured `detected_unlisted_domain` / `detected_unlisted_venue` proposals instead of falling back to `artificial-intelligence`.
2. **`ar_cli.py init --prompt "..."` generates tailored templates & guides automatically:** Creates JSON specifications and Markdown style guides inside `<workspace>/.autoresearch/custom_registry/` (without modifying the global skill installation), links their paths into `research.yaml` and `state.json["mode_guides"]`, and logs a `custom_mode_auto_created` event.
3. **Agent refinement during `INIT`:** Before moving from `INIT` to `SCOUT`, the agent reviews and enriches the generated `.md` guide with domain-specific baselines, evaluation metrics, verification checks, and real venue conventions (without fabricating citations).

### Manual Reusable Custom Registration

To register a reusable custom domain or venue globally (or in a shared `--custom-dir`), run:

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
