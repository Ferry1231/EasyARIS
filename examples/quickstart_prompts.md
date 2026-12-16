# Quickstart Prompts: Four-Level Entry Granularity (`Domain -> Direction -> Topic -> Idea`)

You never need to fill out a configuration form. Start with one natural sentence at whichever level of clarity you currently have — the router infers the entry mode, oversight mode, progression strategy, domain style guide, and target venue playbook automatically.

---

## 1. The Four-Level Research Granularity Spectrum

| Domain（一级学科） | Direction（研究方向） | Topic（具体课题） | Idea（具体方案/假设） |
| :--- | :--- | :--- | :--- |
| 人工智能 | 多模态大模型 | 视觉幻觉 | 基于跨模态一致性的幻觉抑制方法 |
| 人工智能 | Agent | 持续学习 | 基于历史交互反馈的自适应经验选择 |
| 数学 | 组合数学 | 极值超图理论 | 利用稀疏 SOS 证书改进特定超图的 Turán 密度上界 |
| 理论物理 | 量子信息 | 量子纠缠度量 | 构造特定量子态纠缠度的可计算上下界 |
| 计算机系统 | LLM 推理系统 | KV Cache 管理 | 基于访问模式预测的动态缓存调度 |
| 运筹学 | 最优传输 | 多边际鞅最优传输 | 基于链式稀疏 SOS 的数据驱动可认证界 |

---

## 2. Single-Sentence Prompt Examples (Try with `ar_cli.py infer`)

### Level 1 — `domain-driven`（仅给出模糊的一级学科）
```text
帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。
```
- **Auto-inferred:** `entry_mode=domain-driven` · `mode=review-on-demand` · `progression_mode=adaptive` · `domain=artificial-intelligence` · `venue=neurips`
- **Agent behavior:** Uses the AI + NeurIPS style guides to scout multiple high-value Directions & Topics, runs early baseline/feasibility probes, prunes weak directions, and converges onto the strongest surviving topic.

### Level 2 — `direction-driven`（明确研究方向 / 子领域）
```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```
```text
帮我在人工智能的多模态大模型方向，完成一项面向 CVPR 的研究。
```
```text
帮我在运筹学的最优传输方向，完成一项面向 Mathematical Programming 的研究。
```
- **Auto-inferred:** `entry_mode=direction-driven` · `mode=review-on-demand` · `progression_mode=adaptive`
- **Agent behavior:** Skips broad discipline brainstorming, maps 3–6 sharp open Topics within that Direction, evaluates early falsification/baseline evidence, and concentrates resources on the best Topic.

### Level 3 — `topic-driven`（明确具体研究问题 / 课题）
```text
帮我在 LLM 推理系统中研究 KV Cache 管理问题，面向 OSDI。
```
```text
帮我研究极值超图理论，面向 Advances in Mathematics。
```
```text
帮我研究多边际鞅最优传输问题，面向 Mathematical Finance。
```
- **Auto-inferred:** `entry_mode=topic-driven` · `mode=review-on-demand` · `progression_mode=multi-candidate`
- **Agent behavior:** Formulates 2–4 competing Ideas (mechanisms/proofs/algorithms) targeting that exact Topic and prunes weaker ideas strictly on early objective evidence.

### Level 4 — `idea-driven`（已有具体核心方法 / 证明思路）
```text
基于跨模态一致性的视觉幻觉抑制方法，帮我面向 NeurIPS 验证并完成研究。
```
```text
利用稀疏 SOS 证书改进特定超图的 Turán 密度上界，面向 JAMS。
```
```text
基于访问模式预测的动态 KV Cache 缓存调度，面向 OSDI。
```
- **Auto-inferred:** `entry_mode=idea-driven` · `mode=review-on-demand` · `progression_mode=focused`
- **Agent behavior:** Does not brainstorm unrelated topics — runs a targeted novelty + trivial-baseline sanity check directly on your idea, then drills straight into `SPECIFY -> RED_TEAM -> EXECUTE -> VERIFY`.

---

## 3. Controlling Oversight & Progression Naturally in One Sentence

- **Guided oversight (`guided`):** *"引导模式，帮我在理论物理的量子信息方向研究量子纠缠度量，面向 PRL，每步确认后再推进。"*
- **Autonomous portfolio (`autonomous` + `portfolio`):** *"全自动在人工智能的 Agent 方向同时维护多个独立课题，面向 ICML。"*
- **Inspect inference locally without creating files:**
  ```bash
  python3 skills/autoresearch/scripts/ar_cli.py infer \
    --prompt "帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究"
  ```
