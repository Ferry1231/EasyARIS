# 使用示例目录

[英文版](README.md) | **中文版**

本目录提供清晰直观的实用示例，演示如何用一句话在四级研究起点（`domain-driven`、`direction-driven`、`topic-driven`、`idea-driven`）、三种监督模式、四种推进策略以及未内置领域自动定制与手动扩展场景下使用 EasyARIS。

| 示例文档 | 演示内容 |
| :--- | :--- |
| [四级研究起点快捷提示词示例](quickstart_prompts_zh.md) | 覆盖一级学科、研究方向、具体课题、具体方案及未内置领域自动定制的完整中文一句话示例与路由结果。 |
| [自定义领域与期刊扩展示例](custom_mode_example/README_ZH.md) | 手动注册可复用的自定义领域（`quantum-information-engineering`）与自定义期刊（`prx-quantum`）并自动生成风格指南文档。 |

> 自动化回归测试数据（`replay_negative_gate`、`replay_stale_claim` 与 `smoke_math_project`）统一存放在 [`tests/fixtures/`](../tests/fixtures/) 目录供 `pytest` 与 `unittest` 调用。
