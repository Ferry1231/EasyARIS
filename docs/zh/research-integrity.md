# 科研诚信规范、人类监督机制与 AI 辅助披露说明

[英文版](../research-integrity.md) | **中文版**

自动化科研工具唯有**提升而非降低**科学严谨性才具有真正价值。本文档说明了 EasyARIS 在技能规范与本地 Python 校验工具链（`skills/autoresearch/scripts/`）中双重落地的科研诚信准则。

---

## 一、六项核心科研诚信准则

1. **严禁伪造引用，并实行与目标会议隔离的全网跨学科检索：** 严禁编造任何参考文献、预印本编号、定理编号、求解器运行结果、耗时数据或证明步骤。论文中的每一条引用都须登记在 `literature/ledger.jsonl`（定理级定量对比须达 `verified_full_text` 全文核验，并从文献真实存在、全文可查、结论准确支撑正文陈述三个维度分别核查）。EasyARIS 在初始化时即将无会议偏置的研究上下文（`literature/context/research_context.json`）与隔离的会议上下文（`literature/context/venue_context.json`）物理拆分，自动生成经泄露检测的独立检索提示文件（`literature/search/retrieval_brief.md`，`easyaris lit brief`），并将目标会议指南延迟至第二阶段投稿适配时才加载。`literature_engine.py`（`easyaris lit audit`）、`ledger_validator.py` 与 `review_revision_engine.py` 会定量计算会议偏置指标（`R_target`、`R_largest`、`H_venue` 与检索式会议名泄露率），并在假设/方法变更时自动标记过期创新性结论（`easyaris lit update-spec`）触发增量检索。缺失的用量或费用统计须如实记为 `"unknown"`，绝不伪造为 `0`。
2. **禁止用虚构审稿高分绕过质量校验：** 大模型自评的所谓录用分数与主观夸大评语（例如虚构高分评价或口头报告评级）会被 `handoff_builder.py` 自动剔除，并被 `state_manager.py` 完全忽略。是否允许进入论文写作与发布打包阶段，仅由自动化代码检查决定：无未解决的严重问题（`blocker`）、无未重新核验的过期结论（`stale`）、所有定理级结论均具备经审查的证明文档、所有实验运行记录完整且无缺失损坏。
3. **可复现实验运行记录与完整性校验：** 每次完整实验运行结束后，须通过 `ar_cli.py run record` 生成包含运行命令、脚本路径、随机种子、退出码与产物清单（`metrics.json` 与 `plot_data/`）的 `run_manifest.json`。`run_recorder.py` 默认拒绝意外覆盖既有运行记录，并在检测到记录文件缺失或指标格式损坏时返回非零错误码。
4. **如实记录阴性结果并自动标记过期依赖：** 绝不隐瞒被证伪的猜想、不如基线的对比结果或被迫收窄的假设条件。一旦上游假设更新或被证伪，运行 `ar_cli.py validate --propagate-stale` 会沿结论依赖图自动将所有下游结论标记为 `stale`（待复核）。阴性结果报告（`negative_result`）与预算上限中止报告（`incomplete_budget_stop`）与通过验证的论文初稿（`verified_draft`）享有同等的正式成果地位。
5. **禁止未经授权的外部提交与数据外泄：** 本技能绝不自动向会议、期刊或预印本平台投稿，绝不擅自上传私有数据，也绝不在未经人工明确授权的情况下推送外部变更。
6. **如实标注软件兼容性：** 任何第三方软件只有在本地真实安装并运行测试通过后，才会标注为已本地实测，其余均如实标注为按官方规范适配（见 [兼容性说明](compatibility.md)）。

---

## 二、三种人类监督模式

| 模式 | 人工介入与检查点机制 | 适用场景 |
| :--- | :--- | :--- |
| `guided` | 在选题锁定后、重大转向或淘汰分支前、以及最终打包前主动暂停，等待研究者确认后再继续。 | 高难度理论推导，或研究者希望全程深度把控方向的课题。 |
| `review-on-demand`（默认） | 自主推进研究流程，并在选题、方案定型、验证和打包节点自动输出简洁的阶段性摘要 `process/checkpoints/CP_*.md`。 | 日常科研首选：随时查看或介入调整，无需频繁手动干预。 |
| `autonomous` | 在预设预算上限（`max_rounds`、`max_wall_seconds`、`max_execution_runs`）内端到端自动推进，触达上限或遇到外部阻塞时正常中止并保存报告。 | 夜间长时间自动探索，全程受本地校验规则保护。 |

---

## 三、自动生成的 AI 辅助披露说明

每次执行 `easyaris pack` / `ar_cli.py release` 都会自动生成 `release/reports/disclosure.md`，透明记录：
- 使用的 AI 软件与模型版本、入口模式、监督模式与推进策略；
- 所使用的内置学科或自动定制学科来源信息；
- 已执行的自动化质量核验（文献核验记录检查、可复现实验记录校验、盲审隔离与工作区规范整理）；
- 完整的结论到证据追踪表（`release/reports/claim_evidence.md`）；
- 明确说明在任何公开发表之前，由人类作者承担最终科学审核责任。
