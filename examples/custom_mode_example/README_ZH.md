# 示例：手动注册可复用的自定义领域与期刊会议模式

[英文版](README.md) | **中文版**

本示例演示如何手动注册一个可跨项目复用的自定义领域（`quantum-information-engineering`）及自定义期刊（`prx-quantum`），系统会自动生成对应的 `.md` 风格指南文档并将其接入一句话自动推断。

> 说明：在日常使用时，只要通过 `ar_cli.py init --prompt "..."` 提出未收录的领域或期刊，系统也会自动在工作区 `<workspace>/.autoresearch/custom_registry/` 下完成即时定制。以下方式适用于希望在多个研究项目之间长期复用的自定义模式。

## 在独立自定义目录中运行（不改动主仓库）

```bash
# 1. 注册自定义领域并自动生成模式引导文档
python3 skills/autoresearch/scripts/ar_cli.py catalog \
  --custom-dir ./my_custom_modes \
  add-domain --from-json examples/custom_mode_example/custom_domain_spec.json

# 2. 在该领域下注册自定义期刊并自动生成期刊风格引导文档
python3 skills/autoresearch/scripts/ar_cli.py catalog \
  --custom-dir ./my_custom_modes \
  add-venue --from-json examples/custom_mode_example/custom_venue_spec.json

# 3. 验证一句话自动推断已立即识别新注册的自定义领域与期刊
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --custom-dir ./my_custom_modes \
  --prompt "帮我在量子纠错方向，完成一项面向 PRX Quantum 的研究"
```

去掉 `--custom-dir` 参数即可将自定义模式直接注册到 `skills/autoresearch/registry/custom/`，供全局所有研究项目复用。
