# 四级研究起点与未内置领域快捷提示词示例

[英文版](quickstart_prompts.md) | **中文版**

你完全不需要填写繁琐的配置表单。无论你的研究起点目前是一级学科、研究方向、具体课题还是具体方案，只需输入一句自然语言，路由引擎即自动推断研究起点（`entry_mode`）、监督模式、推进策略与风格指南；遇到未内置的领域或期刊会议时还会自动生成专属模板与指南文档。

---

## 一、四级研究起点对照表

| 一级学科 | 研究方向 | 具体课题 | 具体方案与核心思路 |
| :--- | :--- | :--- | :--- |
| 人工智能 | 多模态大模型 | 视觉幻觉 | 基于跨模态一致性的幻觉抑制方法 |
| 人工智能 | 智能体 | 持续学习 | 基于历史交互反馈的自适应经验选择 |
| 数学 | 组合数学 | 极值超图理论 | 利用稀疏平方和证书改进特定超图的密度上界 |
| 理论物理 | 量子信息 | 量子纠缠度量 | 构造特定量子态纠缠度的可计算上下界 |
| 计算机系统 | 大模型推理系统 | 键值缓存管理 | 基于访问模式预测的动态缓存调度 |
| 运筹学 | 最优传输 | 多边际鞅最优传输 | 基于链式稀疏平方和的数据驱动可认证界 |

---

## 二、四级研究起点一句话示例（可直接用 `easyaris infer` 或 `ar_cli.py infer` 验证）

### 第一级 — `domain-driven`（仅给出宽泛一级学科）
```text
帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。
```
- **自动推断：** `entry_mode=domain-driven` · `mode=review-on-demand` · `progression_mode=adaptive` · `domain=artificial-intelligence` · `venue=neurips`
- **智能体行为：** 加载人工智能与 NeurIPS 风格指南，探索多个高价值方向与课题，先执行轻量基线与可行性筛查，淘汰较弱方向并收敛至最优课题。

### 第二级 — `direction-driven`（明确研究方向或子领域）
```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```
```text
帮我在人工智能的多模态大模型方向，完成一项面向 CVPR 的研究。
```
```text
帮我在运筹学的最优传输方向，完成一项面向 Mathematical Programming 的研究。
```
- **自动推断：** `entry_mode=direction-driven` · `mode=review-on-demand` · `progression_mode=adaptive`
- **智能体行为：** 跳过宽泛学科发散，直接在该方向内梳理 3 至 6 个切入点明确的开放问题，核查最接近的已有文献并集中资源攻克最优课题。

### 第三级 — `topic-driven`（明确具体研究问题或课题）
```text
帮我在 LLM 推理系统中研究 KV Cache 管理问题，面向 OSDI。
```
```text
帮我研究极值超图理论，面向 Advances in Mathematics。
```
```text
帮我研究多边际鞅最优传输问题，面向 Mathematical Finance。
```
- **自动推断：** `entry_mode=topic-driven` · `mode=review-on-demand` · `progression_mode=multi-candidate`
- **智能体行为：** 直接围绕该课题提出 2 至 4 个相互竞争的技术或证明方案，并严格依据早期客观证据淘汰较弱思路。

### 第四级 — `idea-driven`（已有具体方法或证明思路）
```text
基于跨模态一致性的视觉幻觉抑制方法，帮我面向 NeurIPS 验证并完成研究。
```
```text
利用稀疏 SOS 证书改进特定超图的 Turán 密度上界，面向 JAMS。
```
```text
基于访问模式预测的动态 KV Cache 缓存调度，面向 OSDI。
```
- **自动推断：** `entry_mode=idea-driven` · `mode=review-on-demand` · `progression_mode=focused`
- **智能体行为：** 不再做无关发散，直接针对你的具体方案执行新颖性与简单基线对比，随即进入方案细化、独立盲审预检与严格验证。

---

## 三、未内置领域与期刊会议自动定制示例

当目标领域不在内置 24 个一级学科中，或目标期刊会议不在 97 个内置列表中时，直接一句话发起即可：

```text
帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture。
```
```text
帮我在天体生物学领域，完成一项面向 Astrobiology 的研究。
```
```text
帮我在人工智能领域，完成一项面向 AAAI 的研究。
```

- **`ar_cli.py infer` 预览：** 准确识别 `domain_in_catalog: false` 与/或 `venue_in_catalog: false`，不会误判到默认学科。
- **`ar_cli.py init --workspace ./my_ws --prompt "..."` 初始化：** 自动在 `./my_ws/.autoresearch/custom_registry/` 下生成专属领域/期刊配置文件与 `.md` 风格指南，并自动写入并关联到 `state.json["mode_guides"]`。

---

## 四、在一句话中自然指定监督模式与推进模式

- **引导审批模式（`guided`）：** `引导模式，帮我在理论物理的量子信息方向研究量子纠缠度量，面向 PRL，每步确认后再推进。`
- **全自动项目组合（`autonomous` + `portfolio`）：** `全自动在密码学领域同时维护多个独立课题，面向 CRYPTO。`
- **本地预览路由推断（不生成任何文件）：**
  ```bash
  python3 skills/autoresearch/scripts/ar_cli.py infer \
    --prompt "帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture"
  ```
