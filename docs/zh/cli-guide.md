# EasyARIS 命令行使用指南

[英文版](../cli-guide.md) | **中文版**

EasyARIS 本地命令行工具仅依赖 **Python 3.10 及以上版本标准库**，负责一句话路由推断、工作区初始化、会议 LaTeX 模板绑定、工作区隔离 `.venv` 自动配置、阶段进度与产出审查、人工反馈记录、门控校验、SHA-256 实验封印以及最终发布打包。

---

## 一、三种启动方式（越靠前越简洁）

| 方式 | 调用形式 | 适用场景 |
| :--- | :--- | :--- |
| **1. 全局短命令（推荐）** | `easyaris ...` 或 `ar ...` | 在克隆后的仓库根目录执行一次 `pip install -e .`（或 `pipx install .` / `uv tool install .`），即可在任意目录直接调用 `easyaris` 或 `ar`。 |
| **2. 仓库根目录免安装入口** | `./easyaris ...`（macOS / Linux）或 `easyaris.cmd ...`（Windows） | 克隆仓库后无需执行 `pip install`，直接缩短冗长脚本路径。 |
| **3. 技能目录直跑脚本** | `python3 <skill_dir>/scripts/ar_cli.py ...` | 仅安装了 `skills/autoresearch/` 技能目录时，在任意 AI 编程软件内直接调用。 |

### 自动识别当前工作区（不必反复输入 `-w`）

所有工作区命令按以下顺序自动定位目标目录：
1. 显式传入的位置路径，或 `-w <目录>` / `--workspace <目录>`；
2. 环境变量 `EASYARIS_WORKSPACE`；
3. 当前目录 `.` 或向上最近包含 `state.json` 的父目录。

进入研究目录（例如 `cd ./research_workspace`）后，直接输入 `easyaris report`、`easyaris check`、`easyaris pause`、`easyaris review "..."` 即可。

---

## 二、日常高频命令速查表

| 目标 | 简洁命令 | 作用说明 |
| :--- | :--- | :--- |
| **预览一句话推断结果** | `easyaris infer "帮我在最优传输方向找可控课题，目标 ICML。"` | 自动推断入口粒度、监督模式、推进策略、学科、会议与模板（追加 `--brief` 只输出单行摘要）。 |
| **一句话启动并建环境** | `easyaris start "研究大模型 KV Cache 压缩，面向 ICML，用 ./icml.zip 模板"` | 初始化 `./research_workspace`（可用 `-w` 指定目录）、自动定制未内置领域、绑定模板并自动配置 `<ws>/.venv`。 |
| **审查当前进度与产出** | `easyaris report` | 输出人类可读的 Markdown 审阅面板：12 阶段进度条、预算余量、门控 `G0`–`G7`、分支评分、文献/结论/证明/实验/审稿清单与阻塞项（支持 `--save` 与 `--json`）。 |
| **记录人工审查与打回** | `easyaris review "收紧定理 2 的前置假设" -a revise` | 将人工意见结构化写入 `reviews/HUMAN_REV-*.json` 并写检查点；支持 `-a note`、`approve`、`revise`、`pause` 或 `backtrack --to <状态>`。 |
| **查看简洁状态摘要** | `easyaris status` | 输出 JSON 续跑摘要（当前状态、剩余预算、阻塞数量与合法下一状态）。 |
| **随时暂停 / 恢复** | `easyaris pause "先核对推导"` / `easyaris resume` | 在磁盘状态上安全挂起或恢复推进。 |
| **全量校验与过期传播** | `easyaris check` | 执行 `validate --propagate-stale`，核查结论依赖、文献引用、审稿记录与 SHA-256 实验封印。 |
| **补齐工作区 `.venv`** | `easyaris env` | 在 `<ws>/.venv` 内自动安装缺失的第一层 Python 科学计算包；用 `easyaris env --plan` 仅预览不改动磁盘。 |
| **绑定 / 查看会议模板** | `easyaris template apply ./icml.zip` / `easyaris template inspect` | 接入本地压缩包/目录/单文件或会议起步模板；远程链接必须带 `--allow-network`。 |
| **查看候选分支对比** | `easyaris tracks` | 列出所有活跃、晋级与淘汰的研究分支及客观评分。 |
| **审计 LaTeX 论文稿** | `easyaris audit` | 检查表题位置、代码标识符泄露、未核验引用、编译日志、孤行与页数限制。 |
| **打包带哈希发布产物** | `easyaris release` | 生成 `release/`（含 `manifest.json`、`claim_evidence.md`、`limitations.md`、`disclosure.md`、`reproduction.md`）。 |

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

## 四、一句话会议模板与分层环境自动配置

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

## 五、进阶与底层子命令完整参考

原有全部底层命令与参数均保持 100% 向下兼容（通过 `easyaris`、`ar`、`autoresearch-kit`、`./easyaris` 或 `python3 skills/autoresearch/scripts/ar_cli.py` 调用效果一致）：

| 命令 | 用途 | 常用示例 |
| :--- | :--- | :--- |
| `init` | 使用完整显式参数初始化工作区（`--domain`、`--venue`、`--entry-mode`、`--mode`、`--progression`、`--template`、`--auto-setup-venv`） | `easyaris init -w ./ws --domain mathematics --venue annals-of-mathematics` |
| `probe` | 探测操作系统、硬件、TeX、求解器及 Python / `.venv` 能力 | `easyaris probe --workspace ./ws` |
| `catalog` | 浏览 24 学科与 97 会议目录，或注册跨项目自定义风格 | `easyaris catalog list-domains` / `easyaris catalog list-venues --domain computer-systems` |
| `track` | 完整候选分支生命周期管理（`add`、`score`、`prune`、`focus`、`init-subproject`、`status`） | `easyaris track add --workspace ./ws --title "稀疏平方和上界"` |
| `state` | 底层状态机控制（状态转移、门控标记、运行计数、决策与检查点） | `easyaris state transition --workspace ./ws --to SCOUT` |
| `validate` | 细粒度校验账本、引用、审稿记录与运行封印（`--propagate-stale`、`--fail-on-stale`） | `easyaris validate ./ws --propagate-stale --fail-on-stale` |
| `seal` | 创建或校验不可变 SHA-256 实验运行封印 | `easyaris seal create --run-dir ./ws/runs/run_001` / `easyaris seal verify --run-dir ./ws/runs/run_001` |
| `handoff` | 生成去偏盲审数据包（自动剥离自夸与模拟打分） | `easyaris handoff build --workspace ./ws --role critical_reviewer --round 1` |
| `fig-render` | 编译 TikZ `.tex`（`pdflatex` / `tectonic`）或运行 Matplotlib `.py`（自动优先 `.venv`）并输出 300 DPI 质检图（`pdftoppm` / `pypdfium2`） | `easyaris fig-render --input ./ws/manuscript/figures/fig1.tex --pass-index 1` |
| `paper-audit` | `audit` 别名，支持单独传入 `--tex` / `--bib` / `--log` / `--pdf` 审计 | `easyaris paper-audit ./ws` |

---

## 六、相关文档

- [使用模式与 24 × 97 学科目录](modes-and-domains.md)
- [中文安装中心（20 款软件 · 7 种方式）](install/README.md)
- [各安装方式分步使用示例（提示词 / 命令行 / 压缩包上传 / 手动）](install/methods-examples.md)
- [科研诚信与 AI 辅助披露规范](research-integrity.md)
- [出版级科研配图美学指南](figure-aesthetics-guide.md)
- [分节起草与统稿写作指南](section-by-section-writing.md)
