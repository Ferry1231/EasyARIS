# 出版级科研配图美学与质量检查指南

[英文版](../figure-aesthetics-guide.md) | **中文版**

本指南总结了 EasyARIS 内置的出版级科研配图规范（对应智能体参考手册 `skills/autoresearch/references/figure-studio.md`），核心目标是彻底消除模糊、拥挤、裁切、字号失调与误导性标注等常见图表缺陷。

---

## 一、两大互补绘图通道

1. **概念与架构示意图（原生 LaTeX TikZ）：**
   - 适用于方法总览图、定理依赖图、状态机流程与系统架构图。
   - 具备矢量无损缩放特性，与正文共享字体与数学符号（可直接引用 `macros.tex`）。
   - 起步模板位于 `skills/autoresearch/assets/templates/tikz_teaser_starter.tex`。
2. **定量实验数据图（解耦 Matplotlib 脚本）：**
   - 严禁把模型训练或求解逻辑写进绘图脚本。
   - 必须从已封印的 `runs/<run-id>/plot_data/` 读取数据文件，再独立绘制高分辨率矢量 PDF 与 PNG 图表。
   - 起步模板位于 `skills/autoresearch/assets/templates/matplotlib_pub_starter.py`。

---

## 二、十项出版级视觉质量红线

每一幅进入论文正文的图表都必须通过以下 10 项核查：

1. **零文字遮挡与重叠：** 标题、坐标轴标签、刻度、图例与数据标注互不压盖。
2. **箭头与连线路径清晰：** 折线与连接箭头不穿越文本方框或无关节点。
3. **充足内边距：** 每个方框、标签与子图边框内部保留不少于 4 至 5 磅的呼吸留白。
4. **零边框与图例裁切：** 导出时使用紧致边界与安全外边距，并在高分辨率图片边缘逐一复核。
5. **对数坐标刻度可读：** 既不出现密集挤在一起的次刻度数字，也不出现空白无参考的跨越数量级。
6. **数学与比例诚实：** 括号范围、误差带、间隙箭头与堆叠比例严格忠实于真实数值与公式定义。
7. **印刷字号协调统一：** 缩放到论文最终栏宽或页宽后，正文字号保持在 7.5 至 8.5 磅，主墨色采用深炭灰 `#1E293B`。
8. **多子图基线严格对齐：** 子图标号 `(a)`、`(b)`、`(c)` 与外框边缘在水平和垂直方向完全齐平。
9. **科学含义标注诚实：** 明确区分有限网格或数值搜索下界与解析理论证书，明确区分微小非零残差与精确零值。
10. **色盲友好且黑白打印清晰：** 使用无障碍调色板，并同时配合不同线型与散点标记，保证灰度打印依然清晰可辨。

---

## 三、双轮 300 DPI 图片视觉巡检闭环

所有进入正文的图表都须经过至少两轮 `ar_cli.py fig-render` 渲染与人工/视觉复查：

```bash
# 第一轮：编译 TikZ 或执行 Matplotlib 脚本，生成 300 DPI 图片与质检报告
python3 skills/autoresearch/scripts/ar_cli.py fig-render \
  --input manuscript/figures/fig1_teaser.tex \
  --out-dir manuscript/figures/qa_pass1 \
  --pass-index 1

# 检查第一轮 300 DPI 图片 -> 修复留白、刻度与标注 -> 执行第二轮复检
python3 skills/autoresearch/scripts/ar_cli.py fig-render \
  --input manuscript/figures/fig1_teaser.tex \
  --out-dir manuscript/figures/qa_pass2 \
  --pass-index 2
```
