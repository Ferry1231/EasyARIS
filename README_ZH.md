<!-- section:hero -->
<p align="right"><a href="README.md">英文版</a> · <strong>简体中文</strong></p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-zh-dark.png">
    <img src="assets/readme/hero-zh-light.png" alt="EasyARIS — 面向 AI 智能体的可追溯自主科研工作流" width="100%">
  </picture>
</div>

<h1 align="center">EasyARIS</h1>

<p align="center">
  <strong>使用你已有的 AI 编程软件，将一个研究问题推进为有证据、可追溯的研究工作流。</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-285A46?style=flat-square" alt="MIT 开源协议"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-3A4A45?style=flat-square" alt="Python 3.10 及以上"></a>
  <a href="skills/autoresearch/SKILL.md"><img src="https://img.shields.io/badge/spec-Agent_Skills-3A4A45?style=flat-square" alt="开放技能规范"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/version-0.3.0-3A4A45?style=flat-square" alt="版本 0.3.0"></a>
</p>

<p align="center">
  <a href="#quickstart">快速开始</a> ·
  <a href="#examples">看看实际效果</a> ·
  <a href="#workflow">工作原理</a> ·
  <a href="#docs">文档索引</a>
</p>

EasyARIS 是一套可安装进现有 AI 编程软件的**自主科研技能**（`skills/autoresearch/SKILL.md`）与**本地 Python 校验工具箱**（`skills/autoresearch/scripts/ar_cli.py`）。由你常用的智能体驱动调研、推导与实验，再由仅依赖标准库的本地脚本管理状态流转、结论证据、实验哈希校验、预算上限与最终打包。

---

<!-- section:quickstart -->
<a id="quickstart"></a>
## 快速开始

请为当前使用的软件**任选一种**安装方式（避免同时叠加原生插件与 `npx skills add`，以免产生重复技能）。运行本地校验工具需要系统路径具备 **Python 3.10 及以上版本**（核心脚本不依赖第三方 Python 库）。

### 方式 A — 在已有软件中发送一句话完成安装（最推荐）

直接把下面这句话发给 Claude Code、Codex、Antigravity、Cursor / Grok Build、Gemini CLI、Qoder 或其他支持的软件：

```text
请读取 https://github.com/Ferry1231/EasyARIS 的 README 和当前软件对应的安装指南，
安装 EasyARIS 并验证 autoresearch 技能是否正常加载。
涉及权限变更时请先征求我的同意。
```

### 方式 B — 使用通用技能命令行安装

需要 **Node.js 22.20 及以上版本**（`vercel-labs/skills`）。默认安装到当前项目目录；如需在所有项目中全局可用，可追加 `-g` 参数：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

> **提示：** 如需查看命令行自建市场、`gh skill install`、压缩包图形上传或手动脚本安装的完整分步示例，请参阅[各安装方式分步使用示例](docs/zh/install/methods-examples.md)与对应软件独立指南。仅通过 `npx skills add` 安装时，提供的是通用技能规范与本地校验脚本，不自动附带特定软件的原生插件扩展。

### 安装后用一句话启动研究

```text
帮我在最优传输领域寻找一个有研究价值、计算资源可控的课题，
以 ICML 为目标，采用 review-on-demand 模式推进。
```

*（以上仅为调用示例，用于展示领域、期刊风格与监督模式的自动匹配，不代表承诺自动产出达到 ICML 录用标准的论文。你也可在句中直接指定本地或会议 LaTeX 模板；缺失的 Python 包会自动装入工作区隔离的 `<workspace>/.venv`，涉及系统包管理器或联网拉取模板时会先向你确认一次。）*

你也可以不调用外部大模型，直接用简洁的本地命令行体验路由推断与进度审查（运行一次 `pip install -e .` 即可全局使用 `easyaris` 或 `ar`，详见[命令行指南](docs/zh/cli-guide.md)）：

```bash
./easyaris infer "帮我在最优传输方向找一个可控课题，目标 ICML。" --brief
./easyaris report ./tests/fixtures/smoke_math_project
```

**常用软件指南：** [Claude Code](docs/zh/install/claude-code.md) · [Codex](docs/zh/install/codex.md) · [Antigravity](docs/zh/install/antigravity.md) · [Cursor / Grok Build](docs/zh/install/cursor.md) · [Gemini CLI](docs/zh/install/gemini-cli.md) · [Qoder / Qoder CN](docs/zh/install/qoder-cn.md) · [WorkBuddy / CodeBuddy](docs/zh/install/workbuddy.md) · [TRAE](docs/zh/install/trae.md) · [全部 20 款软件指南](docs/zh/install/README.md)

---

<!-- section:examples -->
<a id="examples"></a>
## 看看实际效果

下图为**本地工具链实测演示**，全部输出均由本机直接运行 `ar_cli.py` 对仓库校验样例生成，真实展示模式推断、校验阻断、全工作区核验与哈希清单输出（并非外部大模型端到端自主产出的论文实跑记录）：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/walkthrough-zh-dark.png">
  <img src="assets/readme/walkthrough-zh-light.png" alt="本地工具链四步实测演示：一句话模式推断、忽略虚构高分并阻断未证定理、工作区全量校验通过以及 SHA-256 清单输出" width="100%">
</picture>

### 可本地复现的离线校验样例

运行 `pytest tests/test_e2e_replay_gates.py -v` 即可本地复现：

| 样例 | 范式 | 验证内容 | 仓库路径 |
| :--- | :--- | :--- | :--- |
| **负结果阻断样例** | 理论证伪 | 当 `CLM-002` 未证明且被反例 `f(x)=x^2` 证伪时，忽略虚构高分评语并阻断 `WRITE_MODULAR`，直至降级为 `negative_result`。 | [replay_negative_gate](tests/fixtures/replay_negative_gate/README.md) |
| **数学推导烟测** | 精确数学 | 通过结论、引用（`lasserre2001global`、`lorentz1986bernstein`）与哈希归档校验，输出 `claim_evidence.md`、`limitations.md`、`disclosure.md` 与 `manifest.json`。 | [smoke_math_project](tests/fixtures/smoke_math_project/release/README.md) |
| **假设过期传播** | 依赖追踪 | 上游假设变动后自动向关联下游传播 `stale: true`，并在重新核验前阻止起草。 | [replay_stale_claim](tests/fixtures/replay_stale_claim/README.md) |

*（以上均为本地校验样例，未宣称包含外部大模型端到端论文实跑；后续有经授权的完整实跑与分工记录将单独链接。）*

---

<!-- section:workflow -->
<a id="workflow"></a>
## 工作原理

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/workflow-zh-dark.png">
  <img src="assets/readme/workflow-zh-light.png" alt="EasyARIS 双层工作流架构图：上层智能体按阶段推进并含回退与三种诚实结局，下层本地 Python 校验工具负责状态、结论、哈希与去偏检查" width="100%">
</picture>

EasyARIS 采用由 `scripts/state_manager.py` 约束的 **12 状态工作流**（11 个活跃阶段 + 终态 `STOP`）：

- **主路径：** `INIT` -> `SCOUT` -> `SELECT` -> `SPECIFY` -> `RED_TEAM` -> `EXECUTE` -> `VERIFY` -> `DECIDE` -> `WRITE_MODULAR` -> `POLISH_WHOLE` -> `PACKAGE` -> `STOP`。
- **回退修订：** `RED_TEAM` 与 `DECIDE` 可在定义漏洞、假设过强或实验失败时退回 `SPECIFY`、`SCOUT` 或 `EXECUTE`；写作阶段发现漂移可退回 `VERIFY` 或 `DECIDE`。
- **三种结局：** 通过校验的初稿（`verified_draft`）、阴性结果报告（`DECIDE -> PACKAGE -> STOP`，`negative_result`），或预算耗尽与未解决阻塞时正常中止（`-> STOP`，`incomplete_budget_stop`）。
- **分工边界：** 智能体负责文献调研、推导与代码；本地脚本负责状态流转、引用核查、依赖过期传播、SHA-256 完整性与去偏打包。独立盲审隔离取决于所用软件是否支持独立子代理或非交互命令行——同上下文自审不等价于独立同行评议。

完整状态规范：[工作流状态机规范](skills/autoresearch/references/workflow-state-machine.md)（英文）。

---

<!-- section:modes -->
<a id="modes"></a>
## 选择研究方式

每次研究由**三个独立维度**组合，可一句话自动推断，也可手动指定：

### 1. 你可以从哪里开始研究？（`entry_mode`）

| 研究起点 | 参数标识 | 输入举例 | 智能体优先执行的工作 |
| :--- | :--- | :--- | :--- |
| **学科领域** | `domain-driven` | 人工智能 | 探索方向与课题，先筛查可行性与基线再收敛。 |
| **研究方向** | `direction-driven` | 多模态大模型 | 直接在该方向内梳理切入点明确的开放课题。 |
| **具体课题** | `topic-driven` | 视觉幻觉 | 提出 2 至 4 个竞争方案并做早期证据检验。 |
| **具体方案** | `idea-driven` | 跨模态一致性门控 | 直接核查新颖性与简单基线，随后定型预审。 |

### 2. 人类参与程度（`mode`）

- **引导式（`guided`）：** 选题后、重大转向或淘汰分支前、打包前暂停等待确认。
- **按需审查（`review-on-demand`，默认）：** 自主推进并写入 `checkpoints/CP_*.md` 摘要，随时可介入。
- **自主式（`autonomous`）：** 在预设预算上限（`max_rounds`、`max_wall_seconds`、`max_execution_runs`）内推进，遇上限、权限请求或外部阻塞即停止；绝不自动投稿。

### 3. 方案推进策略（`progression_mode`）

| 推进策略 | 参数标识 | 候选分支管理（`ar_cli.py track`） |
| :--- | :--- | :--- |
| **单一深入** | `focused` | 锁定单一分支（`TRK-001`）持续深入。 |
| **多方案筛选** | `multi-candidate` | 探索多方案并按早期证据淘汰弱分支（仅支持并发子代理的软件才真正并行）。 |
| **探索后聚焦** | `adaptive` | 早期多路探索并淘汰弱项，再集中预算攻克最强分支。 |
| **多课题维护** | `portfolio` | 在 `tracks/<track-id>/` 下维护多个独立子项目与归档。 |

详细规则与示例：[使用模式与学科目录](docs/zh/modes-and-domains.md) · [快捷提示词示例](examples/quickstart_prompts_zh.md)。

---

<!-- section:domains -->
<a id="domains"></a>
## 内置研究指南

内置 **24 个学科风格指南**与 **97 个会议期刊指南**，用于校准验证严谨度、基线与写作规范（并非录用保证）：

- **数学与统计优化：** 数学、算法与学习理论、运筹学与优化、统计与因果推断、数值分析（Annals of Mathematics、STOC、Mathematical Programming、JASA、SINUM）
- **人工智能、系统与计算：** 人工智能、计算机系统、数据库、信息论、程序语言与软工、形式化验证、密码安全、图形学、芯片与体系结构（NeurIPS、ICML、OSDI、SIGMOD、POPL、CAV、CRYPTO）
- **物理与工程：** 理论与计算物理、控制理论、机器人与工程仿真（PRL、IEEE TAC、RSS、ICRA）
- **计算生命与地球科学：** 化学与材料、生物与医学、神经科学、地球与空间科学（JCTC、Nature Methods、PLOS Comp. Biol.、JAMES）
- **经济与社会科学：** 计算经济与博弈、计算金融、计算社会科学（ACM EC、Mathematical Finance、PNAS）

完整目录与手动扩展见 [使用模式与学科目录](docs/zh/modes-and-domains.md)。未内置学科会在 `<workspace>/.autoresearch/custom_registry/` 生成起步模板（非专家校准保证；湿实验、专有临床数据与大型求解器仍依赖研究者与外部环境）。

**订阅与费用：** 优先复用已有 AI 软件订阅，不强制单独接入推理 API；但订阅额度、额外检索接口、算力、数据集、求解器与 LaTeX 工具仍可能产生费用或安装需求。

---

<!-- section:verification -->
<a id="verification"></a>
## 不只生成内容，更管理证据

- **引用可追溯：** 正文引用核对 `literature/ledger.jsonl`；未核验引用会被标记，定理级对比须达 `verified_full_text`。
- **结论状态分立：** `claims/ledger.jsonl` 分离理论状态（`conjectured`、`draft_proof`、`argument_reviewed`、`formally_checked`、`refuted`）与实验状态（`untested`、`smoke_passed`、`supported_finite`、`failed`、`blocked`），上游假设变更自动传播 `stale: true`。
- **实验哈希锁定：** `ar_cli.py seal create/verify` 记录 `runs/<run-id>/` 的 SHA-256 哈希以检测篡改；哈希仅证**文件完整**，不证结论正确。
- **反例与盲审去偏：** `handoff_builder.py` 自动剥离自夸与模拟打分；智能体审查不替代同行评议。
- **严格阶段门控：** 存在未解决阻塞（`blocker`）、过期结论（`stale`）、未证定理晋级或哈希异常时，`state_manager.py` 阻断 `WRITE_MODULAR` 与 `PACKAGE`。
- **诚实中止：** `negative_result` 与 `incomplete_budget_stop` 均为合法产出。

人类研究者对成果新颖性、正确性与投稿合规负最终责任，EasyARIS 绝不自动投稿。详见 [科研诚信规范](docs/zh/research-integrity.md)。

---

<!-- section:install -->
<a id="install"></a>
## 安装与兼容性

支持 **20 款主流 AI 编程软件家族**直接从本 GitHub 仓库安装（无需官方审核）。每款软件请**只选一种**方式以免重复。

**验证边界：** 本地 Python 工具、22 份根目录 JSON 清单与 Hermes / OpenCode / Gemini 适配、以及 `install.sh` / `install.ps1` 均已本地验证。隔离容器内未安装第三方软件，因此**下方 20 款软件均为“清单与安装器已校（未本地实测）”**，未宣称真实端到端实测通过。

| 软件 | 命令行 | 指南 | 验证状态 |
| :--- | :--- | :--- | :--- |
| **Claude Code** | `claude` | [安装](docs/zh/install/claude-code.md) | 清单与安装器已校 |
| **Codex（桌面 / 命令行 / 编辑器）** | `codex` | [安装](docs/zh/install/codex.md) | 清单与安装器已校 |
| **Antigravity** | `agy` | [安装](docs/zh/install/antigravity.md) | 清单与安装器已校 |
| **Cursor / Grok Build 桌面端** | `cursor-agent` | [安装](docs/zh/install/cursor.md) | 清单与安装器已校 |
| **Gemini CLI** | `gemini` | [安装](docs/zh/install/gemini-cli.md) | 清单与安装器已校 |
| **GitHub Copilot CLI** | `copilot` | [安装](docs/zh/install/github-copilot.md) | 清单与安装器已校 |
| **WorkBuddy / CodeBuddy CLI** | `codebuddy` | [安装](docs/zh/install/workbuddy.md) | 清单与安装器已校 |
| **TRAE / TRAE CLI** | `traecli` | [安装](docs/zh/install/trae.md) | 清单与安装器已校 |

<details>
<summary>展开查看全部 20 款软件家族、其他通用命令行安装与卸载方法</summary>

| 软件 | 命令行 | 指南 | 验证状态 |
| :--- | :--- | :--- | :--- |
| **Devin CLI** | `devin` | [安装指南](docs/zh/install/devin.md) | 清单与安装器已校（未本地实测） |
| **Factory Droid** | `droid` | [安装指南](docs/zh/install/factory-droid.md) | 清单与安装器已校（未本地实测） |
| **Grok Build CLI** | `grok` | [安装指南](docs/zh/install/grok-build.md) | 清单与安装器已校（未本地实测） |
| **Kimi Code** | `kimi` | [安装指南](docs/zh/install/kimi-code.md) | 清单与安装器已校（未本地实测） |
| **OpenCode** | `opencode` | [安装指南](docs/zh/install/opencode.md) | 清单与安装器已校（未本地实测） |
| **Pi** | `pi` | [安装指南](docs/zh/install/pi.md) | 清单与安装器已校（未本地实测） |
| **Qwen Code** | `qwen` | [安装指南](docs/zh/install/qwen-code.md) | 清单与安装器已校（未本地实测） |
| **Hermes Agent** | `hermes` | [安装指南](docs/zh/install/hermes.md) | 清单与安装器已校（未本地实测） |
| **Muse** | `muse` | [安装指南](docs/zh/install/muse.md) | 清单与安装器已校（未本地实测） |
| **DeepSeek Harness** | `dsh` | [安装指南](docs/zh/install/dsh.md) | 清单与安装器已校（未本地实测） |
| **Qoder 国际版** | `qoder` | [安装指南](docs/zh/install/qoder.md) | 清单与安装器已校（未本地实测） |
| **Qoder CN 国内版** | `qodercn` | [安装指南](docs/zh/install/qoder-cn.md) | 清单与安装器已校（未本地实测） |

其他跨软件通用安装与卸载方式：

```bash
# 通过 GitHub CLI 安装（需 gh v2.90 及以上版本）
gh skill install Ferry1231/EasyARIS autoresearch --scope user

# 使用本仓库跨平台通用脚本（支持复制、软链接、卸载与导出压缩包）
./install.sh --software claude-code --scope global --install-plugin
./install.sh --software claude-code --scope global --uninstall
./install.sh --export-zip ./autoresearch-skill.zip
```

完整 7 种安装方式与兼容性详情见 [中文安装中心](docs/zh/install/README.md) · [软件兼容性说明](docs/zh/compatibility.md)。

</details>

---

<!-- section:docs -->
<a id="docs"></a>
## 文档索引

- **[命令行使用与阶段审查指南](docs/zh/cli-guide.md)** — `easyaris` 简洁命令、进度审阅面板、模板与虚拟环境配置
- **[中文安装中心](docs/zh/install/README.md)** — 20 款软件家族与 7 种自建安装方式汇总 · [分步使用示例](docs/zh/install/methods-examples.md)
- **[软件兼容性说明](docs/zh/compatibility.md)** — 各软件安装形态、能力边界与验证状态
- **[使用模式与学科目录](docs/zh/modes-and-domains.md)** — 三维研究配置与 24 × 97 学科会议指南
- **[科研诚信与披露规范](docs/zh/research-integrity.md)** — 证据校验、去偏审查与人类作者责任
- **[出版级科研配图美学指南](docs/zh/figure-aesthetics-guide.md)** — 矢量绘图与图表审美规范
- **[分节起草与统稿写作指南](docs/zh/section-by-section-writing.md)** — 模块化写作与一致性检查
- **[快捷提示词与扩展示例](examples/README_ZH.md)** · **[自定义学科模式示例](examples/custom_mode_example/README_ZH.md)**
- **[视觉资产源文件与字体说明](assets/readme/sources/README.md)**（英文） — 源码复现与开源字体许可

---

<!-- section:contributing -->
<a id="contributing"></a>
## 贡献与开源协议

欢迎通过 GitHub Issue 与 Pull Request 补充各软件的真实端到端运行日志、改进学科风格指南或完善校验脚本。提交前请在本地运行完整测试套件（涵盖模式校验、清单与链接校验及双语同步检查）：

```bash
pytest -v
python3 -m unittest discover -s tests -v
```

本项目基于 **MIT 开源协议** 发布，详见 [LICENSE](LICENSE)。
