# 工作区目录规范与一键打包指南（Layout v2.0）

[英文版](../workspace-organization.md) | **中文版**

EasyARIS 采用标准化的科研工作区结构（**Layout v2.0**），将**核心研究成果**、**分门别类的过程档案**、**干净可交付的结果包**以及**隐藏的引擎运行态与临时草稿**清晰隔离开。通过 `easyaris start` 新建的项目默认启用该结构；旧版扁平目录工作区（Layout v1.0）也完全向后兼容，可随时用 `easyaris tidy` 一键无损升级。

---

## 1. 标准化目录架构（6 大清晰顶层目录）

为了彻底消除根目录堆满十几个过程文件夹以及散落 `tmp/`、`plot_data/` 的杂乱感，每个标准 EasyARIS 工作区在根目录只保留 **6 个可见核心目录**，外加 `README.md` 和 `research.yaml`：

```text
<工作区>/
├── README.md                         # 自动生成的工作区导航、实时进度与常用命令
├── research.yaml                     # 可直接编辑的科研配置（模式、学科、目标会议、预算）
├── manuscript/                       # 核心论文成果
│   ├── main.tex                      # 分节组装的论文主文件
│   ├── main.pdf                      # 编译生成的论文 PDF（本地有 TeX 引擎时）
│   ├── references.bib                # 核验过的参考文献库
│   ├── claim_evidence.md             # 结论与证据一一对应追踪表
│   ├── sections/                     # 分节 LaTeX 草稿
│   ├── figures/                      # 投稿级矢量图表源码与成品图
│   └── tables/                       # 程序自动生成的 LaTeX 表格
├── src/                              # 干净可运行的科研代码与绘图脚本
├── experiments/                      # 实验配置、运行记录与原始绘图数据
│   ├── specs/                        # 实验任务配置、消融方案与超参表
│   ├── runs/                         # 不可篡改的单次实验目录：run_001_<简称>/
│   └── plot_data/                    # 跨实验汇总的原始数值数据
├── proofs/                           # 数学证明、引理推导与形式化核验脚本
├── process/                          # 分门别类的科研过程归档（与成果目录彻底分离）
│   ├── literature/                   # 与会议隔离的文献检索上下文、计划、台账、笔记与偏置审计
│   ├── planning/                     # 候选方向 topics/、分支轨道 tracks/、研究计划 plans/
│   ├── verification/                 # 结论台账 claims/、门禁决策 decisions/、核验记录 evidence/
│   ├── review/                       # 独立审稿 reviews/、全项目修订 revisions/、脱敏交接 handoffs/
│   └── checkpoints/                  # 阶段里程碑快照（CP_*.md、REPORT_latest.md）
├── release/                          # 标准化、可直接交付的成果包
│   ├── README.md                     # 交付物说明与一键复现指引
│   ├── manifest.json                 # 结构化交付清单与结果分类状态
│   ├── paper/                        # 纯净论文源码、图表、文献与 PDF（零编译杂物）
│   ├── code/                         # 纯净可运行代码（自动排除缓存与虚拟环境）
│   ├── proofs/                       # 通过核验的证明文档（非空时自动收录）
│   ├── results/                      # 核心实验指标、绘图数据与运行清单（非空时自动收录）
│   ├── reports/                      # 证据追踪表、局限性、AI 披露、复现指南与最终审稿报告
│   └── <项目ID>_deliverables.zip      # 通过 `easyaris pack` 一键导出的便携压缩包
└── .autoresearch/                    # 隐藏的引擎运行状态与临时草稿区
    ├── state.json                    # 状态机与预算计数
    ├── events.jsonl                  # 追加式全流程事件日志
    ├── environment.json              # 本地工具链与硬件探测结果
    ├── custom_registry/              # 自动生成的自定义学科/期刊指南
    └── scratch/                      # 临时脚本、图表 300 DPI 质检中间图（figure_qa/）与调试文件
```

---

## 2. 过程文件与结果文件的严格归类约定

| 文件与产物类型 | 规范存放路径 | 严格禁止的做法 |
| :--- | :--- | :--- |
| 论文正文、矢量图表、表格与文献库 | `manuscript/`（`sections/`、`figures/`、`tables/`） | 在根目录散放 `.tex`/`.pdf`/`.aux` 或新建 `figures/` |
| 可运行的训练、评估与绘图脚本 | `src/` | 在工作区根目录堆放零散 `.py`/`.sh` 脚本 |
| 实验任务配置与单次运行产出 | `experiments/specs/`、`experiments/runs/<编号>/` | 在根目录堆放 `runs/` 或 `plot_data/` |
| 数学证明、推导与验证脚本 | `proofs/` | 把正式证明与临时调试脚本混放 |
| 文献调研、规划、核验、审稿与阶段快照 | `process/{literature,planning,verification,review,checkpoints}/` | 在根目录铺开十几个零散过程目录 |
| 临时脚本、调试日志、图表质检中间文件 | `.autoresearch/scratch/`（`figure_qa/`） | 在根目录建 `tmp/`、`temp/`、`scratch/`、`logs/`，或在 `manuscript/figures/` 遗留 `qa_pass*` |
| 最终对外交付的结果包 | `release/{paper,code,proofs,results,reports}/` | 把 LaTeX 编译杂物（`*.aux`、`*.log`、`*.out`）、`__pycache__/` 或 `.venv/` 混入 `release/` |

---

## 3. 一键整理与规范体检（`easyaris tidy`）

如果已有项目还在使用旧版扁平目录，或者科研过程中遗留了 `tmp/`、`plot_data/`、`__pycache__/` 和 LaTeX 编译残留文件，只需一条 `easyaris tidy`（别名 `easyaris organize`）即可整理归位：

```bash
# 1. 体检工作区整洁度（加 --strict 时若存在杂乱项会返回退出码 1）
easyaris tidy --check
easyaris tidy --check --strict

# 2. 先预览所有待整理、待迁移与待清理项，不改动任何文件
easyaris tidy --dry-run

# 3. 执行整理：自动迁移旧版目录到 process/ 与 experiments/、归位 tmp/ 与 plot_data/、清理编译杂物
easyaris tidy --clean-build

# 4. 顺带清空 .autoresearch/scratch/ 中不再需要的临时草稿
easyaris tidy --clean-build --purge-scratch
```

### 安全整理保障
- **绝不误删个人文件：** 对根目录中不属于系统规范、用户自行放置的文件或目录，`easyaris tidy` **绝不删除也不擅自移动**，而是原样保留并在输出中给出建议存放位置。
- **自动更新内部路径引用：** 从旧版 v1.0 升级到标准 v2.0 时，脚本会自动同步重写 `.autoresearch/state.json`、`research.yaml`、`process/verification/claims/ledger.jsonl` 与 `process/verification/decisions/*.json` 里的相对路径，确保 `easyaris check` 与 `easyaris run check` 迁移后无缝通过。
- **保留审校所需日志：** `--clean-build` 会清理 `.aux`、`.out`、`.fls`、`.fdb_latexmk`、`.synctex.gz`、`__pycache__/` 与 `qa_pass*`，同时保留 `manuscript/main.log` 供 `easyaris audit` 检查排版警告；最终打包时 `easyaris pack` 会自动将日志排除在 `release/paper/` 之外。

---

## 4. 一键标准化成果打包（`easyaris pack`）

研究完成后，一条 `easyaris pack`（别名 `easyaris package`）即可完成目录清理、分门别类组装 `release/` 并导出可直接分享或归档的便携压缩包：

```bash
# 一键清理杂物 + 组装标准化 release/ + 导出便携 ZIP 压缩包
easyaris pack --tidy

# 同时把完整过程档案 process/ 打包进压缩包里的 process_archive/，便于完整复查
easyaris pack --tidy --include-process

# 指定自定义压缩包输出路径
easyaris pack --tidy --output ./exports/my_paper_submission.zip

# 只刷新 release/ 目录，不生成 ZIP 压缩包
easyaris pack --no-zip
```

### `easyaris pack` 导出的标准结果包内容
1. **`release/paper/`** —— 纯净论文 LaTeX 源码、`sections/`、`figures/`、`tables/`、`references.bib` 与编译成品 `main.pdf`（自动剔除全部编译中间文件与质检缓存）。
2. **`release/code/`** —— 来自 `src/` 的干净可运行源码（若无代码则自动省略；排除 `__pycache__/`、`*.pyc` 与 `.venv/`）。
3. **`release/proofs/`** —— 来自 `proofs/` 的证明与形式化核验材料（非空时收录）。
4. **`release/results/`** —— 来自 `experiments/runs/` 的核心运行清单 `run_manifest.json`、原始指标 `metrics.json` 与绘图数据 `plot_data/`（非空时收录）。
5. **`release/reports/`** —— 自动汇总的 `claim_evidence.md`、`limitations.md`、`disclosure.md`、`reproduction.md`，以及最新的独立审稿或审修循环终稿报告。
6. **`release/README.md` 与 `release/manifest.json`** —— 清晰的交付总览与机器可读清单，明确标出 `verified_draft`、`negative_result` 或 `incomplete_budget_stop` 状态。
7. **`release/<项目ID>_deliverables.zip`** —— 开箱即用的便携结果压缩包（带 `--include-process` 时一并归档 `process_archive/`）。

---

## 5. 旧版工作区（Layout v1.0）完全兼容

早期创建的旧版扁平工作区（根目录存放 `state.json` 与各类过程文件夹）无需强制迁移，所有命令（`status`、`report`、`check`、`peer-review`、`revise`、`review-loop`、`lit`、`release`、`pack`）均会自动识别并正常运行；你也可以随时执行 `easyaris tidy --clean-build` 一键整理升级为标准 Layout v2.0。

另见：[命令行、独立审稿与多轮修订指南](cli-guide.md) · [科研诚信与核验门禁](research-integrity.md) · [英文工作区规范参考](../../skills/autoresearch/references/workspace-organization.md)。
