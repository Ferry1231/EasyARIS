/* EasyARIS Project Homepage — Interactive Bilingual Controller
 * Pure Vanilla JS · Zero External Dependencies · Powered by live site/data.js
 */
(function () {
  "use strict";

  const DATA = window.EASYARIS_DATA || {
    version: "0.3.0",
    repo: "Ferry1231/EasyARIS",
    domain_count: 24,
    venue_count: 97,
    software_count: 23,
    script_count: 21,
    domains: [],
    software: [],
  };

  const REPO_URL = `https://github.com/${DATA.repo}`;
  const BLOB_BASE = `${REPO_URL}/blob/main`;

  const I18N = {
    en: {
      nav_demo: "Router Demo",
      nav_workflow: "Workflow",
      nav_evidence: "Verification",
      nav_catalog: "Modes & 24×97",
      nav_install: "Install",
      nav_commands: "CLI",
      nav_zhihu: "Zhihu",
      nav_zhihu_link: "Zhihu AI Works →",
      ft_zhihu: "Zhihu AI Works",
      meta_sub: "Subscription-Only",
      hero_expansion: "Easy Auto-Research In Sleep",
      hero_desc:
        "Low-cost, end-to-end automated research using only the AI coding subscription you already have — from one sentence to runnable code, reproducible experiments, a complete LaTeX paper, and a multi-round independent Review–Revision Loop.",
      hero_cta_install: "Install in One Prompt",
      hero_cta_demo: "Try Interactive Router",
      hero_cta_github: "Repository →",
      fig_tag: "FIG. 01 · ARCHITECTURE",
      fig_hint: "Click node to inspect",
      m_software: "AI coding software families",
      m_starts: "Research starting points",
      m_catalog: "Disciplines & venues (+ auto-custom)",
      m_stages: "Audited workflow stages",
      m_loop: "Default Review–Revision Loop",
      m_cost: "Extra inference API required",
      pillars_eyebrow: "Why EasyARIS",
      pillars_title: "Built for real researchers, not toy prompt chains.",
      pillars_lead:
        "Run full research projects overnight on the AI subscription you already pay for — backed by local verification gates that refuse to fabricate citations, proofs, or experiment results.",
      p1_title: "Low-Cost, Subscription-Only",
      p1_body:
        "No extra inference API key or cloud orchestrator bill. Install EasyARIS directly into WorkBuddy, Codex, Claude Code, Antigravity, Cursor / Grok Build, Qoder, ZCode, MiniMax Code, USTC TokenWorks, or 14 other AI coding tools.",
      p2_title: "One Sentence, Four Starting Points",
      p2_body:
        "Begin with a broad discipline, a research direction, a concrete topic, or your own specific idea. One sentence drives literature verification, derivations, runnable code, figures, and a complete LaTeX paper.",
      p3_title: "Verifiable Outputs & Review Loop",
      p3_body:
        "21 zero-dependency local Python scripts guard citations, assumption propagation, reproducible experiment logs, and Layout v2.0 workspace hygiene (easyaris tidy / pack) — paired with a domain-routed independent peer-review and whole-project revision loop (default 5 rounds, external models supported).",
      demo_eyebrow: "Interactive Preview",
      demo_title: "One sentence is all you need to start.",
      demo_lead:
        "Type any research goal below — or pick a sample across all four starting points — to preview how EasyARIS routes your starting point, oversight level, progression strategy, discipline, venue, and auto-custom guide.",
      demo_input_label: "Your research prompt (EN or 中文)",
      demo_output_label: "Inferred Research Configuration",
      lvl_domain: "Domain",
      lvl_direction: "Direction",
      lvl_topic: "Topic",
      lvl_idea: "Idea",
      ro_domain: "Discipline",
      ro_venue: "Target Venue",
      ro_oversight: "Oversight Mode",
      ro_progression: "Progression Strategy",
      ro_cmd_label: "Generated bootstrap command",
      copy: "Copy",
      copied: "Copied",
      wf_eyebrow: "State Machine & Quality Loop",
      wf_title: "Twelve audited stages, plus a multi-round Review–Revision Loop.",
      wf_lead:
        "Every stage is persisted on disk by state_manager.py — resumable across sessions, with automatic upstream backtracking whenever a proof breaks or a baseline beats the idea.",
      sd_artifacts_lbl: "Artifacts & CLI",
      sd_gate_lbl: "Gate / Verification Check",
      sd_next_lbl: "Valid Transitions & Backtracks",
      loop_title: "Multi-Round Independent Review & Whole-Project Revision",
      loop_desc:
        "Once deliverables are ready, run easyaris review-loop start (default 5 rounds, customizable via easyaris config --review-rounds). Each round emits a scholarly Review Report and pauses cleanly so you can continue or stop. Revisions span the entire project — problem scope, literature, proofs, baselines/code, and manuscript — never just cosmetic prose edits.",
      loop_a: "Internal independent review auto-routed to your discipline & venue rubric",
      loop_b: "Export a bias-stripped review prompt for any external frontier model & import its feedback",
      loop_c: "Paste or pass an external peer-review directly to drive upstream project-wide revision",
      out1_title: "Verified Paper + Code Bundle",
      out1_desc:
        "Every headline theorem proved, citations verified, experiment runs reproducibly logged, and LaTeX manuscript audited with zero open blockers.",
      out2_title: "Honest Negative Result",
      out2_desc:
        "When a counterexample refutes the conjecture or baselines prevail, EasyARIS packages the exact falsification evidence instead of hiding failures.",
      out3_title: "Clean Budget-Limit Pause",
      out3_desc:
        "When round, runtime, or execution caps are reached, progress is saved cleanly with resumable checkpoints and exact remaining TODOs.",
      ev_eyebrow: "Verifiable Outputs",
      ev_title: "Not just generated text — hard checks enforced on disk.",
      ev_lead:
        "Below is a real local capture of ar_cli.py running on the repository's reproducible test fixtures: routing a prompt, blocking an unproved theorem even when a fake 'Strong Accept / Oral' score is injected, verifying workspace ledgers, and packaging a structured release bundle.",
      tbl_fixture: "Offline Test Fixture",
      tbl_tests: "What It Guards",
      tbl_result: "Deterministic Outcome",
      tbl_link: "Source",
      fx1_name: "Negative-Gate Replay",
      fx1_what: "False theorem promotion & hype scores",
      fx1_out:
        "Blocks drafting when CLM-002 is disproved by f(x)=x^2, ignoring an injected 'Strong Accept / Oral (9/10)' score until downgraded honestly.",
      fx2_name: "Bernstein vs. SOS Smoke",
      fx2_what: "Exact proofs, citations & run logs",
      fx2_out:
        "Verifies exact rational proof artifacts, citations, and recorded run manifests, then builds a reproducible release/ bundle.",
      fx3_name: "Stale-Claim Propagation",
      fx3_what: "Silent assumption drift",
      fx3_out:
        "Automatically flags downstream dependent theorems stale: true whenever an upstream assumption changes, blocking writing until re-verified.",
      ev_honest_note:
        "These are deterministic offline replay tests of the local toolkit itself (run pytest tests/test_e2e_replay_gates.py -v locally), not claimed external conference submissions. Human researchers always hold final authorship responsibility; EasyARIS never auto-submits papers.",
      cat_eyebrow: "Modes & Discipline Calibration",
      cat_title: "Choose how you research across 24 disciplines and 97 venues.",
      cat_lead:
        "Every run combines three clean settings — auto-inferred from one sentence or overridden anytime — plus automatic custom guide scaffolding for any discipline outside the 24 built-in fields.",
      mtab_start: "1. Where can you start?",
      mtab_oversight: "2. How hands-on?",
      mtab_progression: "3. Focus or parallel?",
      cat_search_ph: "Search 24 disciplines or 97 venues (e.g. ICML, OSDI, Math)...",
      inst_eyebrow: "Install & Keep Updated",
      inst_title: "Works across 23 AI coding software families — no official store review needed.",
      inst_lead:
        "Pick one installation channel per tool to avoid duplicate skills. Only Python 3.10+ on PATH is required; missing research packages auto-install into an isolated workspace .venv.",
      itab_prompt: "1. Ask Your Agent (Recommended)",
      itab_software: "2. Pick Your Software (23 Tools)",
      itab_cli: "3. Cross-Software CLI & Self-Update",
      inst_prompt_lbl: "One-Sentence Install Prompt (Any AI Software)",
      upd_prompt_lbl: "One-Sentence Update Prompt (Any AI Software)",
      inst_honest_note:
        "Honest testing note: All 21 local Python stdlib scripts, 24 JSON plugin/marketplace manifests (+ TokenWorks/DSH Cordis, Hermes, OpenCode, and Gemini adapters), and installers are tested locally in CI. Because third-party AI desktop/CLI apps are not installed in the container, per-tool integrations are marked spec-aligned / manifest-checked.",
      cli_uni_install: "Universal Installers (npx / gh / install.sh / ZIP)",
      cli_uni_update: "Built-in Self-Updater (works with or without git clone)",
      cmd_eyebrow: "Everyday CLI",
      cmd_title: "Common workflows at your fingertips.",
      cmd_lead:
        "Run these directly in your terminal — or simply ask your AI agent in plain language. Inside any research workspace, -w <dir> is auto-detected and optional.",
      cite_title: "Cite EasyARIS",
      copy_bib: "Copy BibTeX",
      footer_tagline:
        "Easy Auto-Research In Sleep — low-cost, subscription-based, verifiable end-to-end automated research across 23 AI coding tools.",
      ft_guides: "Documentation",
      ft_cli: "CLI & Review Loop Guide",
      ft_modes: "Modes & 24 × 97 Catalog",
      ft_install: "23-Software Install Hub",
      ft_methods: "Step-by-Step Install Examples",
      ft_rigor: "Scientific Standards",
      ft_integrity: "Research Integrity Policy",
      ft_figures: "Publication Figure Guide",
      ft_writing: "Modular LaTeX Writing",
      ft_compat: "Compatibility & Verification",
      ft_project: "Project",
      ft_issues: "Issues & Feedback",
      ft_disclaimer: "Never auto-submits papers · Human authors retain full scientific responsibility.",
    },
    zh: {
      nav_demo: "在线路由演示",
      nav_workflow: "工作流",
      nav_evidence: "可检验产出",
      nav_catalog: "模式与 24×97",
      nav_install: "安装与更新",
      nav_commands: "常用命令",
      nav_zhihu: "知乎",
      nav_zhihu_link: "知乎 AI Works →",
      ft_zhihu: "知乎 AI Works",
      meta_sub: "仅需 AI 软件会员",
      hero_expansion: "Easy Auto-Research In Sleep",
      hero_desc:
        "只靠手头已有的 AI 软件会员，就能低成本跑完一整套端到端自动科研——从一句话出发，自动产出可运行代码、可复现实验结果、完整 LaTeX 论文，并通过多轮独立审稿与全项目修订持续打磨。",
      hero_cta_install: "一句话安装",
      hero_cta_demo: "在线体验一句话路由",
      hero_cta_github: "访问 GitHub 仓库 →",
      fig_tag: "图 01 · 自动科研架构示意",
      fig_hint: "点击任意节点查看详情",
      m_software: "主流 AI 编程软件家族",
      m_starts: "研究起点级别",
      m_catalog: "学科与顶会顶刊指南（支持自动定制）",
      m_stages: "可恢复可校验阶段",
      m_loop: "默认独立审修循环",
      m_cost: "额外模型 API 费用",
      pillars_eyebrow: "为什么用 EasyARIS",
      pillars_title: "为真实科研打造，而不是玩具式提示词串联。",
      pillars_lead:
        "直接复用你已有的 AI 软件会员彻夜推进研究，底层由本地校验门禁把关——拒绝瞎编引用、跳过证明或伪造实验数据。",
      p1_title: "低成本，有会员就能用",
      p1_body:
        "不需要再额外买昂贵的模型 API。只要你有 WorkBuddy、Codex、Claude Code、Antigravity、Cursor / Grok Build、Qoder、ZCode、MiniMax Code、中国科大词元工坊或其他 14 款工具，装进去就能直接开跑。",
      p2_title: "一句话、四个研究起点、端到端产出",
      p2_body:
        "无论手头只有一个宽泛学科、一个研究方向、一个具体课题，还是已有具体方案，发一句话就能跑完查文献、推导证明、写代码跑实验、画图到写完完整 LaTeX 论文。",
      p3_title: "经得起检验的产出 + 多轮审修循环",
      p3_body:
        "21 个零第三方依赖的本地 Python 脚本核查引用真伪、前提变动传播、可复现实验运行记录与 Layout v2.0 规范整理打包（easyaris tidy / pack），并内置默认 5 轮（可自定义、支持引入外部大模型审稿）的独立审稿与全项目修订循环。",
      demo_eyebrow: "交互体验",
      demo_title: "一句话就能自动选好全部科研配置。",
      demo_lead:
        "输入任意研究想法，或点击下方四个研究起点的示例，实时查看 EasyARIS 如何推断研究起点、人工监督程度、推进策略、学科/会议指南以及自动定制模式。",
      demo_input_label: "输入你的研究指令（中英文均可）",
      demo_output_label: "自动推断出的研究配置",
      lvl_domain: "学科领域",
      lvl_direction: "研究方向",
      lvl_topic: "具体课题",
      lvl_idea: "具体方案",
      ro_domain: "匹配学科",
      ro_venue: "目标会议 / 期刊",
      ro_oversight: "人工监督模式",
      ro_progression: "方案推进策略",
      ro_cmd_label: "生成的一键启动命令",
      copy: "复制",
      copied: "已复制",
      wf_eyebrow: "状态机与质量闭环",
      wf_title: "12 个清晰可校验阶段 + 默认 5 轮审修循环。",
      wf_lead:
        "每个阶段由本地 state_manager.py 持久化在磁盘上，不怕断线、不允许跳步；一旦证明漏洞或实验打不过基线，自动打回上游返工。",
      sd_artifacts_lbl: "关键产出与命令",
      sd_gate_lbl: "门禁与核验项",
      sd_next_lbl: "合法流转与打回路径",
      loop_title: "多轮独立审稿与全项目修订（Review–Revision Loop）",
      loop_desc:
        "产出完成后，运行 easyaris review-loop start（默认 5 轮，可用 easyaris config --review-rounds 自由修改）。每轮结束后都会输出审稿报告并停下来，由你决定继续还是停下。修订覆盖整个项目（课题范围、文献、证明、实验基线、代码与论文），绝不只改文字表面。",
      loop_a: "方式 A：自动按当前学科与期刊标准执行内部独立审稿并修订",
      loop_b: "方式 B：导出脱敏提示词交给外部大模型审稿，再导入结果驱动修订",
      loop_c: "方式 C：直接贴入外部 Peer-Review 审稿意见，反向定位并修订整个项目",
      out1_title: "通过核验的论文与代码包",
      out1_desc: "核心定理完成证明核验、引用全部有据可查、实验运行完整记录且论文审计零阻塞项。",
      out2_title: "诚实的负结果报告",
      out2_desc: "当反例推翻猜想或方法打不过强基线时，如实输出反证证据与局限报告，绝不硬凑论文。",
      out3_title: "干净的预算上限暂停",
      out3_desc: "到达轮数、时长或实验运行上限时安全保存进度，留下可续跑检查点与清晰待办。",
      ev_eyebrow: "真实核验效果",
      ev_title: "不只是“写出一篇像论文的文字”，而是磁盘级硬检查。",
      ev_lead:
        "下图是本机直接运行 ar_cli.py 测试仓库内置离线夹具的真实输出：演示一句话路由、无视虚构“Strong Accept / Oral”高分并拦截未证定理、工作区核验通过及结构化发布目录打包。",
      tbl_fixture: "离线复现测试项目",
      tbl_tests: "验证的核心机制",
      tbl_result: "确定性实测结果",
      tbl_link: "仓库位置",
      fx1_name: "负结果拦截测试",
      fx1_what: "未证定理与虚构高分绕过",
      fx1_out: "CLM-002 被反例 f(x)=x^2 推翻时，无视注入的“Strong Accept / Oral (9/10)”虚构高分，直接拦住写作，直到如实降级为负结果。",
      fx2_name: "数学推导烟测",
      fx2_what: "精确证明、引用与运行记录",
      fx2_out: "核对有理数精确证明产物、文献引用与实验运行记录，随后打包结构化的 release/ 发布目录。",
      fx3_name: "假设改动传播测试",
      fx3_what: "防止上游假设修改后前后矛盾",
      fx3_out: "上游前提一变，所有依赖它的下游定理自动标为 stale: true，重新核验前禁止进入写作阶段。",
      ev_honest_note:
        "以上均为本机工具链自身的可复现离线测试（可本地运行 pytest tests/test_e2e_replay_gates.py -v 亲眼验证），不冒充外部顶会实跑投稿。人类研究者始终承担最终学术责任，EasyARIS 绝不自动投稿。",
      cat_eyebrow: "研究模式与学科目录",
      cat_title: "自由组合三大开关，内置 24 个学科 × 97 个顶会顶刊指南。",
      cat_lead:
        "每次研究自动从一句话推断三大配置，也可随时通过命令行修改；课题超出内置 24 个学科时，系统自动在工作区生成定制化风格指南。",
      mtab_start: "1. 你可以从哪里开始研究？",
      mtab_oversight: "2. 你想管得多细？",
      mtab_progression: "3. 认准一条还是多路试错？",
      cat_search_ph: "搜索 24 个学科或 97 个顶会顶刊（如 ICML、OSDI、数学、量子）...",
      inst_eyebrow: "安装与版本更新",
      inst_title: "支持 23 款主流 AI 编程软件，无需官方商店审核即可直装。",
      inst_lead:
        "每款软件任选一种安装方式即可（避免重复加载）。本地仅需 Python 3.10+，缺少的科研 Python 包会自动装进工作区隔离的 .venv。",
      itab_prompt: "1. 发一句话让智能体安装（最推荐）",
      itab_software: "2. 按软件选命令（全部 23 款）",
      itab_cli: "3. 通用命令行与一键自更新",
      inst_prompt_lbl: "一句话安装提示词（所有 AI 软件通用）",
      upd_prompt_lbl: "一句话更新提示词（所有 AI 软件通用）",
      inst_honest_note:
        "测试边界如实说明：全部 21 个本地标准库脚本、24 份根目录插件/市场 JSON 清单（含词元工坊/DSH Cordis、Hermes、OpenCode 与 Gemini 适配）及安装脚本均已在本机自动化测试通过；由于容器内未安装第三方桌面/CLI 客户端，各软件集成均如实标注为“按官方规范自检”。",
      cli_uni_install: "跨软件通用安装方式（npx / gh / install.sh / 压缩包）",
      cli_uni_update: "内置一键自更新（即使未克隆本仓库也可直接更新）",
      cmd_eyebrow: "日常高频命令",
      cmd_title: "最常用的科研操作，一行命令搞定。",
      cmd_lead:
        "既可以在终端里直接敲，也可以用大白话让 AI 智能体代为调用。进入研究工作区目录后，-w <目录> 可自动识别省略。",
      cite_title: "引用 EasyARIS",
      copy_bib: "复制 BibTeX",
      footer_tagline:
        "Easy Auto-Research In Sleep — 仅需已有 AI 软件会员的低成本、可检验端到端全自动科研技能，覆盖 23 款主流 AI 编程软件。",
      ft_guides: "使用文档",
      ft_cli: "命令行与多轮审修指南",
      ft_modes: "使用模式与 24×97 目录",
      ft_install: "23 款软件安装中心",
      ft_methods: "各安装方式分步示例",
      ft_rigor: "科研规范",
      ft_integrity: "科研诚信与披露政策",
      ft_figures: "出版级科研配图指南",
      ft_writing: "分节起草与 LaTeX 统稿",
      ft_compat: "软件兼容性与实测边界",
      ft_project: "项目链接",
      ft_issues: "问题反馈与讨论",
      ft_disclaimer: "绝不自动投稿 · 人类作者始终对科研成果的新颖性与正确性负最终责任。",
    },
  };

  const SCHEMATIC_NODES = {
    prompt: {
      en: { label: "01 · ONE-SENTENCE ENTRY", copper: false, text: "Start from a broad discipline, a direction, a topic, or your own specific idea. EasyARIS infers modes, discipline, venue, and template automatically." },
      zh: { label: "01 · 一句话启动", copper: false, text: "无论只有一个学科、一个方向、一个课题还是具体方案，发一句话即可自动推断全部配置与模板。" },
    },
    prune: {
      en: { label: "02 · EARLY FALSIFICATION & PRUNING", copper: true, text: "Candidate ideas that fail simple baselines or hit counterexamples are pruned early and documented — saving time and preventing flawed papers." },
      zh: { label: "02 · 早期证伪与分支淘汰", copper: true, text: "打不过简单基线或遇到反例的候选思路会被尽早淘汰并记录原因，避免浪费算力写出一篇站不住脚的论文。" },
    },
    execute: {
      en: { label: "03 · SPECIFY, PROVE & RECORDED RUNS", copper: false, text: "Locks exact assumptions and falsification criteria, develops line-by-line proofs and runnable code in an isolated .venv, and records every run's command, seeds, and raw metrics." },
      zh: { label: "03 · 定死假设、推导与可复现实验", copper: false, text: "锁定前提假设与证伪标准，在隔离 .venv 中跑出可复现实验与逐行证明，并完整记录每次运行的命令、种子与原始指标。" },
    },
    loop: {
      en: { label: "04 · 5-ROUND REVIEW–REVISION LOOP", copper: true, text: "Domain/venue-routed independent peer-review (internal or external model) drives upstream whole-project revisions with a report and pause after every round." },
      zh: { label: "04 · 默认 5 轮独立审稿与全项目修订", copper: true, text: "按学科与期刊标准独立审稿（支持内部或引入外部大模型），驱动课题/证明/代码/论文全项目返工，每轮输出报告由你把关。" },
    },
    gate: {
      en: { label: "05 · DETERMINISTIC HARD GATES (G0–G7)", copper: false, text: "Local Python scripts block drafting or packaging if any open blocker, stale claim, unverified citation, unproved theorem, or incomplete run record remains." },
      zh: { label: "05 · 磁盘级硬门禁（G0–G7）", copper: false, text: "只要存在未解决致命问题、过期结论、未核验引用、未证定理或残缺异常的实验记录，本地脚本直接拦截不放行。" },
    },
    deliverable: {
      en: { label: "06 · VERIFIED PAPER, CODE & RELEASE", copper: false, text: "Outputs a complete LaTeX paper, publication-grade 300 DPI figures, reproducible code, and a structured release bundle — or an honest negative-result report." },
      zh: { label: "06 · 完整论文、代码与发布目录", copper: false, text: "最终产出完整 LaTeX 论文、300 DPI 科研图表、可复现代码与结构化发布清单；若想法被证伪，则诚实输出负结果报告。" },
    },
  };

  const ROUTER_PRESETS = {
    en: [
      { label: "L1 · Domain (AI)", prompt: "Help me conduct research in artificial intelligence targeting NeurIPS." },
      { label: "L2 · Direction (LLM Systems)", prompt: "Help me work in the LLM inference systems direction of computer systems targeting OSDI." },
      { label: "L3 · Topic (Optimal Transport)", prompt: "Find a feasible research topic in multi-marginal optimal transport targeting ICML. Use review-on-demand mode." },
      { label: "L4 · Idea (Math / SOS)", prompt: "Test my idea: use sparse sum-of-squares certificates to improve extremal hypergraph Turan density bounds targeting JAMS in guided mode." },
      { label: "Auto-Custom Field", prompt: "Research drone multispectral yield prediction in precision agriculture targeting Computers and Electronics in Agriculture." },
    ],
    zh: [
      { label: "起点 1 · 学科（AI）", prompt: "帮我在人工智能领域做一项研究，面向 NeurIPS。" },
      { label: "起点 2 · 方向（LLM 推理系统）", prompt: "帮我在计算机系统的 LLM 推理系统方向开展研究，目标 OSDI。" },
      { label: "起点 3 · 课题（最优传输）", prompt: "帮我在最优传输方向找一个计算可控的课题，以 ICML 为目标，采用 review-on-demand 模式。" },
      { label: "起点 4 · 方案（数学 SOS）", prompt: "帮我验证这个方案：利用稀疏 SOS 证书改进极值超图 Turan 密度上界，目标 JAMS，使用 guided 逐步确认模式。" },
      { label: "自动定制新领域", prompt: "帮我在精准农业领域研究无人机多光谱作物估产，目标期刊 Computers and Electronics in Agriculture。" },
    ],
  };

  const WORKFLOW_STAGES = [
    { code: "INIT", gate: "G0_capabilities", next: "SCOUT, STOP", en: { title: "Bootstrap, Route & Clean Layout v2.0", desc: "Auto-infers starting point, oversight, progression, discipline, and venue; scaffolds clean 6-folder Layout v2.0 + .autoresearch/; probes hardware/TeX/solvers; binds LaTeX template; auto-installs workspace .venv.", art: ".autoresearch/{state,environment}.json, research.yaml, README.md · easyaris start" }, zh: { title: "初始化、自动路由与规范目录构建", desc: "一句话推断三大模式、学科与期刊；生成 6 目录标准工作区（Layout v2.0）；探测本机硬件/TeX/求解器；绑定会议模板并在工作区隔离 .venv 中补齐依赖。", art: ".autoresearch/{state,environment}.json, research.yaml, README.md · easyaris start" } },
    { code: "SCOUT", gate: "G1_literature", next: "SELECT, STOP", en: { title: "Venue-Blind Literature & Problem Scouting", desc: "Explores directions, topics, or competing approaches from a venue-stripped retrieval brief across all communities and preprints while verifying real prior literature.", art: "process/literature/{search,ledger.jsonl}, process/planning/topics/" }, zh: { title: "无会议偏置文献检索与方向探索", desc: "使用剥离目标会议的独立检索提示跨学科、跨期刊与预印本调研，逐条核验真实文献与主流基线，杜绝编造引用。", art: "process/literature/{search,ledger.jsonl}, process/planning/topics/" } },
    { code: "SELECT", gate: "G1_literature", next: "SPECIFY, SCOUT, STOP", en: { title: "Rank, Prune & Stage-2 Venue Alignment", desc: "Scores candidate branches on scientific value first, loads target Venue Context in Stage 2, prunes weak or refuted lines, and locks the winning track or portfolio.", art: "process/verification/decisions/, process/checkpoints/ · easyaris tracks" }, zh: { title: "客观评分、淘汰与二阶段会议对齐", desc: "先按纯科学价值和早期证据给分支打分淘汰，再在第二阶段载入目标会议指南做投稿适配与聚焦。", art: "process/verification/decisions/, process/checkpoints/ · easyaris tracks" } },
    { code: "SPECIFY", gate: "G2_specification", next: "RED_TEAM, SELECT, SCOUT, STOP", en: { title: "Formal Definitions & Falsification Plan", desc: "Locks exact mathematical definitions, quantifiers, assumptions, baselines, compute budget, and explicit criteria that would falsify the hypothesis.", art: "process/planning/plans/PLAN-*.json, process/verification/claims/ledger.jsonl" }, zh: { title: "锁死定义、假设与证伪标准", desc: "写死精确定义、假设前提、基线方案与“什么结果会推翻本假设”的预承诺证伪标准。", art: "process/planning/plans/PLAN-*.json, process/verification/claims/ledger.jsonl" } },
    { code: "RED_TEAM", gate: "G2_specification", next: "EXECUTE, SPECIFY, SCOUT, DECIDE, STOP", en: { title: "Blind Adversarial Critique", desc: "Builds a bias-stripped handoff packet and runs an isolated critic to try breaking definitions, novelty, or baseline fairness before heavy execution.", art: "process/review/reviews/REV-*.json · easyaris handoff build" }, zh: { title: "独立盲审挑刺预审", desc: "生成去除夸大词的脱敏盲审包，由独立视角提前找定义漏洞、新颖性硬伤与基线缺陷。", art: "process/review/reviews/REV-*.json · easyaris handoff build" } },
    { code: "EXECUTE", gate: "G3_theory / G4_experiments", next: "VERIFY, DECIDE, STOP", en: { title: "Proofs, Code & Recorded Experiments", desc: "Develops full line-by-line proofs and reproducible experiments with decoupled plot_data/ inside experiments/runs/, keeping scratch isolated in .autoresearch/scratch/.", art: "proofs/*, src/*, experiments/runs/<id>/* · easyaris run record & tidy --check" }, zh: { title: "推导证明、写代码与规范实验记录", desc: "完成逐行数学证明与可复现实验代码，数据统一归档在 experiments/runs/，临时草稿严禁散落根目录。", art: "proofs/*, src/*, experiments/runs/<id>/* · easyaris run record & tidy --check" } },
    { code: "VERIFY", gate: "G5_verification", next: "DECIDE, EXECUTE, STOP", en: { title: "Independent Proof & Run Audit", desc: "Validates claim dependencies, propagates stale flags on upstream changes, checks recorded run manifests, and runs independent verification.", art: "process/review/reviews/REV-*.json · easyaris check & run check" }, zh: { title: "独立复核与一致性校验", desc: "核验结论依赖与假设变更后的过期标记、检查实验运行记录完整性，并完成独立盲审复核。", art: "process/review/reviews/REV-*.json · easyaris check & run check" } },
    { code: "DECIDE", gate: "G0–G6 Hard Gate", next: "WRITE_MODULAR, EXECUTE, SPECIFY, SCOUT, PACKAGE, STOP", en: { title: "Evidence-Based Go / Backtrack / Negative", desc: "Evaluates gates G0–G6 strictly: proceed to drafting, backtrack upstream to fix flaws, or honestly package a negative result.", art: "process/verification/decisions/DEC-*.json · easyaris report" }, zh: { title: "基于证据拍板（成稿 / 打回 / 负结果）", desc: "严格对照 G0–G6 门禁：通过则进入写作，有硬伤则打回返工，被证伪则诚实转入负结果打包。", art: "process/verification/decisions/DEC-*.json · easyaris report" } },
    { code: "WRITE_MODULAR", gate: "G6_claim_evidence", next: "POLISH_WHOLE, VERIFY, DECIDE, STOP", en: { title: "Proof-First Section Drafting & Figures", desc: "Drafts proofs first, then publication-grade TikZ/Matplotlib figures (300 DPI QA kept in .autoresearch/scratch/), then each LaTeX section grounded 1-to-1 in verified claims.", art: "manuscript/* · easyaris fig-render" }, zh: { title: "逐节起草论文与 300 DPI 科研配图", desc: "按“先证明、再图表、后正文”顺序逐节写完 LaTeX，300 DPI 质检中间图自动归入 .autoresearch/scratch/。", art: "manuscript/* · easyaris fig-render" } },
    { code: "POLISH_WHOLE", gate: "G7_deliverables", next: "PACKAGE, WRITE_MODULAR, DECIDE, STOP", en: { title: "Whole-Paper Audit, Tidy & Review–Revision Loop", desc: "Runs LaTeX/PDF lint, page-budget fit, claim-evidence sync, build-clutter cleanup, and the 5-round independent Review–Revision Loop (internal or external model).", art: "process/review/{reviews,revisions}/* · easyaris audit, tidy & review-loop" }, zh: { title: "通篇统稿审计、清理杂物与多轮审修", desc: "检查 LaTeX 排版、页数限制、表题与引用同步，清理编译残留，并可执行默认 5 轮独立审稿与全项目修订循环。", art: "process/review/{reviews,revisions}/* · easyaris audit, tidy & review-loop" } },
    { code: "PACKAGE", gate: "G7_deliverables", next: "STOP", en: { title: "One-Click Tidy & Categorized Release Bundle", desc: "Tidies workspace hygiene, assembles clean release/{paper,code,proofs,results,reports,README.md,manifest.json}, and exports a portable deliverables ZIP.", art: "release/* · easyaris pack --tidy" }, zh: { title: "一键清理与标准化分类成果打包", desc: "自动整理杂物、按 paper/code/proofs/results/reports 归类组装纯净结果目录，并一键导出便携交付压缩包。", art: "release/* · easyaris pack --tidy" } },
    { code: "STOP", gate: "Terminal State", next: "Reopenable via revise --apply-backtrack", en: { title: "Clean Terminal Handoff", desc: "Ends cleanly as verified_draft, negative_result, or incomplete_budget_stop. Can always be reopened for external peer-review revisions.", art: "process/checkpoints/CP_final.md · easyaris status" }, zh: { title: "安全收尾（支持外部审稿重启）", desc: "以完整初稿、负结果报告或预算暂停三种诚实结局之一干净收尾；收到外部审稿意见后可随时重启修订。", art: "process/checkpoints/CP_final.md · easyaris status" } },
  ];

  const MODE_CARDS = {
    start: {
      cols: 4,
      en: [
        { id: "domain-driven", title: "Domain", desc: "Broad first-level discipline. Explores high-value directions and topics while checking feasibility first.", ex: "e.g. Artificial Intelligence, Mathematics" },
        { id: "direction-driven", title: "Direction", desc: "Specific sub-field. Skips broad exploration and maps 3–6 well-scoped open topics inside that area.", ex: "e.g. Multimodal LLMs, LLM Inference Systems" },
        { id: "topic-driven", title: "Topic", desc: "Concrete research problem. Proposes 2–4 competing methods and tests them with early evidence.", ex: "e.g. Visual Hallucination, KV Cache Management" },
        { id: "idea-driven", title: "Idea", desc: "Your own proposed method or proof strategy. Checks novelty and simple baselines directly, then locks the plan.", ex: "e.g. Cross-modal consistency gating" },
      ],
      zh: [
        { id: "domain-driven", title: "学科领域", desc: "只给宽泛一级学科。先摸清高价值方向与可行课题，测完门槛再逐步收窄。", ex: "例：人工智能、数学、运筹学" },
        { id: "direction-driven", title: "研究方向", desc: "给出细分方向。跳过大领域发散，直接梳理 3–6 个切入点清楚的开放课题。", ex: "例：多模态大模型、LLM 推理系统、最优传输" },
        { id: "topic-driven", title: "具体课题", desc: "锁定具体问题。提出 2–4 个互相竞争的解法，先用早期证据比高低。", ex: "例：视觉幻觉、KV Cache 管理、极值超图" },
        { id: "idea-driven", title: "具体方案", desc: "你已经有明确想法。直接针对你的方案查重、跑简单基线，随后定型预审。", ex: "例：基于跨模态一致性的幻觉抑制方法" },
      ],
    },
    oversight: {
      cols: 3,
      en: [
        { id: "guided", title: "Guided", desc: "Pauses and waits for your explicit go-ahead after topic selection, before major pivots or pruning, and before final packaging.", ex: "Best when steering high-stakes directions closely" },
        { id: "review-on-demand", title: "Review-on-Demand (Default)", desc: "Keeps moving autonomously while writing concise checkpoints/CP_*.md milestones so you can inspect or intervene anytime.", ex: "Best everyday balance of autonomy & control" },
        { id: "autonomous", title: "Autonomous", desc: "Runs hands-free inside your preset round, wall-clock, and execution limits; stops cleanly on limits or permission prompts. Never auto-submits.", ex: "Best for overnight runs within fixed budgets" },
      ],
      zh: [
        { id: "guided", title: "逐步确认", desc: "选题定下来后、大方向要拐弯或淘汰方案前、最终打包前都会停下来等你点头。", ex: "适合希望紧盯关键决策的深度协作" },
        { id: "review-on-demand", title: "按需介入（默认）", desc: "自己往前推进，但每个关键节点都写一份简明进度小结 checkpoints/CP_*.md，随时可看可调。", ex: "日常最均衡的默认模式" },
        { id: "autonomous", title: "全自动", desc: "在你设定的轮数、时长与实验次数上限内无人值守地跑完；触顶或遇权限卡点自动安全停下，绝不擅自投稿。", ex: "适合睡前挂机跑完固定预算" },
      ],
    },
    progression: {
      cols: 4,
      en: [
        { id: "focused", title: "Focused", desc: "Locks onto a single research branch (TRK-001) and drives it thoroughly from specification to final bundle.", ex: "Default for idea-driven" },
        { id: "multi-candidate", title: "Multi-Candidate", desc: "Tests several competing ideas and prunes weaker ones by early objective evidence (parallel if supported).", ex: "Default for topic-driven" },
        { id: "adaptive", title: "Adaptive", desc: "Explores multiple branches within an early budget, prunes weak paths, then focuses remaining effort on the winner.", ex: "Default for domain / direction-driven" },
        { id: "portfolio", title: "Portfolio", desc: "Maintains several independent mini-projects side by side under tracks/<id>/, each with isolated ledgers and releases.", ex: "For parallel multi-paper exploration" },
      ],
      zh: [
        { id: "focused", title: "认准一条深挖", desc: "锁定单个研究方案（TRK-001）从规格定义一路深挖到最终成稿。", ex: "具体方案（idea-driven）默认策略" },
        { id: "multi-candidate", title: "多方案赛马", desc: "同时测试多个竞争思路，谁数据弱或被证伪就淘汰谁（软件支持并行子代理时可真正并行）。", ex: "具体课题（topic-driven）默认策略" },
        { id: "adaptive", title: "先探路再聚焦", desc: "前期花少量预算多试几条路，淘汰弱项后把剩余全部资源集中到最强方向上。", ex: "学科 / 方向起点默认策略" },
        { id: "portfolio", title: "多课题并进", desc: "在 tracks/<id>/ 下同时维护多个独立子课题，各自拥有独立台账、实验运行记录与发布包。", ex: "适合并行推进多个小项目" },
      ],
    },
  };

  const CLUSTERS = [
    { id: "all", en: "All 24", zh: "全部 24 学科" },
    { id: "math-theory", en: "Math & Theory", zh: "数学与理论" },
    { id: "ai-systems", en: "AI & Systems", zh: "AI 与系统" },
    { id: "physics-eng", en: "Physics & Eng.", zh: "物理与工程" },
    { id: "life-earth", en: "Life & Earth", zh: "生命与地球" },
    { id: "econ-social", en: "Econ & Social", zh: "经济与社会" },
  ];

  const COMMAND_GROUPS = [
    {
      id: "report",
      en: {
        title: "1. Mid-stage report & human review",
        sub: "Inspect progress, approve, pause, or backtrack anytime",
        code: `# Generate a live Markdown progress report (stage, deliverables, gates, blockers)
easyaris report
easyaris report --save                          # save snapshot to checkpoints/REPORT_latest.md

# Mid-stage human review: request revision, approve, pause, or backtrack
easyaris review "Add a stronger real-trace baseline before drafting." -a revise --severity blocker
easyaris review "Theory and baseline plan look solid." -a approve
easyaris review "Hold execution while I verify Lemma 1." -a pause
easyaris review "Narrow Theorem 1 assumptions." -a backtrack --to SPECIFY`,
      },
      zh: {
        title: "1. 中间进度报告与人工审阅",
        sub: "随时查看阶段产出、批准、暂停或打回返工",
        code: `# 生成当前阶段的进度与产出报告（进度条、门禁状态、已有文件、卡点）
easyaris report
easyaris report --save                          # 保存一份快照到 checkpoints/REPORT_latest.md

# 中间人工审阅：提出修改意见、批准通过、暂停等待或打回前面阶段
easyaris review "定稿前请补充一个更强的真实数据基线。" -a revise --severity blocker
easyaris review "理论框架和基线方案没问题，继续推进。" -a approve
easyaris review "先暂停一下，我手动核对引理 1 的证明。" -a pause
easyaris review "把定理 1 的适用条件收窄到 Lipschitz 核函数。" -a backtrack --to SPECIFY`,
      },
    },
    {
      id: "peer",
      en: {
        title: "2. Independent & external peer-review",
        sub: "Internal rubric, external prompt export, or pasted review",
        code: `# Run domain/venue-routed independent review on full deliverables
easyaris peer-review
easyaris peer-review rubric                     # inspect which discipline/venue criteria are used

# Revise the WHOLE project (scope, literature, proofs, code, paper) — three ways:
easyaris revise --mode internal --apply-backtrack
easyaris revise --mode external-prompt          # export bias-stripped prompt for another model
easyaris revise --mode external --file ./external_review.md --model "External-Model" --apply-backtrack
easyaris revise --mode external --text "Blocker: Lemma 2 misses compactness; Major: add multi-seed ablation."`,
      },
      zh: {
        title: "2. 独立审稿与外部 Peer-Review",
        sub: "内部审稿、导出外部大模型提示词或直接导入外部审稿",
        code: `# 按当前学科与会议/期刊标准自动执行独立审稿（输出 reviews/PEER_REV-*.md）
easyaris peer-review
easyaris peer-review rubric                     # 查看当前命中的学科与期刊审稿标准

# 对整个项目做系统修订（覆盖课题、文献、证明、实验与论文）——三种方式任选：
easyaris revise --mode internal --apply-backtrack
easyaris revise --mode external-prompt          # 导出脱敏提示词，复制到其他大模型做外部审稿
easyaris revise --mode external --file ./external_review.md --model "External-Model" --apply-backtrack
easyaris revise --mode external --text "Blocker: 引理 2 缺少紧致性前提；Major: 补充多种子消融实验。"`,
      },
    },
    {
      id: "loop",
      en: {
        title: "3. Multi-round Review–Revision Loop",
        sub: "Default 5 rounds with per-round report & manual stop/continue",
        code: `# Start a loop (uses workspace default rounds, initially 5; override with --rounds N)
easyaris review-loop start --rounds 5
easyaris review-loop status

# After applying Round 1 project fixes, continue to Round 2 (emits Round 2 report)
easyaris review-loop continue --summary "Closed Theorem 2 gap and recorded run_003" --resolve-all

# Or stop manually at any round (writes final loop summary report)
easyaris review-loop stop --reason "All blockers and majors resolved"`,
      },
      zh: {
        title: "3. 多轮自动审修循环（默认 5 轮）",
        sub: "每轮输出审稿报告，随时继续或提前结束",
        code: `# 启动审修循环（默认读取工作区轮数 5，也可用 --rounds 临时指定）
easyaris review-loop start --rounds 5
easyaris review-loop status

# 完成第 1 轮全项目修改后，继续进入第 2 轮（自动生成第 2 轮审稿报告）
easyaris review-loop continue --summary "补全定理 2 证明并记录新实验 run_003" --resolve-all

# 任意一轮满意后手动停止（自动生成最终汇总报告）
easyaris review-loop stop --reason "所有致命和主要问题均已解决"`,
      },
    },
    {
      id: "config",
      en: {
        title: "4. Configure parameters & self-update",
        sub: "Tune rounds, budgets, modes, venue, or update skill anytime",
        code: `# View all active workspace parameters
easyaris config

# Set review loop rounds, workflow round/run/hour budgets, oversight mode, venue & page limit
easyaris config --review-rounds 3 --max-rounds 15 --max-runs 30 --max-hours 6
easyaris config --mode guided --progression adaptive --venue neurips --page-limit 9

# Check for new EasyARIS releases & atomically update installed skills
easyaris update --check
easyaris update --all-installed`,
      },
      zh: {
        title: "4. 随时设定参数与一键更新技能",
        sub: "调整轮数、预算、模式、目标会议或更新到最新版",
        code: `# 查看当前工作区的全部运行参数
easyaris config

# 设定审修默认轮数、总轮数、实验次数、时长上限，或切换模式/目标会议/页数
easyaris config --review-rounds 3 --max-rounds 15 --max-runs 30 --max-hours 6
easyaris config --mode guided --progression adaptive --venue neurips --page-limit 9

# 检查本地技能版本并一键原子更新到最新 GitHub 版本
easyaris update --check
easyaris update --all-installed`,
      },
    },
  ];

  // State
  const params = new URLSearchParams(window.location.search);
  const savedLang = localStorage.getItem("easyaris_lang");
  const urlLang = params.get("lang");
  const initialLang =
    urlLang === "zh" || urlLang === "en"
      ? urlLang
      : savedLang === "zh" || savedLang === "en"
      ? savedLang
      : (navigator.language || "").toLowerCase().startsWith("zh")
      ? "zh"
      : "en";

  const savedTheme = localStorage.getItem("easyaris_theme");
  const urlTheme = params.get("theme");
  const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  const initialTheme =
    urlTheme === "dark" || urlTheme === "light"
      ? urlTheme
      : savedTheme === "dark" || savedTheme === "light"
      ? savedTheme
      : prefersDark
      ? "dark"
      : "light";

  const state = {
    lang: initialLang,
    theme: initialTheme,
    selectedNode: "prompt",
    selectedStage: 0,
    modeTab: "start",
    cluster: "all",
    search: "",
    selectedDomainId: DATA.domains[2] ? DATA.domains[2].id : (DATA.domains[0] ? DATA.domains[0].id : ""),
    installTab: "prompt",
    selectedSoftware: "claude-code",
    cmdGroup: "report",
    activePresetIdx: 2,
  };

  function t(key) {
    return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
  }

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("easyaris_theme", theme);
    const sun = document.getElementById("theme-icon-sun");
    const moon = document.getElementById("theme-icon-moon");
    if (sun && moon) {
      sun.toggleAttribute("hidden", theme === "dark");
      moon.toggleAttribute("hidden", theme !== "dark");
    }
    updateWalkthroughImage();
  }

  function updateWalkthroughImage() {
    const img = document.getElementById("walkthrough-img");
    if (!img) return;
    img.src = `assets/walkthrough-${state.lang}-${state.theme}.png`;
  }

  function applyLanguage(lang) {
    state.lang = lang;
    document.documentElement.lang = lang === "zh" ? "zh-CN" : "en";
    localStorage.setItem("easyaris_lang", lang);

    document.getElementById("lang-en-btn").classList.toggle("is-active", lang === "en");
    document.getElementById("lang-zh-btn").classList.toggle("is-active", lang === "zh");

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const k = el.getAttribute("data-i18n");
      if (k && I18N[lang][k] !== undefined) {
        el.textContent = I18N[lang][k];
      }
    });

    const searchInput = document.getElementById("catalog-search");
    if (searchInput) searchInput.placeholder = t("cat_search_ph");

    updateWalkthroughImage();
    renderSchematicCaption();
    renderRouterPresets();
    runPromptRouter();
    renderWorkflow();
    renderModeCards();
    renderClusterFilters();
    renderDomainList();
    renderDomainInspector();
    renderInstallPrompts();
    renderSoftwareDetail();
    renderCommands();
  }

  // Hero Schematic Interaction
  function renderSchematicCaption() {
    const node = SCHEMATIC_NODES[state.selectedNode] || SCHEMATIC_NODES.prompt;
    const info = node[state.lang];
    const lbl = document.getElementById("schematic-label");
    const txt = document.getElementById("schematic-text");
    if (lbl && txt) {
      lbl.textContent = info.label;
      lbl.classList.toggle("is-copper", Boolean(info.copper));
      txt.textContent = info.text;
    }
    document.querySelectorAll(".schematic-node").forEach((el) => {
      el.classList.toggle("is-selected", el.getAttribute("data-node") === state.selectedNode);
    });
  }

  // Client-side mirrors mode_router.py inference logic for live demo
  function inferPromptLocally(rawPrompt) {
    const text = (rawPrompt || "").trim();
    const low = text.toLowerCase();

    // 1. Oversight mode
    let oversight = "review-on-demand";
    if (/\bguided\b|逐步确认|每步确认|step[- ]by[- ]step/.test(low)) {
      oversight = "guided";
    } else if (/\bautonomous\b|全自动|无人值守|hands[- ]free|overnight/.test(low)) {
      oversight = "autonomous";
    }

    // 2. Match venue from live 97-venue catalog
    let matchedVenue = null;
    let matchedDomain = null;
    for (const dom of DATA.domains) {
      for (const v of dom.venues) {
        const keys = [v.id, v.short, v.name, ...(v.aliases || [])].filter(Boolean);
        for (const k of keys) {
          const kl = k.toLowerCase();
          if (kl.length < 3) continue;
          const isAscii = /^[a-z0-9 ._-]+$/i.test(kl);
          const hit = isAscii
            ? new RegExp(`\\b${kl.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\b`, "i").test(low)
            : low.includes(kl);
          if (hit) {
            matchedVenue = v;
            matchedDomain = dom;
            break;
          }
        }
        if (matchedVenue) break;
      }
      if (matchedVenue) break;
    }

    // 3. Match domain if venue didn't already bind it
    let bestScore = 0;
    if (!matchedDomain) {
      for (const dom of DATA.domains) {
        let score = 0;
        const terms = [dom.id, dom.name_en, dom.name_zh, ...(dom.aliases || []), ...(dom.directions || [])];
        for (const term of terms) {
          const tl = String(term || "").toLowerCase();
          if (tl.length < 2) continue;
          if (low.includes(tl)) {
            score += tl.length >= 6 ? 3 : 2;
          }
        }
        if (score > bestScore) {
          bestScore = score;
          matchedDomain = dom;
        }
      }
    }

    // Detect explicit out-of-catalog fields (like precision agriculture, astrobiology, archaeology)
    const customFieldMatch = /precision agriculture|精准农业|astrobiology|天体生物学|archaeology|考古|food science|食品科学/i.exec(text);
    const isAutoCustom = Boolean(customFieldMatch) || (!matchedDomain && text.length > 8);
    if (customFieldMatch) {
      matchedDomain = null;
      matchedVenue = null;
    }

    // 4. Starting point inference (4 levels)
    let entryMode = "domain-driven";
    if (/\bmy idea\b|test my idea|验证这个方案|利用.*改进|use .* to improve|based on .* gating|基于.*的方法/.test(low)) {
      entryMode = "idea-driven";
    } else if (/topic|课题|optimal transport|最优传输|hallucination|幻觉|kv cache|hypergraph|超图|yield prediction|作物估产/.test(low)) {
      entryMode = "topic-driven";
    } else if (/direction|方向|inference systems|推理系统|multimodal|多模态|quantum|量子/.test(low)) {
      entryMode = "direction-driven";
    } else {
      entryMode = "domain-driven";
    }

    // 5. Progression strategy
    let progression =
      entryMode === "idea-driven"
        ? "focused"
        : entryMode === "topic-driven"
        ? "multi-candidate"
        : "adaptive";
    if (/portfolio|多课题/.test(low)) progression = "portfolio";
    else if (/focused|单一|深挖/.test(low)) progression = "focused";
    else if (/multi-candidate|多方案/.test(low)) progression = "multi-candidate";
    else if (/adaptive|先探路/.test(low)) progression = "adaptive";

    return { entryMode, oversight, progression, matchedDomain, matchedVenue, isAutoCustom, rawPrompt: text };
  }

  function renderRouterPresets() {
    const container = document.getElementById("router-presets");
    const input = document.getElementById("router-input");
    if (!container || !input) return;
    const list = ROUTER_PRESETS[state.lang];
    container.innerHTML = "";
    list.forEach((preset, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "preset-btn" + (idx === state.activePresetIdx ? " is-active" : "");
      btn.textContent = preset.label;
      btn.addEventListener("click", () => {
        state.activePresetIdx = idx;
        input.value = preset.prompt;
        renderRouterPresets();
        runPromptRouter();
      });
      container.appendChild(btn);
    });
    if (!input.dataset.userEdited || input.dataset.lastLang !== state.lang) {
      input.value = list[state.activePresetIdx]?.prompt || list[0].prompt;
      input.dataset.lastLang = state.lang;
    }
  }

  function runPromptRouter() {
    const input = document.getElementById("router-input");
    if (!input) return;
    const res = inferPromptLocally(input.value);

    document.querySelectorAll("#router-ladder .ladder-step").forEach((el) => {
      el.classList.toggle("is-active", el.getAttribute("data-level") === res.entryMode);
    });

    const domEl = document.getElementById("ro-domain-val");
    const venEl = document.getElementById("ro-venue-val");
    const ovEl = document.getElementById("ro-oversight-val");
    const prEl = document.getElementById("ro-progression-val");
    const noteEl = document.getElementById("ro-note");
    const cmdEl = document.getElementById("ro-cmd-code");

    if (res.isAutoCustom) {
      domEl.textContent = state.lang === "zh" ? "自动定制领域（Auto-Custom）" : "Auto-Custom Domain";
      domEl.className = "readout-val is-copper";
      venEl.textContent = state.lang === "zh" ? "自动生成自定义期刊指南" : "Auto-generated Custom Venue Guide";
      noteEl.textContent =
        state.lang === "zh"
          ? "检测到该领域不在内置 24 个学科内：EasyARIS 会在工作区 .autoresearch/custom_registry/ 自动创建专属规则与风格指南。"
          : "Outside the 24 built-in disciplines: EasyARIS automatically scaffolds a tailored JSON spec & Markdown style guide inside <workspace>/.autoresearch/custom_registry/.";
    } else if (res.matchedDomain) {
      domEl.textContent =
        state.lang === "zh"
          ? `${res.matchedDomain.name_zh} (${res.matchedDomain.id})`
          : `${res.matchedDomain.name_en} (${res.matchedDomain.id})`;
      domEl.className = "readout-val is-accent";
      venEl.textContent = res.matchedVenue
        ? `${res.matchedVenue.short} (${res.matchedVenue.pages ? res.matchedVenue.pages + "p" : res.matchedVenue.type})`
        : state.lang === "zh"
        ? "通用学术预印本 / 可随时指定顶会"
        : "Generic preprint (or specify any venue)";
      noteEl.textContent =
        state.lang === "zh"
          ? `将按 ${res.entryMode} 起点启动，仅加载当前学科与目标会议指南，不浪费上下文窗口。`
          : `Starts at ${res.entryMode}, loading only the single active discipline guide and venue rubric on demand.`;
    } else {
      domEl.textContent = state.lang === "zh" ? "请输入研究想法" : "Enter a research prompt";
      domEl.className = "readout-val";
      venEl.textContent = "—";
      noteEl.textContent = "";
    }

    ovEl.textContent = res.oversight;
    prEl.textContent = res.progression;

    const escaped = (res.rawPrompt || "Find a feasible topic in optimal transport targeting ICML.").replace(/"/g, '\\"');
    cmdEl.textContent = `easyaris start "${escaped}"`;
  }

  // 12-Stage Interactive Workflow
  function renderWorkflow() {
    const track = document.getElementById("workflow-track");
    if (!track) return;
    track.innerHTML = "";
    WORKFLOW_STAGES.forEach((st, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.role = "tab";
      btn.setAttribute("aria-selected", String(idx === state.selectedStage));
      btn.className = "stage-btn" + (idx === state.selectedStage ? " is-active" : "");
      btn.innerHTML = `<span class="stage-num">${String(idx + 1).padStart(2, "0")}</span><span class="stage-code">${st.code}</span>`;
      btn.addEventListener("click", () => {
        state.selectedStage = idx;
        renderWorkflow();
      });
      track.appendChild(btn);
    });

    const active = WORKFLOW_STAGES[state.selectedStage];
    const loc = active[state.lang];
    document.getElementById("sd-badge").textContent =
      state.lang === "zh"
        ? `阶段 ${String(state.selectedStage + 1).padStart(2, "0")} / 12 · ${active.code}`
        : `STAGE ${String(state.selectedStage + 1).padStart(2, "0")} / 12 · ${active.code}`;
    document.getElementById("sd-title").textContent = `${active.code} — ${loc.title}`;
    document.getElementById("sd-desc").textContent = loc.desc;
    document.getElementById("sd-artifacts").textContent = loc.art;
    document.getElementById("sd-gate").textContent = active.gate;
    document.getElementById("sd-next").textContent = active.next;
  }

  // 3-Axis Modes Cards
  function renderModeCards() {
    const grid = document.getElementById("mode-cards-grid");
    if (!grid) return;
    const cfg = MODE_CARDS[state.modeTab];
    grid.className = "mode-cards-grid" + (cfg.cols === 3 ? " cols-3" : "");
    grid.innerHTML = "";
    cfg[state.lang].forEach((item) => {
      const card = document.createElement("article");
      card.className = "mode-card";
      card.innerHTML = `
        <span class="mode-card-id">${item.id}</span>
        <h4>${item.title}</h4>
        <p>${item.desc}</p>
        <div class="mode-example">${item.ex}</div>
      `;
      grid.appendChild(card);
    });
    document.querySelectorAll("[data-mode-tab]").forEach((btn) => {
      const active = btn.getAttribute("data-mode-tab") === state.modeTab;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-selected", String(active));
    });
  }

  // 24 x 97 Catalog Explorer
  function renderClusterFilters() {
    const wrap = document.getElementById("cluster-filters");
    if (!wrap) return;
    wrap.innerHTML = "";
    CLUSTERS.forEach((c) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "filter-btn" + (c.id === state.cluster ? " is-active" : "");
      btn.textContent = c[state.lang];
      btn.addEventListener("click", () => {
        state.cluster = c.id;
        renderClusterFilters();
        renderDomainList();
      });
      wrap.appendChild(btn);
    });
  }

  function filteredDomains() {
    const q = state.search.trim().toLowerCase();
    return DATA.domains.filter((dom) => {
      if (state.cluster !== "all" && dom.cluster !== state.cluster) return false;
      if (!q) return true;
      const hay = [
        dom.id,
        dom.name_en,
        dom.name_zh,
        ...(dom.aliases || []),
        ...(dom.directions || []),
        ...dom.venues.flatMap((v) => [v.id, v.name, v.short, ...(v.aliases || [])]),
      ]
        .join(" ")
        .toLowerCase();
      return hay.includes(q);
    });
  }

  function renderDomainList() {
    const listEl = document.getElementById("domain-list");
    if (!listEl) return;
    const items = filteredDomains();
    listEl.innerHTML = "";

    if (!items.length) {
      const empty = document.createElement("div");
      empty.style.gridColumn = "1 / -1";
      empty.style.padding = "1.25rem";
      empty.style.background = "var(--surface-elevated)";
      empty.style.border = "1px solid var(--border-soft)";
      empty.style.borderRadius = "var(--radius-sm)";
      empty.innerHTML =
        state.lang === "zh"
          ? `未在内置 24 个学科中找到匹配项。<strong>没关系！</strong>直接用一句话启动，EasyARIS 会自动为该领域生成定制指南。`
          : `No built-in match among the 24 disciplines. <strong>No problem!</strong> Just prompt EasyARIS in one sentence and it will auto-scaffold a custom discipline &amp; venue guide for you.`;
      listEl.appendChild(empty);
      return;
    }

    if (!items.some((d) => d.id === state.selectedDomainId)) {
      state.selectedDomainId = items[0].id;
    }

    items.forEach((dom) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "domain-tile" + (dom.id === state.selectedDomainId ? " is-active" : "");
      const vLabel = state.lang === "zh" ? `${dom.venues.length} 个期刊/会议` : `${dom.venues.length} venues`;
      btn.innerHTML = `
        <div class="domain-tile-top">
          <span class="domain-num">#${String(dom.number).padStart(2, "0")}</span>
          <span class="domain-vcount">${vLabel}</span>
        </div>
        <div class="domain-name">${state.lang === "zh" ? dom.name_zh : dom.name_en}</div>
      `;
      btn.addEventListener("click", () => {
        state.selectedDomainId = dom.id;
        renderDomainList();
        renderDomainInspector();
      });
      listEl.appendChild(btn);
    });

    renderDomainInspector();
  }

  function renderDomainInspector() {
    const panel = document.getElementById("domain-inspector");
    if (!panel) return;
    const dom = DATA.domains.find((d) => d.id === state.selectedDomainId) || DATA.domains[0];
    if (!dom) return;

    const guideUrl = `${BLOB_BASE}/skills/autoresearch/${dom.guide}`;
    const venuesHtml = dom.venues
      .map((v) => {
        const vUrl = `${BLOB_BASE}/skills/autoresearch/${v.guide}`;
        const meta = v.pages ? `${v.type} · ${v.pages}p` : v.type;
        return `
          <div class="venue-row">
            <div>
              <a class="venue-name" href="${vUrl}" target="_blank" rel="noopener noreferrer">${v.short} — ${v.name}</a>
              <div class="venue-focus">${v.focus || ""}</div>
            </div>
            <span class="venue-meta">${meta}</span>
          </div>
        `;
      })
      .join("");

    const dirs = (dom.directions || []).slice(0, 5).join(" · ");
    panel.innerHTML = `
      <div class="inspector-sub">#${String(dom.number).padStart(2, "0")} · ${dom.id}</div>
      <h3 class="inspector-title">${state.lang === "zh" ? dom.name_zh : dom.name_en}</h3>
      <p class="inspector-paradigm">${dom.paradigm}</p>
      ${dirs ? `<p style="font-size:0.81rem;color:var(--ink-subtle);margin:0 0 1rem;"><strong>${state.lang === "zh" ? "代表方向：" : "Example directions:"}</strong> ${dirs}</p>` : ""}
      <div class="venue-list">${venuesHtml}</div>
      <a class="btn btn-secondary" href="${guideUrl}" target="_blank" rel="noopener noreferrer" style="width:100%;">
        ${state.lang === "zh" ? "查看该学科完整风格指南 →" : "Open Discipline Style Guide →"}
      </a>
    `;
  }

  // Install & Update Hub
  function renderInstallPrompts() {
    const instCode = document.getElementById("install-prompt-code");
    const updCode = document.getElementById("update-prompt-code");
    const uniInst = document.getElementById("cli-uni-install-code");
    const uniUpd = document.getElementById("cli-uni-update-code");

    if (state.lang === "zh") {
      instCode.textContent = `请读取 https://github.com/Ferry1231/EasyARIS 的 README 和当前软件对应的安装指南，\n安装 EasyARIS 并验证 autoresearch 技能是否正常加载。\n涉及权限变更时请先征求我的同意。`;
      updCode.textContent = `请把当前软件里已安装的 EasyARIS autoresearch 技能更新到\nhttps://github.com/Ferry1231/EasyARIS 的最新版本，并确认加载正常。`;
      uniInst.textContent = `# 通用技能 CLI（需 Node.js 22.20+，全局加 -g）\nnpx skills add Ferry1231/EasyARIS --skill autoresearch\n\n# GitHub CLI（需 gh v2.90+）\ngh skill install Ferry1231/EasyARIS autoresearch --scope user\n\n# 仓库跨平台安装脚本 & 导出图形界面上传 ZIP\n./install.sh --software claude-code --scope global --install-plugin\n./install.sh --export-zip ./autoresearch-skill.zip`;
      uniUpd.textContent = `# 检查本地技能版本与 GitHub 最新提交是否有更新\neasyaris update --check\n\n# 自动拉取或下载最新版，原子替换全部已安装的技能副本\neasyaris update --all-installed\n\n# 同步导出最新压缩包（用于 WorkBuddy / Qoder 等图形上传）\neasyaris update --export-zip ./autoresearch-skill.zip\n\n# 若通过 git clone 安装，也可直接运行：\n./install.sh --update      # Windows: .\\install.ps1 -Update`;
    } else {
      instCode.textContent = `Install EasyARIS from https://github.com/Ferry1231/EasyARIS.\nRead the installation guide for my current software and verify that the autoresearch skill loads.\nAsk before making any permission-sensitive changes.`;
      updCode.textContent = `Update my installed EasyARIS autoresearch skill to the latest version from\nhttps://github.com/Ferry1231/EasyARIS, then verify it loads cleanly.`;
      uniInst.textContent = `# Universal Skills CLI (Node.js 22.20+, add -g for global)\nnpx skills add Ferry1231/EasyARIS --skill autoresearch\n\n# GitHub CLI skill installer (gh v2.90+)\ngh skill install Ferry1231/EasyARIS autoresearch --scope user\n\n# Cross-platform repo script & clean ZIP for GUI uploads\n./install.sh --software claude-code --scope global --install-plugin\n./install.sh --export-zip ./autoresearch-skill.zip`;
      uniUpd.textContent = `# Check installed version vs. latest GitHub commit\neasyaris update --check\n\n# Pull or download latest & atomically refresh all installed copies\neasyaris update --all-installed\n\n# Also export a fresh ZIP bundle for GUI Upload Skill tools\neasyaris update --export-zip ./autoresearch-skill.zip\n\n# Or inside a cloned repository:\n./install.sh --update      # Windows: .\\install.ps1 -Update`;
    }
  }

  function renderSoftwareGrid() {
    const grid = document.getElementById("software-grid");
    if (!grid) return;
    grid.innerHTML = "";
    DATA.software.forEach((sw) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "sw-btn" + (sw.slug === state.selectedSoftware ? " is-active" : "");
      btn.textContent = sw.name;
      btn.addEventListener("click", () => {
        state.selectedSoftware = sw.slug;
        renderSoftwareGrid();
        renderSoftwareDetail();
      });
      grid.appendChild(btn);
    });
  }

  function renderSoftwareDetail() {
    const sw = DATA.software.find((s) => s.slug === state.selectedSoftware) || DATA.software[0];
    if (!sw) return;
    const isZh = state.lang === "zh";
    document.getElementById("sw-install-header").textContent = isZh ? `${sw.name} — 安装命令` : `${sw.name} — Install`;
    document.getElementById("sw-update-header").textContent = isZh ? `${sw.name} — 更新命令` : `${sw.name} — Update`;
    document.getElementById("sw-install-code").textContent = sw.install_cmd;
    document.getElementById("sw-update-code").textContent = sw.update_cmd;

    const guideUrl = isZh
      ? `${BLOB_BASE}/docs/zh/install/${sw.slug}.md`
      : `${BLOB_BASE}/docs/install/${sw.slug}.md`;

    document.getElementById("sw-meta-box").innerHTML = `
      <dl>
        <div>
          <dt>${isZh ? "推荐方式" : "Primary Channel"}</dt>
          <dd>${isZh ? sw.channel_zh : sw.channel_en}</dd>
        </div>
        <div>
          <dt>${isZh ? "命令行入口" : "CLI Command"}</dt>
          <dd><code>${sw.cli}</code></dd>
        </div>
        <div>
          <dt>${isZh ? "全局技能目录" : "Global Skill Path"}</dt>
          <dd><code>${sw.skill_dir}</code></dd>
        </div>
        <div>
          <dt>${isZh ? "详细分步文档" : "Dedicated Guide"}</dt>
          <dd><a href="${guideUrl}" target="_blank" rel="noopener noreferrer">${isZh ? `查看 ${sw.name} 中文安装指南 →` : `Read ${sw.name} Install Guide →`}</a></dd>
        </div>
      </dl>
    `;
  }

  // Commands Section
  function renderCommands() {
    const nav = document.getElementById("cmd-nav");
    if (!nav) return;
    nav.innerHTML = "";
    COMMAND_GROUPS.forEach((grp) => {
      const info = grp[state.lang];
      const btn = document.createElement("button");
      btn.type = "button";
      btn.role = "tab";
      btn.setAttribute("aria-selected", String(grp.id === state.cmdGroup));
      btn.className = "cmd-nav-btn" + (grp.id === state.cmdGroup ? " is-active" : "");
      btn.innerHTML = `<span class="cmd-nav-title">${info.title}</span><span class="cmd-nav-sub">${info.sub}</span>`;
      btn.addEventListener("click", () => {
        state.cmdGroup = grp.id;
        renderCommands();
      });
      nav.appendChild(btn);
    });
    const active = COMMAND_GROUPS.find((g) => g.id === state.cmdGroup) || COMMAND_GROUPS[0];
    document.getElementById("cmd-active-title").textContent = active[state.lang].title;
    document.getElementById("cmd-active-code").textContent = active[state.lang].code;
  }

  // Copy to Clipboard
  function wireCopyButtons() {
    document.addEventListener("click", async (ev) => {
      const btn = ev.target.closest("[data-copy-target]");
      if (!btn) return;
      const targetId = btn.getAttribute("data-copy-target");
      const target = document.getElementById(targetId);
      if (!target) return;
      const text = target.textContent || "";
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          await navigator.clipboard.writeText(text);
        } else {
          const ta = document.createElement("textarea");
          ta.value = text;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.select();
          document.execCommand("copy");
          ta.remove();
        }
        const orig = btn.textContent;
        btn.textContent = t("copied");
        btn.classList.add("is-copied");
        setTimeout(() => {
          btn.textContent = orig;
          btn.classList.remove("is-copied");
        }, 1600);
      } catch (_err) {
        // Ignore clipboard errors in restricted frames
      }
    });
  }

  // Reveal on Scroll
  function wireScrollReveal() {
    const els = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window)) {
      els.forEach((e) => e.classList.add("is-visible"));
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: "0px 0px -30px 0px" }
    );
    els.forEach((e) => io.observe(e));
  }

  // Boot
  function init() {
    document.getElementById("meta-version").textContent = `v${DATA.version} · MIT`;
    document.getElementById("metric-software").textContent = String(DATA.software_count);
    document.getElementById("metric-catalog").textContent = `${DATA.domain_count} × ${DATA.venue_count}`;

    // Language toggle
    document.querySelectorAll(".lang-btn").forEach((btn) => {
      btn.addEventListener("click", () => applyLanguage(btn.getAttribute("data-lang")));
    });

    // Theme toggle
    document.getElementById("theme-toggle-btn").addEventListener("click", () => {
      applyTheme(state.theme === "dark" ? "light" : "dark");
    });

    // Mobile nav menu
    const menuBtn = document.getElementById("mobile-menu-btn");
    const drawer = document.getElementById("mobile-drawer");
    menuBtn.addEventListener("click", () => {
      const open = drawer.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    drawer.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        drawer.classList.remove("is-open");
        menuBtn.setAttribute("aria-expanded", "false");
      });
    });

    // Interactive schematic nodes
    document.querySelectorAll(".schematic-node").forEach((node) => {
      const select = () => {
        state.selectedNode = node.getAttribute("data-node");
        renderSchematicCaption();
      };
      node.addEventListener("click", select);
      node.addEventListener("mouseenter", select);
      node.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          select();
        }
      });
    });

    // Router input
    const rInput = document.getElementById("router-input");
    rInput.addEventListener("input", () => {
      rInput.dataset.userEdited = "1";
      state.activePresetIdx = -1;
      document.querySelectorAll("#router-presets .preset-btn").forEach((b) => b.classList.remove("is-active"));
      runPromptRouter();
    });

    // Mode tabs
    document.querySelectorAll("[data-mode-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.modeTab = btn.getAttribute("data-mode-tab");
        renderModeCards();
      });
    });

    // Catalog search
    document.getElementById("catalog-search").addEventListener("input", (e) => {
      state.search = e.target.value;
      renderDomainList();
    });

    // Install tabs
    document.querySelectorAll("[data-inst-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.installTab = btn.getAttribute("data-inst-tab");
        document.querySelectorAll("[data-inst-tab]").forEach((b) => {
          const active = b.getAttribute("data-inst-tab") === state.installTab;
          b.classList.toggle("is-active", active);
          b.setAttribute("aria-selected", String(active));
        });
        document.getElementById("inst-pane-prompt").hidden = state.installTab !== "prompt";
        document.getElementById("inst-pane-software").hidden = state.installTab !== "software";
        document.getElementById("inst-pane-cli").hidden = state.installTab !== "cli";
      });
    });

    renderSoftwareGrid();
    applyTheme(state.theme);
    applyLanguage(state.lang);
    wireCopyButtons();
    wireScrollReveal();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
