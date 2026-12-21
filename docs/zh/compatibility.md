# 软件兼容性与实测状态说明

[英文版](../compatibility.md) | **中文版**

EasyARIS 严格遵循如实标注原则：**除非在本地真实安装并运行过某款第三方软件，否则绝不宣称该软件已完成本地实测验证。**

---

## 一、本环境中已完成本地验证的模块

以下模块均已在 Linux（Ubuntu 24.04、Python 3.12、Node 22、`pytest`）环境中完成端到端自动化测试：

| 模块 | 验证状态 | 验证依据 |
| :--- | :---: | :--- |
| **核心本地 Python 工具链**（`skills/autoresearch/scripts/` 下 21 个纯标准库模块） | **已本地实测通过** | 全量自动化测试（`pytest -v` 与 `unittest`）及纯标准库依赖静态检查 |
| **未内置领域与期刊会议识别及自动定制**（`mode_router.py`、`init_project.py`、`catalog_manager.py`） | **已本地实测通过** | 端到端测试：自动识别未收录领域与期刊、生成工作区局部配置与 `.md` 风格指南、`state resume` 断点恢复与 `release` 打包 |
| **24 个内置一级学科 × 97 个顶会顶刊风格目录** | **已本地实测通过** | 自动化目录完整性与风格指南检查（`tests/test_modes_and_catalog.py`） |
| **科研诚信校验机制**（`state_manager.py`、`ledger_validator.py`、`run_recorder.py`、`handoff_builder.py`） | **已本地实测通过** | 回归测试：未解决严重问题拦截、拒绝虚构高分绕过、假设变更过期传播、实验运行记录校验、盲审材料去偏 |
| **23 款软件通用安装器与压缩包导出**（`installers/install_skill.py`、`install.sh`、`install.ps1`） | **已本地实测通过** | 覆盖全部 23 款软件家族（含 `codebuddy`、`qoder`、`qoder-cn`、`zcode`、`minimax-code`、`tokenworks` 目标、`--software`、`--install-plugin` 与各别名）的试运行、复制、软链接、路径去重、卸载与纯净压缩包导出测试 |
| **仓库根目录全部插件与自建市场清单**（24 份 JSON 清单含 7 套自建市场 + 词元工坊/DSH Cordis 组合包与 Hermes / OpenCode / Gemini 适配文件） | **已完成本地语法与注册校验** | JSON / YAML / JS / Python 语法检查、引用路径校验及 Cordis / Hermes 技能注册测试（`tests/test_manifests_and_bilingual.py`） |

---

## 二、23 款 AI 编程软件兼容性矩阵（覆盖桌面端、编辑器与命令行）

> **如实说明：** 当前隔离测试容器内未安装以下 23 款第三方 AI 编程软件，因此其实际运行状态均如实标注为**“按官方规范适配（未在本机实测）”**；仓库内的所有插件清单、Cordis/Hermes 入口脚本、目录结构与安装路径均已通过本地自动化校验。

| 序号 | 软件名称 | 命令行入口 | 自建市场 / 原生插件清单 | 技能目录（全局 / 项目内置） | 盲审隔离方式 | 实测状态 | 中文安装指南 |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Claude Code** | `claude` | `.claude-plugin/marketplace.json` + `plugin.json` | `~/.claude/skills/` · `.claude/skills/` | 原生独立子代理或独立非交互命令行 `claude -p` | 按官方规范适配（未在本机实测） | [安装文档](install/claude-code.md) |
| 2 | **Antigravity** | `agy` | `.antigravity-plugin/plugin.json` | `~/.gemini/config/skills/` · `.agents/skills/` | 独立子代理与 `/goal` 长任务会话 | 按官方规范适配（未在本机实测） | [安装文档](install/antigravity.md) |
| 3 | **Codex** | `codex` | `.agents/plugins/marketplace.json` + `.codex-plugin/plugin.json` | `~/.agents/skills/` · `.agents/skills/` | 独立非交互命令行 `codex exec` | 按官方规范适配（未在本机实测） | [安装文档](install/codex.md) |
| 4 | **Cursor / Grok Build 桌面端** | `cursor-agent`（`agent` / `grok`） | `.cursor-plugin/marketplace.json` + `plugin.json` | `~/.cursor/skills/` · `.cursor/skills/` | 新建隔离对话、`cursor-agent --print` 或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/cursor.md) |
| 5 | **Devin CLI** | `devin` | `.devin-plugin/plugin.json` | `~/.config/devin/skills/` · `.agents/skills/` | 新建独立会话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/devin.md) |
| 6 | **Factory Droid** | `droid` | `.claude-plugin/marketplace.json` + `plugin.json` | `~/.factory/skills/` · `.factory/skills/` | 新建独立会话或子代理委派 | 按官方规范适配（未在本机实测） | [安装文档](install/factory-droid.md) |
| 7 | **Gemini CLI** | `gemini` | `gemini-extension.json` + `GEMINI.md`（须位于根目录） | `~/.gemini/skills/` · `.gemini/skills/` | 独立非交互会话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/gemini-cli.md) |
| 8 | **GitHub Copilot CLI** | `copilot` | `.github/plugin/marketplace.json` + `plugin.json`（及 `.claude-plugin/`） | `~/.copilot/skills/` · `.github/skills/` | 新建独立会话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/github-copilot.md) |
| 9 | **Grok Build CLI** | `grok` | `.grok-plugin/marketplace.json` + `plugin.json` + `plugin-index.json`（需 `--trust`） | `~/.grok/skills/` · `.grok/skills/` | 新建独立会话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/grok-build.md) |
| 10 | **Kimi Code** | `kimi` | `.kimi-plugin/plugin.json` | `~/.kimi/skills/` · `.kimi/skills/` | Kimi 子代理或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/kimi-code.md) |
| 11 | **OpenCode** | `opencode`（`opencode2`） | `package.json` + `.opencode/plugins/autoresearch.js` | `~/.config/opencode/skills/` · `.opencode/skills/` | 子任务会话或新建独立会话 | 按官方规范适配（未在本机实测） | [安装文档](install/opencode.md) |
| 12 | **Pi** | `pi` | `package.json`（`pi.skills` 映射） | `~/.pi/agent/skills/` · `.pi/skills/` | 新建独立会话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/pi.md) |
| 13 | **Qwen Code** | `qwen` | `qwen-extension.json`（须位于根目录）+ `.claude-plugin/plugin.json` | `~/.qwen/skills/` · `.qwen/skills/` | 新建独立会话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/qwen-code.md) |
| 14 | **Hermes Agent** | `hermes` | `.hermes-plugin/plugin.yaml` + `__init__.py` | `~/.hermes/skills/` · `.hermes/skills/` | 子代理隔离（自动跳过子代理引导注入） | 按官方规范适配（未在本机实测） | [安装文档](install/hermes.md) |
| 15 | **Muse** | `muse` | `.muse-plugin/plugin.json` | `~/.muse/skills/` · `.muse/skills/` | 新建独立会话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/muse.md) |
| 16 | **TRAE / TRAE CLI** | `traecli`（`trae-cli`） | `.agents/plugins/marketplace.json` + `.codex-plugin/plugin.json` | `~/.trae/skills/` · `.trae/skills/` | 新建隔离终端/对话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/trae.md) |
| 17 | **DeepSeek Harness（`dsh`）** | `dsh` | `package.json`（`dsh.bundle`）+ `cordis.patch.yml` + `plugins/dsh/index.js` | `~/.dsh/skills/` · `.dsh/skills/`（或 `~/.agents/skills/`） | 新建独立会话、子代理或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/dsh.md) |
| 18 | **WorkBuddy / CodeBuddy Code CLI** | `codebuddy` | `.codebuddy-plugin/marketplace.json` + `plugin.json` + 压缩包 | `~/.workbuddy/skills/` · `~/.codebuddy/skills/` | 新建隔离终端/对话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/workbuddy.md) |
| 19 | **Qoder 国际版** | `qoder`（`qodercli`） | `.qoder-plugin/marketplace.json` + `plugin.json` | `~/.qoder/skills/` · `.qoder/skills/` | 新建隔离终端/对话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/qoder.md) |
| 20 | **Qoder CN 国内版** | `qodercn`（`qoderclicn`） | `.qoder-plugin/marketplace.json` + `plugin.json` | `~/.qoder-cn/skills/` · `.qoder/skills/` | 新建隔离终端/对话或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/qoder-cn.md) |
| 21 | **ZCode（桌面端 / 命令行）** | `zcode` | `.zcode-plugin/plugin.json` + `.claude-plugin/marketplace.json` | `~/.zcode/skills/` · `.zcode/skills/` | 原生 ZCode 子代理、新建任务或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/zcode.md) |
| 22 | **MiniMax Code（桌面端 / 命令行）** | `mcode` | `.minimax-plugin/plugin.json`（Plugin V1）+ `.claude-plugin/marketplace.json` | `~/.agents/skills/` · `.minimax/skills/`（+ `~/.minimax/plugins/`） | 原生子代理、无头命令行 `mcode exec` 或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/minimax-code.md) |
| 23 | **中国科大词元工坊（USTC TokenWorks）** | 桌面端 / `tokenworks` | `package.json`（`dsh.bundle`）+ `cordis.patch.yml` + `plugins/dsh/index.js` + `locale/*.json` | `tokenworks-desktop-harness/skills/` · `.dsh/skills/`（或 `~/.agents/skills/`） | 新建桌面独立会话、子代理或独立视角复核 | 按官方规范适配（未在本机实测） | [安装文档](install/tokenworks.md) |

---

## 三、可选工具缺失时的自动兼容处理

在初始化阶段运行 `ar_cli.py probe` 会把本机工具情况写入 `environment_capabilities.json`：
- 缺少 `pdflatex` 或 `latexmk`：仍可完成论文源码生成与 `paper-audit` 静态检查，编译步骤如实标记为跳过而不造假。
- 缺少 `pdftoppm`：仍可运行绘图脚本与源码检查，300 DPI 图片视觉核查会清晰提示缺少渲染工具。
- 缺少 `matplotlib`、`sympy` 或 `numpy`：纯标准库精确计算、结论核验清单检查、实验运行记录校验与最终打包均正常运行。
