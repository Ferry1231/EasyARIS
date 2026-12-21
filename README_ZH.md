<!-- section:hero -->
<p align="right"><a href="README.md">英文版</a> · <strong>简体中文</strong></p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-zh-dark.png">
    <img src="assets/readme/hero-zh-light.png" alt="EasyARIS: Easy Auto-Research In Sleep — 一句话启动低成本端到端全自动科研" width="100%">
  </picture>
</div>

<h1 align="center">EasyARIS: Easy Auto-Research In Sleep</h1>

<p align="center">
  <strong>只靠手头已有的 AI 软件会员，就能低成本跑完一整套端到端自动科研——从一句话出发，自动产出完整论文、可运行代码与实验结果，并通过多轮独立审稿与全项目修订持续打磨。</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-285A46?style=flat-square" alt="MIT 开源协议"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-2B6CB0?style=flat-square" alt="Python 3.10 及以上"></a>
  <a href="skills/autoresearch/SKILL.md"><img src="https://img.shields.io/badge/spec-Agent_Skills-6B46C1?style=flat-square" alt="开放技能规范"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/version-0.3.0-B85D3B?style=flat-square" alt="版本 0.3.0"></a>
  <a href="https://www.zhihu.com/project/detail/30993"><img src="https://img.shields.io/badge/zhihu-AI_Works-0066FF?style=flat-square&logo=zhihu&logoColor=white" alt="知乎 AI Works"></a>
</p>

<p align="center">
  <a href="https://ferry1231.github.io/EasyARIS/?lang=zh"><strong>项目主页</strong></a> ·
  <a href="#news">最新动态</a> ·
  <a href="#quickstart">快速开始</a> ·
  <a href="#commands">常用功能</a> ·
  <a href="#examples">看看实际效果</a> ·
  <a href="#workflow">工作原理</a> ·
  <a href="#docs">文档索引</a>
</p>

- **低成本，有 AI 软件会员就能用：** 不需要再额外买昂贵的模型 API。只要你有 **WorkBuddy**、**Codex**、**Claude Code**、**Antigravity**、**Cursor / Grok Build**、**Qoder**、**ZCode**、**MiniMax Code**、**中国科大词元工坊（USTC TokenWorks）** 或各类命令行工具的会员（共支持 **23 款主流 AI 编程软件**），把 EasyARIS 装进去就能直接开跑。
- **四个研究起点，一句话全自动端到端科研：** 不管你手头只有一个宽泛学科、一个研究方向、一个具体课题，还是已经想好的方案，发一句话就能全自动推进——从查文献、推公式、写代码、跑实验到画出图表、写完完整 LaTeX 论文。
- **产出经得起检验 + 高质量循环审修（Review–Revision Loop）：** 本地纯标准库脚本（`skills/autoresearch/scripts/ar_cli.py`）自动核查引用、证明与可复现实验记录，并内置**默认 5 轮（可自定义）的独立审稿与全项目修订循环**（每轮给出审稿报告，支持引入外部模型审稿，随时手动停止或继续）。

<details>
<summary><strong>欢迎进群交流</strong> · 点击查看 EasyARIS 微信群二维码（1 群已满，请加 2、3 群）</summary>

**提示：交流 1 群已满，请扫描下方 2 群或 3 群二维码入群。** 欢迎提问、分享科研经验或反馈使用问题，点击二维码可放大查看。群码在 2026 年 12 月 23 日前有效。

| 交流 1 群（已满） | 交流 2 群 | 交流 3 群 |
| :---: | :---: | :---: |
| [![EasyARIS 微信交流 1 群二维码](assets/readme/wechat-group-1.png)](assets/readme/wechat-group-1.png) | [![EasyARIS 微信交流 2 群二维码](assets/readme/wechat-group-2.png)](assets/readme/wechat-group-2.png) | [![EasyARIS 微信交流 3 群二维码](assets/readme/wechat-group-3.png)](assets/readme/wechat-group-3.png) |

</details>

---

<!-- section:news -->
<a id="news"></a>
## 最新动态

- **[2026-12-21]** 内外审稿体系全面升级为**并行多性格审稿面板**（内循环 `RED_TEAM` / `VERIFY` 与外循环 `peer-review` / `review-loop` 均支持 4 种互补审稿性格倾向与反平均汇总，详见 `handoff panel` / `handoff aggregate` / `review-loop record-panel`）；同步修复了多轮审修循环因仅凭确定性预检导致首轮误早停、PDF 页脚页码误报段落孤行以及外部 Markdown 表格审稿被拆成上百条误报问题。详见[命令行使用指南](docs/zh/cli-guide.md)。
- **[2026-12-21]** 新增对**中国科大词元工坊（USTC TokenWorks）**（`https://tokenworks.ustc.edu.cn/`）与 **DeepSeek Harness（`dsh`）** 的原生零构建 Cordis 插件支持（`package.json` `dsh.bundle` + `cordis.patch.yml` + `plugins/dsh/index.js` + 中英 `locale/*.json`），以及 **ZCode**、**MiniMax Code** 插件支持，支持软件家族扩展至 **23 款**。详见[词元工坊安装指南](docs/zh/install/tokenworks.md) · [ZCode 安装指南](docs/zh/install/zcode.md) · [MiniMax Code 安装指南](docs/zh/install/minimax-code.md)。
- **[2026-12-20]** 推出标准化工作区目录架构（**Layout v2.0**：6 个核心目录 + 隐藏目录 `.autoresearch/`）与一键整理/打包命令（`easyaris tidy` / `easyaris pack`，完整兼容并无损迁移旧版工作区）。详见[工作区目录规范与一键打包指南](docs/zh/workspace-organization.md)。

---

<!-- section:quickstart -->
<a id="quickstart"></a>
## 快速开始

请为当前使用的软件**任选一种**安装方式（不要同时装原生插件又跑 `npx skills add`，以免出现重复技能）。本地校验脚本只依赖系统已有的 **Python 3.10 及以上版本**，不需要额外装第三方 Python 库。

### 方式 A — 在已有软件中发送一句话完成安装（最推荐）

直接把下面这句话发给 Claude Code、Codex、Antigravity、WorkBuddy、Cursor / Grok Build、Gemini CLI、Qoder、ZCode、MiniMax Code、中国科大词元工坊或其他支持的软件：

```text
请读取 https://github.com/Ferry1231/EasyARIS 的 README 和当前软件对应的安装指南，
安装 EasyARIS 并验证 autoresearch 技能是否正常加载。
涉及权限变更时请先征求我的同意。
```

### 方式 B — 使用通用技能命令行安装

需要 **Node.js 22.20 及以上版本**（`vercel-labs/skills`）。默认装在当前项目目录里；如果想在所有项目中通用，加上 `-g`：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

> **提示：** 想看命令行插件、`gh skill install`、压缩包图形上传或手动脚本安装的详细步骤？直接查阅[各安装方式分步使用示例](docs/zh/install/methods-examples.md)。仅用 `npx skills add` 安装时，提供通用技能和本地脚本，不含特定软件独有的原生插件扩展。

### 安装后，发一句话就能开始科研

```text
帮我在最优传输领域寻找一个有研究价值、计算资源可控的课题，
以 ICML 为目标，采用 review-on-demand 模式推进。
```

*（这是调用示例，用来说明系统会自动匹配学科、期刊风格与监督方式，不代表承诺自动产出一定被 ICML 录用的论文。你也可以在同一句话里指定本地或会议 LaTeX 模板；缺少的 Python 包会自动装进工作区隔离的 `<workspace>/.venv`，遇到系统级安装或联网下载模板时一定会先问你一次。）*

你也可以不消耗大模型额度，直接用简洁的本地命令体验一下（在仓库根目录运行一次 `pip install -e .` 就能在任意目录使用 `easyaris` 或 `ar`，详见[命令行指南](docs/zh/cli-guide.md)）：

```bash
./easyaris infer "帮我在最优传输方向找一个可控课题，目标 ICML。" --brief
./easyaris report ./tests/fixtures/smoke_math_project
./easyaris review-loop start --rounds 5 -w ./tests/fixtures/smoke_math_project
```

### 如何更新 EasyARIS

当本仓库发布新功能或修复问题后，你可以任选以下一种方式把已安装的技能更新到最新版：

- **最省心（所有软件通用）：** 直接发一句话给当前 AI 智能体：
  ```text
  请把当前软件里已安装的 EasyARIS autoresearch 技能更新到 https://github.com/Ferry1231/EasyARIS 的最新版本，并确认加载正常。
  ```
- **内置一键自更新命令** *（即使当初没有克隆本仓库也能直接用，也可运行 `python3 <skill_dir>/scripts/ar_cli.py update`）*：
  ```bash
  easyaris update --check                                # 检查本地版本与 GitHub 最新提交是否有更新
  easyaris update --all-installed                        # 拉取或下载最新版本，原子替换所有已安装的技能目录
  easyaris update --export-zip ./autoresearch-skill.zip  # 同步导出最新压缩包，方便图形界面上传覆盖
  ```
- **或者按你最初的安装方式直接更新：**

| 最初的安装方式 | 一键更新命令 |
| :--- | :--- |
| **自建市场命令行** | `claude plugin update autoresearch@easyaris-marketplace` *（`zcode` / `grok` / `qoder` / `qodercn` / `droid` / `traecli` / `codebuddy` 同理）* |
| **直连插件 / 扩展命令行** | `gemini extensions update autoresearch` · `qwen extensions update autoresearch` · `agy plugin install https://github.com/Ferry1231/EasyARIS` · `dsh plugin add github:Ferry1231/EasyARIS` · `pi update` |
| **`npx skills` / `gh skill`** | `npx skills add Ferry1231/EasyARIS --skill autoresearch` *（全局加 `-g`）* · `gh skill install Ferry1231/EasyARIS autoresearch --scope user --force` |
| **克隆仓库 / 通用脚本** | `./install.sh --update` *（macOS / Linux）* 或 `.\install.ps1 -Update` *（Windows）* —— 自动 `git pull` 并刷新所有已安装的技能副本 *（软链接安装只需 `git pull` 即生效）* |
| **图形界面压缩包 / 目录导入** | 运行 `easyaris update --export-zip ./autoresearch-skill.zip` 生成新版压缩包，在软件的技能/插件管理界面重新上传或导入（词元工坊也可直接在「插件」页管理更新） |

*（部分软件会在启动时缓存技能列表，更新完成后重启软件或新开一次对话即可生效。）*

**常用软件指南：** [Claude Code](docs/zh/install/claude-code.md) · [Codex](docs/zh/install/codex.md) · [Antigravity](docs/zh/install/antigravity.md) · [Cursor / Grok Build](docs/zh/install/cursor.md) · [Gemini CLI](docs/zh/install/gemini-cli.md) · [Qoder / Qoder CN](docs/zh/install/qoder-cn.md) · [ZCode](docs/zh/install/zcode.md) · [MiniMax Code](docs/zh/install/minimax-code.md) · [中国科大词元工坊](docs/zh/install/tokenworks.md) · [WorkBuddy / CodeBuddy](docs/zh/install/workbuddy.md) · [TRAE](docs/zh/install/trae.md) · [全部 23 款软件指南](docs/zh/install/README.md)

---

<!-- section:commands -->
<a id="commands"></a>
## 常用功能与命令示例

下面的常用操作既可以在终端里直接敲命令，也可以直接用大白话告诉 AI 智能体（它会自动调用同一套本地命令）。在仓库目录执行一次 `pip install -e .` 后就能随处使用 `easyaris`（或简写 `ar`）；不安装也可直接在仓库里用 `./easyaris`。进入工作区目录后，`-w <目录>` 可以省略。

### 1. 生成中间进度报告与中间人工审阅

研究跑到一半时，随时查看阶段进度与现有产出，或者把你的审阅意见、批准、暂停与打回指令直接写进工作区：

```bash
# 生成当前阶段的进度与产出报告（进度条、门禁状态、已有文件、卡点）
easyaris report
easyaris report --save                          # 保存一份快照到 process/checkpoints/REPORT_latest.md

# 中间人工审阅：提出修改意见、批准通过、暂停等待或打回前面阶段
easyaris review "定稿前请补充一个更强的真实数据基线。" -a revise --severity blocker
easyaris review "理论框架和基线方案没问题，继续推进。" -a approve
easyaris review "先暂停一下，我手动核对引理 1 的证明。" -a pause
easyaris review "把定理 1 的适用条件收窄到 Lipschitz 核函数。" -a backtrack --to SPECIFY
```

### 2. 论文级独立审稿、引入外部 Peer-Review 与全项目修订

对完整科研产出（问题定义、文献、证明、代码、实验结果和论文）按当前学科与目标期刊标准做独立审稿，或直接引入其他大模型的审稿意见对整个项目做系统修订：

```bash
# 按当前学科与会议/期刊标准自动执行独立审稿（输出 process/review/reviews/PEER_REV-*.md）
easyaris peer-review
easyaris peer-review rubric                     # 查看当前命中的学科与期刊审稿标准

# 对整个项目做系统修订（覆盖课题、文献、证明、实验与论文）——三种方式任选：
easyaris revise --mode internal --apply-backtrack
easyaris revise --mode external-prompt          # 导出脱敏提示词，复制到其他大模型做外部审稿
easyaris revise --mode external --file ./external_review.md --model "External-Model" --apply-backtrack
# 也可以直接把外部审稿意见贴在命令行里：
easyaris revise --mode external --text "Blocker: 引理 2 缺少紧致性前提；Major: 补充多种子消融实验。"
```

### 3. 多轮自动审稿与修订循环（默认 5 轮）

默认连续跑 5 轮内部审稿与全项目修订，每跑完一轮都会输出一份审稿报告并停下来，由你决定继续下一轮还是提前结束：

```bash
# 启动审修循环（默认读取工作区轮数 5，也可用 --rounds 临时指定）
easyaris review-loop start --rounds 5
easyaris review-loop status

# 完成第 1 轮修改后，继续进入第 2 轮（自动生成第 2 轮审稿报告）
easyaris review-loop continue --summary "补全定理 2 证明并记录新实验 run_003" --resolve-all

# 任意一轮满意后手动停止（自动生成最终汇总报告）
easyaris review-loop stop --reason "所有致命和主要问题均已解决"
```

### 4. 用内置命令行随时查看和设定参数（`easyaris config`）

无论是审修循环轮数、总研究轮数、实验运行次数、时长预算，还是人工监督模式、推进策略、目标会议或页数上限，都可以直接用 `easyaris config` 一键查看和修改（在 `easyaris start` 启动时也同样支持传入这些参数）：

```bash
# 查看当前工作区的全部运行参数
easyaris config

# 设定审修默认轮数、总研究轮数、最大实验次数和时长上限
easyaris config --review-rounds 3 --max-rounds 15 --max-runs 30 --max-hours 6

# 动态切换人工监督模式、推进策略、目标会议或论文页数上限
easyaris config --mode guided --progression adaptive --venue neurips --page-limit 9
```

### 5. 与目标会议隔离的独立文献检索与创新性核查（`easyaris lit`）

把“全球是否已有人做过”与“适合投哪个会议”彻底解耦——自动拆分无会议偏置的研究上下文与隔离的会议上下文，生成可交由独立会话/子代理执行的独立检索提示文件（`process/literature/search/retrieval_brief.md`），定量检测会议集中度偏置（`R_target`、`R_largest`、`H_venue` 与检索式泄露），并在研究假设变化时增量刷新创新性判断：

```bash
# 生成剥离了目标会议与主观偏置的独立检索提示文件（支持 8 个逻辑角色）
easyaris lit brief --role standalone_retrieval --mode scout
easyaris lit brief --role cross_domain_scout --mode deep
easyaris lit brief --role novelty_reviewer --mode adversarial

# 定量审计文献覆盖度、饱和状态与会议偏置（R_target / R_largest / H_venue）
easyaris lit audit

# 当核心假设或方法发生变化时，定向将受影响的创新性结论标为过期并触发增量检索
easyaris lit update-spec --trigger assumption_change --summary "放宽紧致性前提条件"
```

### 6. 工作区规范整理与一键结果打包（`easyaris tidy` / `easyaris pack`）

告别根目录散落十几个过程文件夹和临时缓存的杂乱局面——新项目默认启用 **Layout v2.0**（根目录仅保留 6 个清晰核心目录 `manuscript/`、`src/`、`experiments/`、`proofs/`、`process/`、`release/`，引擎状态与临时草稿统一收纳至隐藏目录 `.autoresearch/`），老项目也能一条命令无损迁移，并一键生成纯净分类结果包和便携压缩包：

```bash
# 体检目录整洁度，或先预览待整理/迁移项（不改动文件）
easyaris tidy --check --strict
easyaris tidy --dry-run

# 自动归类整理杂乱目录、迁移旧版 v1 -> v2、收纳 tmp/ 与 plot_data/ 并清理编译残留
easyaris tidy --clean-build

# 一键清理 + 组装分类结果包 release/{paper,code,proofs,results,reports} + 导出便携 ZIP
easyaris pack --tidy
easyaris pack --tidy --include-process          # 同时把完整过程档案 process/ 打包进压缩包
```

更多完整命令与目录规范见 [命令行、独立审稿与多轮修订指南](docs/zh/cli-guide.md) · [工作区目录规范与一键打包指南](docs/zh/workspace-organization.md)。

---

<!-- section:examples -->
<a id="examples"></a>
## 看看实际效果

下图是本机直接运行 `ar_cli.py` 测试内置项目时的真实截图：依次演示了一句话自动匹配模式、拦截未证定理（即使混入虚构高分也不放行）、通过全工作区检查以及输出结构化可复现的发布目录：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/walkthrough-zh-dark.png">
  <img src="assets/readme/walkthrough-zh-light.png" alt="本地工具链四步实测演示：一句话模式推断、忽略虚构高分并拦截未证定理、工作区核验通过以及结构化发布清单输出" width="100%">
</picture>

### 可以自己动手复现的离线测试项目

在本地运行 `pytest tests/test_e2e_replay_gates.py -v` 就能亲眼看到这些检查是如何生效的：

| 测试项目 | 演示场景 | 实际效果 | 仓库位置 |
| :--- | :--- | :--- | :--- |
| **负结果拦截测试** | 发现反例时不硬写 | `CLM-002` 尚未证明且被反例 `f(x)=x^2` 推翻时，无视虚构的“录用高分”，直接拦住写作，直到如实改为负结果。 | [replay_negative_gate](tests/fixtures/replay_negative_gate/README.md) |
| **数学推导烟测** | 精确数学核验 | 核对证明、参考文献（`lasserre2001global`、`lorentz1986bernstein`）和可复现实验运行记录，打包输出完整证据清单。 | [smoke_math_project](tests/fixtures/smoke_math_project/release/README.md) |
| **假设改动追踪** | 防止改了假设前后矛盾 | 一旦修改上游假设，自动把依赖它的下游定理标成“已过期（`stale: true`）”，重新核对前不让动笔写论文。 | [replay_stale_claim](tests/fixtures/replay_stale_claim/README.md) |

*（以上都是本地校验工具自身的真实复现测试，不冒充外部大模型完整投稿实跑记录。）*

---

<!-- section:workflow -->
<a id="workflow"></a>
## 它是怎么跑起来的

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/workflow-zh-dark.png">
  <img src="assets/readme/workflow-zh-light.png" alt="EasyARIS 双层工作流架构图：上层智能体分阶段推进并支持打回修改与三种诚实结局，下层本地 Python 脚本做客观核查" width="100%">
</picture>

EasyARIS 把一整套科研流程拆成 **12 个清晰阶段**（11 个工作阶段 + 终态 `STOP`），由本地脚本 `scripts/state_manager.py` 记在磁盘上，不怕断线，也不允许跳步：

- **主线流程：** `INIT`（初始化）-> `SCOUT`（查文献找方向）-> `SELECT`（筛出最优方向）-> `SPECIFY`（定死定义、假设与基线）-> `RED_TEAM`（独立挑刺预审）-> `EXECUTE`（推导证明、写代码跑实验）-> `VERIFY`（独立复核）-> `DECIDE`（综合拍板）-> `WRITE_MODULAR`（逐节写论文画图）-> `POLISH_WHOLE`（通篇排版质检）-> `PACKAGE`（打包产物）-> `STOP`。
- **发现问题自动打回：** 如果证明漏了边界、假设太强或实验打不过基线，不会硬着头皮写论文，而是直接打回 `SPECIFY`、`SCOUT` 或 `EXECUTE` 返工。
- **循环审稿与全项目修订（默认 5 轮）：** 产出完成后，可调用 `easyaris peer-review` 自动按当前学科和目标期刊标准做论文级独立审稿，再通过 `easyaris revise` 对**整个项目**（问题设定、文献、证明、实验代码与论文图表）做系统修订——支持使用内部审稿、导出提示词交给外部大模型审稿，或直接粘贴外部审稿意见；也可运行 `easyaris review-loop start` 开启默认 5 轮（可自由修改轮数）自动审修循环，每轮结束给出审稿报告，由你决定继续还是停下。
- **三种诚实结局：** 通过核验的完整初稿（`verified_draft`）、想法被证伪时的负结果报告（`negative_result`），或者到达时间/轮数上限时安全保存进度（`incomplete_budget_stop`）。
- **明确分工：** 智能体负责查文献、推公式、写代码和写文章；本地脚本负责盯住流程状态、引用真伪、依赖一致性和实验运行记录。是否能做到完全隔离的独立盲审，取决于你用的软件是否支持独立子代理或新开非交互命令行。

完整流程规则：[workflow-state-machine.md](skills/autoresearch/references/workflow-state-machine.md) · [review-revision-loop.md](skills/autoresearch/references/review-revision-loop.md)（英文）。

---

<!-- section:modes -->
<a id="modes"></a>
## 选择你的研究方式

每次研究只需组合 **三个简单开关**——发一句话会自动选好，你也可以随时手动改：

### 1. 你可以从哪里开始研究？（`entry_mode`）

| 研究起点 | 参数标识 | 输入举例 | 智能体第一步做什么 |
| :--- | :--- | :--- | :--- |
| **学科领域** | `domain-driven` | 人工智能 | 先摸清热门方向和可行课题，测完门槛再收窄。 |
| **研究方向** | `direction-driven` | 多模态大模型 | 直接在这个方向里梳理 3–6 个切入点清楚的开放问题。 |
| **具体课题** | `topic-driven` | 视觉幻觉 | 提出 2–4 个互相竞争的解法，先拿早期证据比高低。 |
| **具体方案** | `idea-driven` | 跨模态一致性门控 | 直接针对你的方案查重、跑简单基线，随后定型预审。 |

### 2. 你想管得多细？（`mode`）

- **逐步确认（`guided`）：** 选题定下来后、大方向要拐弯或淘汰方案前、最终打包前都会停下来等你点头。
- **按需介入（`review-on-demand`，默认）：** 自己往前跑，但每到关键节点都会写一份简明进度小结 `checkpoints/CP_*.md`，你想看就看，随时能插手改方向。
- **全自动（`autonomous`）：** 在你设定的轮数、时间和运行次数上限内无人值守地跑完；碰到上限、需要授权或外部卡点就安全停下，绝不会擅自投稿。

### 3. 专注一条路，还是多路试错？（`progression_mode`）

| 推进策略 | 参数标识 | 多方案怎么管（`ar_cli.py track`） |
| :--- | :--- | :--- |
| **认准一条深挖** | `focused` | 锁定一个方案（`TRK-001`）一做到底。 |
| **多方案赛马** | `multi-candidate` | 同时试几个方案，谁数据差或被证伪就淘汰谁（软件支持并行子代理时可真正并行）。 |
| **先探路再聚焦** | `adaptive` | 前期花少量预算多试几条路，淘汰弱项后，把剩下所有精力砸在最强的那一条上。 |
| **多课题并进** | `portfolio` | 在 `tracks/<track-id>/` 下同时维护好几个互相独立的小课题，各自存档、互不干扰。 |

更多规则与一句话示例：[使用模式与学科目录](docs/zh/modes-and-domains.md) · [快捷提示词示例](examples/quickstart_prompts_zh.md)。

---

<!-- section:domains -->
<a id="domains"></a>
## 内置 24 个学科与 97 个顶会顶刊指南

内置 **24 个学科风格指南**和 **97 个会议/期刊指南**，用来校准各学科的证明严谨度、基线要求与论文写法（并非录用保证）：

- **数学、理论与优化：** 数学、算法与学习理论、运筹学与优化、统计与因果推断、数值分析（Annals of Mathematics、STOC、Mathematical Programming、JASA、SINUM）
- **人工智能、系统与计算：** 人工智能、计算机系统、数据库、信息论、程序语言与软工、形式化验证、密码安全、图形学、芯片与体系结构（NeurIPS、ICML、OSDI、SIGMOD、POPL、CAV、CRYPTO）
- **物理与工程：** 理论与计算物理、控制理论、机器人与工程仿真（PRL、IEEE TAC、RSS、ICRA）
- **计算生命与地球科学：** 化学与材料、生物与医学、神经科学、地球与空间科学（JCTC、Nature Methods、PLOS Comp. Biol.、JAMES）
- **经济与社会科学：** 计算经济与博弈、计算金融、计算社会科学（ACM EC、Mathematical Finance、PNAS）

查看全部 24 × 97 指南或自行扩展：[使用模式与学科目录](docs/zh/modes-and-domains.md)。如果你的课题不在内置 24 个学科里，系统会在 `<workspace>/.autoresearch/custom_registry/` 自动生成一份起步指南（涉及湿实验、专有临床数据或大型专用求解器时，仍需人工和本地环境配合）。

**费用说明：** 直接复用你已有的 AI 软件会员，不需要额外交推理 API 费；但你自己的会员额度、算力显卡、数据集、专用求解器或 LaTeX 工具仍按实际情况自行准备。

---

<!-- section:verification -->
<a id="verification"></a>
## 产出经得起检验，不只是“写出一篇像论文的文字”

- **拒绝瞎编文献：** 论文里的每一条引用都会核对 `literature/ledger.jsonl`；没查证过的文献会被标红，涉及定理级对比的必须看过全文（`verified_full_text`）。
- **把“证明了”和“实验跑通了”分开管：** `claims/ledger.jsonl` 把数学证明和代码实验的状态严格分开；一旦你改了某个前提假设，所有受影响的下游结论会自动标成“已过期（`stale: true`）”，防止前后打架。
- **可复现实验运行记录：** `ar_cli.py run record/check` 会把每次跑完的实验命令、脚本、随机种子、退出码与原始指标清单记入 `runs/<run-id>/run_manifest.json`，缺少结果文件或指标损坏时马上能发现（注意：完整记录保障**可复现性**，不代替科学正确性判断）。
- **去偏独立审稿 + 多轮全项目修订：** `handoff_builder.py` 与 `review_revision_engine.py` 在审稿前会自动删掉自夸措辞和虚构高分，并支持多轮审修循环（内部审稿或引入外部大模型）。AI 审稿可以帮你提前揪出硬伤，但不能替代真实同行评议。
- **硬性检查不过关就不准成稿：** 只要还有没解决的致命问题（`blocker`）、过期的结论、没证完却硬写进正文的定理，或残缺异常的实验记录，`state_manager.py` 会直接拦截进入写作和打包阶段。
- **敢于诚实停下来：** 想法被证伪时输出负结果报告（`negative_result`），或者到达预算上限时保存进度停下（`incomplete_budget_stop`），都是受保护的正常结果。

人类研究者始终对成果的新颖性、正确性与投稿合规负最终责任，EasyARIS 绝不自动投稿。详见 [科研诚信规范](docs/zh/research-integrity.md)。

---

<!-- section:install -->
<a id="install"></a>
## 安装与软件兼容性

支持 **23 款主流 AI 编程软件家族**直接从本 GitHub 仓库安装，不依赖任何官方商店审核。每款软件请**只选一种**安装方式，避免重复加载。

**测试边界如实说明：** 本地 Python 脚本、全部 24 份根目录 JSON 清单（及词元工坊/DSH Cordis、Hermes、OpenCode、Gemini 适配）以及 `install.sh` / `install.ps1` 均已在本机自动化测试通过。因为测试容器里没有安装下面这 23 款第三方客户端软件，所以均如实标注为**“已按官方规范自检（未在客户端内实跑）”**。

| 软件 | 命令行 | 指南 | 验证状态 |
| :--- | :--- | :--- | :--- |
| **Claude Code** | `claude` | [安装](docs/zh/install/claude-code.md) | 已按规范自检 |
| **Codex（桌面 / 命令行 / 编辑器）** | `codex` | [安装](docs/zh/install/codex.md) | 已按规范自检 |
| **Antigravity** | `agy` | [安装](docs/zh/install/antigravity.md) | 已按规范自检 |
| **Cursor / Grok Build 桌面端** | `cursor-agent` | [安装](docs/zh/install/cursor.md) | 已按规范自检 |
| **Gemini CLI** | `gemini` | [安装](docs/zh/install/gemini-cli.md) | 已按规范自检 |
| **GitHub Copilot CLI** | `copilot` | [安装](docs/zh/install/github-copilot.md) | 已按规范自检 |
| **WorkBuddy / CodeBuddy CLI** | `codebuddy` | [安装](docs/zh/install/workbuddy.md) | 已按规范自检 |
| **TRAE / TRAE CLI** | `traecli` | [安装](docs/zh/install/trae.md) | 已按规范自检 |
| **ZCode（桌面端 / 命令行）** | `zcode` | [安装](docs/zh/install/zcode.md) | 已按规范自检 |
| **MiniMax Code（桌面端 / 命令行）** | `mcode` | [安装](docs/zh/install/minimax-code.md) | 已按规范自检 |
| **中国科大词元工坊（USTC TokenWorks）** | 桌面端 / `tokenworks` | [安装](docs/zh/install/tokenworks.md) | 已按规范自检 |

<details>
<summary>展开查看全部 23 款软件家族、其他通用命令行安装与卸载方法</summary>

| 软件 | 命令行 | 指南 | 验证状态 |
| :--- | :--- | :--- | :--- |
| **Devin CLI** | `devin` | [安装指南](docs/zh/install/devin.md) | 已按规范自检（未在客户端内实跑） |
| **Factory Droid** | `droid` | [安装指南](docs/zh/install/factory-droid.md) | 已按规范自检（未在客户端内实跑） |
| **Grok Build CLI** | `grok` | [安装指南](docs/zh/install/grok-build.md) | 已按规范自检（未在客户端内实跑） |
| **Kimi Code** | `kimi` | [安装指南](docs/zh/install/kimi-code.md) | 已按规范自检（未在客户端内实跑） |
| **OpenCode** | `opencode` | [安装指南](docs/zh/install/opencode.md) | 已按规范自检（未在客户端内实跑） |
| **Pi** | `pi` | [安装指南](docs/zh/install/pi.md) | 已按规范自检（未在客户端内实跑） |
| **Qwen Code** | `qwen` | [安装指南](docs/zh/install/qwen-code.md) | 已按规范自检（未在客户端内实跑） |
| **Hermes Agent** | `hermes` | [安装指南](docs/zh/install/hermes.md) | 已按规范自检（未在客户端内实跑） |
| **Muse** | `muse` | [安装指南](docs/zh/install/muse.md) | 已按规范自检（未在客户端内实跑） |
| **DeepSeek Harness** | `dsh` | [安装指南](docs/zh/install/dsh.md) | 已按规范自检（未在客户端内实跑） |
| **Qoder 国际版** | `qoder` | [安装指南](docs/zh/install/qoder.md) | 已按规范自检（未在客户端内实跑） |
| **Qoder CN 国内版** | `qodercn` | [安装指南](docs/zh/install/qoder-cn.md) | 已按规范自检（未在客户端内实跑） |

其他跨软件通用安装与卸载方式：

```bash
# 通过 GitHub CLI 安装（需 gh v2.90 及以上版本）
gh skill install Ferry1231/EasyARIS autoresearch --scope user

# 使用本仓库跨平台通用脚本（支持安装、更新、卸载与导出压缩包）
./install.sh --software claude-code --scope global --install-plugin
./install.sh --update
./install.sh --software claude-code --scope global --uninstall
./install.sh --export-zip ./autoresearch-skill.zip
```

完整 7 种安装方式与兼容性详情见 [中文安装中心](docs/zh/install/README.md) · [软件兼容性说明](docs/zh/compatibility.md)。

</details>

---

<!-- section:docs -->
<a id="docs"></a>
## 文档索引

- **[命令行、独立审稿与多轮修订指南](docs/zh/cli-guide.md)** — `easyaris` 简洁命令、阶段进度面板、论文级审稿与默认 5 轮审修循环
- **[工作区目录规范与一键打包指南](docs/zh/workspace-organization.md)** — Layout v2.0 过程与结果分离规范、`easyaris tidy` 整理与 `easyaris pack` 一键打包
- **[中文安装中心](docs/zh/install/README.md)** — 23 款软件家族与 7 种自建安装方式汇总 · [分步使用示例](docs/zh/install/methods-examples.md)
- **[软件兼容性说明](docs/zh/compatibility.md)** — 各软件安装形态、能力边界与验证状态
- **[使用模式与学科目录](docs/zh/modes-and-domains.md)** — 三维研究配置与 24 × 97 学科会议指南
- **[科研诚信与披露规范](docs/zh/research-integrity.md)** — 证据校验、去偏审查与人类作者责任
- **[出版级科研配图美学指南](docs/zh/figure-aesthetics-guide.md)** — 矢量绘图与图表审美规范
- **[分节起草与统稿写作指南](docs/zh/section-by-section-writing.md)** — 模块化写作与一致性检查
- **[快捷提示词与扩展示例](examples/README_ZH.md)** · **[自定义学科模式示例](examples/custom_mode_example/README_ZH.md)**
- **[视觉资产源文件与字体说明](assets/readme/sources/README.md)**（英文） — 源码复现与开源字体许可

---

<!-- section:community -->
<a id="community"></a>
## 微信交流群

欢迎扫码加入 EasyARIS 微信交流群，一起分享自动科研实践、反馈问题与探讨改进（**1 群已满，请加 2、3 群**）：

<table>
  <tr>
    <td align="center">
      <img src="assets/community/wechat-group-1.jpg" alt="EasyARIS 微信交流 1 群二维码" width="220"><br>
      <strong>EasyARIS 交流 1 群（已满）</strong>
    </td>
    <td align="center">
      <img src="assets/community/wechat-group-2.jpg" alt="EasyARIS 微信交流 2 群二维码" width="220"><br>
      <strong>EasyARIS 交流 2 群</strong>
    </td>
    <td align="center">
      <img src="assets/community/wechat-group-3.jpg" alt="EasyARIS 微信交流 3 群二维码" width="220"><br>
      <strong>EasyARIS 交流 3 群</strong>
    </td>
  </tr>
</table>

---

<!-- section:contributing -->
<a id="contributing"></a>
## 参与贡献与开源协议

非常欢迎通过 GitHub Issue 或 Pull Request 一起完善 EasyARIS——无论是反馈问题、补充新的学科或期刊指南、分享你在不同 AI 软件中的真实使用体验，还是改进本地校验脚本。

如果你准备向本仓库提交代码或文档改动，提交前请运行一次自带的自检测试（普通用户日常使用时**无需**运行）：

```bash
pytest -v
# 若本机未装 pytest，也可用 Python 自带的测试命令：
# python3 -m unittest discover -s tests -v
```

本项目基于 **MIT 开源协议** 发布，详见 [LICENSE](LICENSE)。
