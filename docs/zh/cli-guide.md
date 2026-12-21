# EasyARIS 命令行使用指南

[英文版](../cli-guide.md) | **中文版**

EasyARIS 本地命令行工具仅依赖 **Python 3.10 及以上版本标准库**，负责一句话路由推断、工作区初始化、会议 LaTeX 模板绑定、工作区隔离 `.venv` 自动配置、阶段进度与产出审查、人工反馈记录、门控校验、可复现实验运行记录以及最终发布打包。

---

## 一、三种启动方式（越靠前越简洁）

| 方式 | 调用形式 | 适用场景 |
| :--- | :--- | :--- |
| **1. 全局短命令（推荐）** | `easyaris ...` 或 `ar ...` | 在克隆后的仓库根目录执行一次 `pip install -e .`（或 `pipx install .` / `uv tool install .`），即可在任意目录直接调用 `easyaris` 或 `ar`。 |
| **2. 仓库根目录免安装入口** | `./easyaris ...`（macOS / Linux）或 `easyaris.cmd ...`（Windows） | 克隆仓库后无需执行 `pip install`，直接缩短冗长脚本路径。 |
| **3. 技能目录直跑脚本** | `python3 <skill_dir>/scripts/ar_cli.py ...` | 仅安装了 `skills/autoresearch/` 技能目录时，在任意 AI 编程软件内直接调用。 |

### 自动识别当前工作区（不必反复输入 `-w`）

全部日常高频工作区命令（`lit`、`config`、`report`、`peer-review`、`revise`、`review-loop`、`review`、`status`、`pause`、`resume`、`check`、`validate`、`env`、`template`、`tracks`、`audit`、`tidy`、`pack`、`release`）均按以下顺序自动定位目标目录（底层控制器 `state`、`track`、`handoff` 需显式传 `--workspace <目录>`）：
1. 显式传入的位置路径，或 `-w <目录>` / `--workspace <目录>`；
2. 环境变量 `EASYARIS_WORKSPACE`；
3. 当前目录 `.` 或向上最近包含 `.autoresearch/state.json`（或旧版 `state.json`）的父目录。

进入研究目录（例如 `cd ./research_workspace`）后，直接输入 `easyaris lit brief`、`easyaris config`、`easyaris report`、`easyaris peer-review`、`easyaris check`、`easyaris tidy --check`、`easyaris pack --tidy`、`easyaris pause`、`easyaris review "..."` 即可。

---

## 二、日常高频命令速查表

| 目标 | 简洁命令 | 作用说明 |
| :--- | :--- | :--- |
| **预览一句话推断结果** | `easyaris infer "帮我在最优传输方向找可控课题，目标 ICML。"` | 自动推断研究起点、监督模式、推进策略、学科、会议与模板（追加 `--brief` 只输出单行摘要）。 |
| **一句话启动并建环境** | `easyaris start "研究大模型 KV Cache 压缩，面向 ICML，用 ./icml.zip 模板"` | 按标准 **Layout v2.0**（6 大清晰顶层目录 + `.autoresearch/`）初始化 `./research_workspace`（可用 `-w` 指定目录）、自动分离无会议偏置的研究上下文与隔离的会议上下文、生成独立检索提示文件 `process/literature/search/retrieval_brief.md`、绑定模板并配置 `<ws>/.venv`。 |
| **独立文献检索与偏置审计** | `easyaris lit brief` / `easyaris lit audit` | 生成不含目标会议与主观偏置的独立检索提示文件（支持 8 个逻辑角色：`search_planner`、`literature_scout`、`cross_domain_scout`、`paper_reader`、`novelty_reviewer`、`citation_verifier`、`research_strategist`、`venue_analyst`）、按 DOI/arXiv/标题自动去重与版本关联（`lit add-paper`/`lit dedup`）、定量审计会议集中度（`R_target`、`R_largest`、`H_venue` 与检索式偏置）及饱和状态，并支持研究假设改动后定向刷新过期创新性结论（`lit update-spec`）。 |
| **查看 / 修改运行参数** | `easyaris config --review-rounds 5 --review-panel standard --mode guided` | 随时查看或修改审修轮数（`--review-rounds`）、并行审稿面板预设（`--review-panel standard\|deep\|single`）、总轮数（`--max-rounds`）、实验次数（`--max-runs`）、时长上限（`--max-hours` / `--max-wall-seconds`）、监督模式（`--mode`）、研究起点（`--entry-mode`）、推进策略（`--progression`）、学科/会议（`--domain` / `--venue`）与页数上限（`--page-limit`），自动同步 `.autoresearch/state.json`、`tracks.json`、`loop_state.json` 与 `research.yaml`。 |
| **审查当前进度与产出** | `easyaris report` | 输出人类可读的 Markdown 审阅面板：12 阶段进度条、Layout v2.0 目录整洁状态、预算余量、门控 `G0`–`G7`、分支评分、文献/结论/证明/实验/审稿/修订与多轮循环状态及阻塞项（支持 `--save` 与 `--json`）。 |
| **并行多视角独立审稿** | `easyaris peer-review` | 自动路由到当前学科与目标会议/期刊的审稿标准，审计完整项目产出、自动生成**多性格倾向并行盲审包**（`standard` 为 3 视角、`deep` 为 4 视角），支持反平均汇总与分歧矩阵输出（`process/review/reviews/PEER_REV-*.md`）。 |
| **全项目修订（三种模式）** | `easyaris revise --mode internal` | 面向**整个研究项目**（问题设定、文献、证明、实验基线、代码运行、论文图表）修订：支持 `(a) internal`、`(b) external-prompt`、`(c) external --file <文件>`（内置结构化 Markdown 与表格解析器）。 |
| **自动多轮审修循环** | `easyaris review-loop start` | 默认 **5 轮**（可用 `easyaris config --review-rounds <N>` 修改默认轮数），轮内接入并行多视角独立审稿、严禁仅凭确定性预检就在首轮误判早停，每轮结束后输出审稿报告，支持 `record-panel`、`continue` 或 `stop`。 |
| **记录人工审查与打回** | `easyaris review "收紧定理 2 的前置假设" -a revise` | 将人工意见结构化写入 `process/review/reviews/HUMAN_REV-*.json` 并写检查点；支持 `-a note`、`approve`、`revise`、`pause` 或 `backtrack --to <状态>`。 |
| **查看简洁状态摘要** | `easyaris status` | 输出 JSON 续跑摘要（当前状态、剩余预算、阻塞数量与合法下一状态）。 |
| **随时暂停 / 恢复** | `easyaris pause "先核对推导"` / `easyaris resume` | 在磁盘状态上安全挂起或恢复推进。 |
| **全量校验与过期传播** | `easyaris check` | 执行 `validate --propagate-stale`，核查结论依赖、文献引用、审稿记录、可复现实验运行记录与目录整洁度。 |
| **补齐工作区 `.venv`** | `easyaris env` | 在 `<ws>/.venv` 内自动安装缺失的第一层 Python 科学计算包；用 `easyaris env --plan` 仅预览不改动磁盘。 |
| **绑定 / 查看会议模板** | `easyaris template apply ./icml.zip` / `easyaris template inspect` | 接入本地压缩包/目录/单文件或会议起步模板；远程链接必须带 `--allow-network`。 |
| **查看候选分支对比** | `easyaris tracks` | 列出所有活跃、晋级与淘汰的研究分支及客观评分。 |
| **审计 LaTeX 论文稿** | `easyaris audit` | 检查表题位置、代码标识符泄露、未核验引用、编译日志、段落孤行（自动过滤独立 PDF 页脚页码）与页数限制。 |
| **整理与体检目录规范** | `easyaris tidy --check` / `easyaris tidy --clean-build` | 体检工作区目录整洁度（`--strict`）、预览（`--dry-run`）或执行旧版 v1 -> v2 无损迁移、收纳散落 `tmp/` 与 `plot_data/`、清理编译残留并刷新工作区 `README.md`（别名：`organize`）。 |
| **一键整理并打包成果** | `easyaris pack --tidy` | 自动清理杂物、组装标准化分类结果目录 `release/{paper,code,proofs,results,reports,README.md,manifest.json}` 并导出便携 `release/<项目ID>_deliverables.zip`（加 `--include-process` 可一并归档 `process/`；别名：`package`）。 |
| **仅生成分类发布目录** | `easyaris release` | 刷新分类结果目录 `release/`（`paper/`、`code/`、`proofs/`、`results/`、`reports/`、`README.md`、`manifest.json`），默认不打包压缩包（加 `--zip` 可同步导出压缩包）。 |
| **检查与更新技能版本** | `easyaris update --check` / `easyaris update --all-installed` | 对比本地已安装版本与 GitHub 最新提交（支持 `--ref` 或离线 `--source`），原子刷新全部 23 款软件的技能副本，并可加 `--export-zip` 生成最新图形上传压缩包。 |

---

## 三、阶段中途审查进度与人工介入流程

无论处于哪一个研究阶段，都无需翻看冗长聊天记录，直接从磁盘审查真实产出并写入指令：

```bash
# 1. 一键查看 12 阶段进度、预算、门控、候选分支、结论与实验产出清单
easyaris report

# 将当前审阅面板保存为 checkpoints/REPORT_latest.md
easyaris report --save

# 2. 审查通过并放行（若当前处于暂停态会自动解除暂停）
easyaris review "选题与基线方案合理，可以继续推进。" -a approve

# 3. 提出修改意见（追加 --severity blocker 可在未解决前阻断进入写作阶段）
easyaris review "补充真实轨迹上的强基线对比后再推进。" -a revise --severity blocker --claim CLM-002

# 4. 临时暂停以便深入核对推导或实验数据
easyaris review "先暂停，我人工复核引理 1 的证明边界。" -a pause

# 5. 定向打回到允许的早期阶段（自动写入审查单、决策记录与检查点）
easyaris review "请把定理 1 的适用范围收窄到 Lipschitz 核。" -a backtrack --to SPECIFY
```

每次执行 `easyaris review` 都会生成符合校验规范的 `reviews/HUMAN_REV-*.json`（标记 `reviewer_role: "human_researcher"` 与 `simulated_score_disallowed: true`），并同步写入 `events.jsonl` 与 `checkpoints/`，确保换新会话后智能体依然严格遵守你的审查意见。

---

## 四、并行多视角独立审稿、全项目修订与多轮审修循环

### 4.1 内外双层并行多性格审稿面板（内循环 `handoff panel` 与外循环 `peer-review`）

无论是研究内循环（`RED_TEAM` / `VERIFY` 阶段，由 `easyaris handoff panel` + `handoff aggregate` 驱动）还是终稿级外循环独立审稿（`easyaris peer-review` 与 `easyaris review-loop`），系统默认均会派出**职责一致、性格倾向互补**的多位并行审稿人同时独立盲审：
- `adversarial_skeptic`（形式严谨 / 反例怀疑派）：默认先假设定理、边界与常数存在漏洞，优先构造极小反例、边界退化与隐藏正则性假设缺口；
- `empirical_pragmatist`（实证压力测试派）：重点质疑弱基线、算力与调参不公平、数据泄露、随机种子稳定性、缺失消融与代码复现；
- `novelty_positioning_referee`（跨领域查新与定位派）：检查相近学科期刊与预印本是否已有等价解法，严查单一会议检索隧道视野与夸大泛化；
- `constructive_strategist`（建设性严审策略派，`--panel deep` 启用）：坚持完全相同的严格门槛，绝不软化阻塞项，同时定位最小决定性修复路径与符号/图表一致性问题。

**反平均汇总原则：** 只要有任意一位审稿人给出了有证据支撑的 `blocker` 或 `major` 问题，汇总阶段绝不通过“少数服从多数”将其稀释或否决，并在报告中单列**审稿人分歧与独有捕获矩阵**；且仅靠本地确定性预检只会输出 `pending_panel_review`，绝不会直接签发 `pass`。

```bash
# 内循环（RED_TEAM / VERIFY）：生成并行多视角盲审包并反平均汇总
easyaris handoff panel --role critical_reviewer --round 1 --preset standard
easyaris handoff aggregate --round 1 --files process/review/reviews/REV-r01-adversarial_skeptic.json,process/review/reviews/REV-r01-empirical_pragmatist.json,process/review/reviews/REV-r01-novelty_positioning_referee.json

# 外循环独立同行评议：自动路由学科/会议标准并生成并行多视角盲审包
easyaris peer-review                                      # 默认 standard（3 视角并行）
easyaris peer-review run --panel deep --venue osdi        # 启用 4 视角深度面板
easyaris peer-review rubric                               # 查看当前自动路由后的审稿细则

# 按单视角或整组批量写入审稿结果，自动生成分歧汇总与更新审稿报告
easyaris peer-review record --review-id PEER_REV-001 --persona adversarial_skeptic --issues-file ./skeptic.json
easyaris peer-review record --review-id PEER_REV-001 --panel-file ./panel_results.json
```

执行后自动产出：
- 去偏盲审包与并行多视角分包：`process/review/reviews/packets/PEER_REV-001_packet.md`、`PEER_REV-001_panel/<persona>.md` 与 `panel_manifest.json`
- 结构化审稿单：`process/review/reviews/PEER_REV-001.json`
- 含多视角汇总与分歧矩阵的审稿报告：`process/review/reviews/PEER_REV-001_report.md`

### 4.2 全项目修订（`revise`）—— 三种模式

修订面向**整个研究项目**，严格按上游到下游顺序分层排期（`problem_scope` 问题设定 -> `literature` 文献 -> `theory_proofs` 理论证明 -> `experiments_baselines` 实验基线 -> `code_runs` 代码与实验运行 -> `manuscript_figures` 论文与图表），而不仅修改论文文字：

```bash
# 模式 a：直接使用内部独立审稿结果（功能 1）对整个项目生成修订计划并可自动回退阶段
easyaris revise --mode internal --review-id PEER_REV-001 --apply-backtrack

# 模式 b 第 1 步：导出可直接发给任意外部大模型的独立审稿提示词
easyaris revise --mode external-prompt
# -> 生成 process/review/reviews/external_prompts/EXT_PROMPT-001.md

# 模式 b 第 2 步 & 模式 c：将外部模型的审稿意见（JSON 或结构化 Markdown/表格）直接导入并驱动全项目修订
easyaris revise --mode external --file ./external_model_review.md --model "外部审稿模型" --apply-backtrack
# 也可直接粘贴文本：
easyaris revise --mode external --text "严重问题：定理 2 缺少紧致性假设；主要问题：需要补充多种子强基线对比"

# 完成上游项目修订与论文同步后，标记修订完成并触发全量校验与过期传播：
easyaris revise complete --revision-id REVISION-001 --summary "补全引理 2 证明、新增记录实验 run_004 并同步论文" --resolve-all
```

### 4.3 可配置多轮审修循环（`review-loop`）

默认执行 **5 轮**并启用 **`standard` 3 视角并行面板**（可随时通过 `easyaris config --review-rounds <N> --review-panel standard|deep|single` 调整）。系统内置**防误早停护栏**：仅跑完确定性预检（`pending_panel_review`）绝对不会在第 1 轮自动判为 `converged`；即使显式传入 `--stop-on-pass`，也必须同时满足“全部定性面板审稿人已提交意见”、“达到最低轮数要求（`--stop-on-pass` 下多轮默认至少 2 轮，可用 `--min-rounds` 调整）”、“阻塞项、主要问题与次要问题全部清零”后才会提前收敛：

```bash
# 可选：修改当前工作区的默认轮数与并行面板预设
easyaris review-loop config --default-rounds 5 --panel deep

# 启动多轮审修循环（默认使用工作区默认轮数，也可用 --rounds N / --panel 覆盖）
easyaris review-loop start --rounds 5

# 将当前轮次的并行多视角审稿意见写回循环，自动刷新本轮报告与修订计划
easyaris review-loop record-panel --panel-file ./round1_panel.json

# 随时查看当前轮次、剩余轮数、面板状态、各轮审稿报告与修订计划
easyaris review-loop status

# 完成本轮全项目修订后，继续进入下一轮并生成新一轮审稿报告
easyaris review-loop continue --summary "已修复定理 2 证明漏洞并补跑消融实验 run_003" --resolve-all

# 若对当前版本满意，随时手动停止剩余轮数（自动输出 process/review/reviews/LOOP-001_FINAL_SUMMARY.md）
easyaris review-loop stop --reason "第 2 轮结束后阻塞项与主要问题已全部清零"
```

---

## 五、一句话会议模板与分层环境自动配置

### 会议 / 期刊 LaTeX 模板绑定

可在 `easyaris start "..."` 句中直接指定，也可随时通过 `easyaris template apply` 切换或检查：

```bash
# 本地压缩包、目录或 .tex/.cls/.sty 文件（自动解包接入，内置路径穿越防护）
easyaris template apply ./icml2026_template.zip

# 指定会议或宏包类名（本机 kpsewhich 命中则直接套用，缺失则生成同单双栏与页数的起步模板）
easyaris template apply IEEEtran

# 远程模板链接：绝不静默下载，需用户一次性确认后带 --allow-network 执行
easyaris template apply https://example.org/neurips2026.zip --allow-network

# 查看当前已绑定模板清单与扫描到的文件
easyaris template inspect
```

### 两层环境自动补齐策略

EasyARIS 在降低门槛的同时严格守住系统权限边界：

- **第一层（工作区 `.venv` 内默认自动安装）：** `easyaris env` 与 `easyaris start` 仅在隔离目录 `<workspace>/.venv` 内创建环境（优先 `uv`，否则 `python3 -m venv`），按当前学科自动安装 `numpy`、`scipy`、`matplotlib`、`pytest` 及所需学科包（`sympy`、`cvxpy`、`z3-solver`、`pandas`）；若本机无 `pdftoppm`，自动补装 `pypdfium2` 与 `pillow` 完成免管理员权限的 300 DPI 图像质检，绝不改动系统全局 Python。
- **第二层（系统级包管理器永远先问一次）：** 涉及 `sudo`、`apt`、`brew`、`winget`、TeX Live、`tectonic` 或 Poppler 的系统安装命令绝不静默执行，可随时运行以下命令查看针对当前操作系统的精确确认清单：

```bash
easyaris env --plan
```

---

## 六、进阶与底层子命令完整参考

原有全部底层命令与参数均保持 100% 向下兼容（通过 `easyaris`、`ar`、`autoresearch-kit`、`./easyaris` 或 `python3 skills/autoresearch/scripts/ar_cli.py` 调用效果一致）：

| 命令 | 用途 | 常用示例 |
| :--- | :--- | :--- |
| `init` | 使用完整显式参数初始化工作区（`--domain`、`--venue`、`--entry-mode`、`--mode`、`--progression`、`--template`、`--auto-setup-venv`） | `easyaris init -w ./ws --domain mathematics --venue annals-of-mathematics` |
| `probe` | 探测操作系统、硬件、TeX、求解器及 Python / `.venv` 能力 | `easyaris probe --workspace ./ws` |
| `catalog` | 浏览 24 学科与 97 会议目录，或注册跨项目自定义风格 | `easyaris catalog list-domains` / `easyaris catalog list-venues --domain computer-systems` |
| `track` | 完整候选分支生命周期管理（`add`、`score`、`prune`、`focus`、`init-subproject`、`status`） | `easyaris track add --workspace ./ws --title "稀疏平方和上界"` |
| `state` | 底层状态机控制（状态转移、门控标记、运行计数、决策与检查点） | `easyaris state transition --workspace ./ws --to SCOUT` |
| `validate` | 细粒度校验账本、引用、审稿记录与实验运行记录（`--propagate-stale`、`--fail-on-stale`） | `easyaris validate ./ws --propagate-stale --fail-on-stale` |
| `run` | 记录或校验可复现实验运行清单（`run_manifest.json`） | `easyaris run record --run-dir ./ws/runs/run_001 --command "python3 src/eval.py"` / `easyaris run check --run-dir ./ws/runs/run_001` |
| `handoff` | 生成去偏盲审数据包（自动剥离自夸与模拟打分） | `easyaris handoff build --workspace ./ws --role critical_reviewer --round 1` |
| `fig-render` | 编译 TikZ `.tex`（`pdflatex` / `tectonic`）或运行 Matplotlib `.py`（自动优先 `.venv`）并输出 300 DPI 质检图（`pdftoppm` / `pypdfium2`） | `easyaris fig-render --input ./ws/manuscript/figures/fig1.tex --pass-index 1` |
| `paper-audit` | `audit` 别名，支持单独传入 `--tex` / `--bib` / `--log` / `--pdf` 审计 | `easyaris paper-audit ./ws` |

---

## 七、相关文档

- [使用模式与 24 × 97 学科目录](modes-and-domains.md)
- [中文安装中心（23 款软件 · 7 种方式）](install/README.md)
- [各安装方式分步使用示例（提示词 / 命令行 / 压缩包上传 / 手动）](install/methods-examples.md)
- [科研诚信与 AI 辅助披露规范](research-integrity.md)
- [出版级科研配图美学指南](figure-aesthetics-guide.md)
- [分节起草与统稿写作指南](section-by-section-writing.md)
