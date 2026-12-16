# 安装中心：18 款智能体宿主与 7 种自建安装方式

[英文版](../../install/README.md) | **中文版**

EasyARIS（`Ferry1231/EasyARIS`）现已覆盖 **18 款主流编程智能体宿主**，且**全程不依赖任何官方商店审核**。仓库根目录直接提供各宿主的自建插件市场与原生插件清单，所有方式均指向同一份核心技能目录 `skills/autoresearch/`。

---

## 一、七种核心安装方式总览

可根据你的宿主软件与网络环境自由选择最顺手的方式：

| 序号 | 安装方式 | 核心命令或机制 | 适用场景 |
| :-: | :--- | :--- | :--- |
| **1** | **自建插件市场安装** | 添加本仓库为自建 GitHub 插件市场，再安装 `autoresearch@easyaris-marketplace` | Claude Code、Codex、GitHub Copilot CLI、Factory Droid、Grok Build CLI |
| **2** | **原生插件或扩展直装** | 由宿主软件直接从 GitHub 仓库或本地克隆目录安装插件 | Antigravity、Devin CLI、Gemini CLI、Kimi Code、OpenCode、Pi、Qwen Code、Hermes Agent、Muse |
| **3** | **发送安装提示词给智能体** | 复制一句安装指令发给智能体，令其抓取对应宿主的原始安装指南并自动执行 | 任意具备联网或终端能力的智能体，无需记忆路径 |
| **4** | **通过 `npx skills add` 安装** | `npx skills add Ferry1231/EasyARIS --skill autoresearch` | 希望用统一技能命令行快速安装到多款宿主 |
| **5** | **通过 `gh skill install` 安装** | `gh skill install Ferry1231/EasyARIS autoresearch --scope user`（需 `gh` 2.90 及以上） | 已登录 GitHub 命令行工具的开发者，支持 `--agent` 与 `--scope` |
| **6** | **压缩包导入（图形界面上传）** | 运行 `./install.sh --export-zip ./autoresearch-skill.zip` 后在软件界面上传 | WorkBuddy、支持技能包上传的桌面与网页端、离线内网环境 |
| **7** | **手动安装与项目内置部署** | 克隆仓库、运行 `./install.sh` 或 `.\install.ps1`、或将技能目录直接放入项目 `.agents/skills/autoresearch` | 团队代码库共享、严格离线环境、自定义目录结构 |

---

## 二、18 款宿主独立中文安装文档索引

点击任意宿主查看对应的专属安装、验证、更新与卸载教程：

| 序号 | 宿主软件 | 推荐自建安装方式 | 独立安装文档 |
| :-: | :--- | :--- | :--- |
| 1 | **Claude Code** | 自建插件市场（`/plugin marketplace add Ferry1231/EasyARIS`） | [Claude Code 安装指南](claude-code.md) |
| 2 | **Antigravity** | 原生直装（`agy plugin install https://github.com/Ferry1231/EasyARIS`） | [Antigravity 安装指南](antigravity.md) |
| 3 | **Codex（桌面端 / 命令行 / 编辑器）** | 自建插件市场（`codex plugin marketplace add Ferry1231/EasyARIS`） | [Codex 安装指南](codex.md) |
| 4 | **Cursor** | `npx skills add` / `gh skill install --agent cursor` / `.cursor/skills/` | [Cursor 安装指南](cursor.md) |
| 5 | **Devin CLI** | 原生直装（`devin plugins install Ferry1231/EasyARIS`） | [Devin CLI 安装指南](devin.md) |
| 6 | **Factory Droid** | 自建插件市场（`droid plugin marketplace add https://github.com/Ferry1231/EasyARIS`） | [Factory Droid 安装指南](factory-droid.md) |
| 7 | **Gemini CLI** | 原生扩展直装（`gemini extensions install https://github.com/Ferry1231/EasyARIS`） | [Gemini CLI 安装指南](gemini-cli.md) |
| 8 | **GitHub Copilot CLI** | 自建插件市场（`copilot plugin marketplace add Ferry1231/EasyARIS`） | [GitHub Copilot CLI 安装指南](github-copilot.md) |
| 9 | **Grok Build CLI** | 自建插件市场（`grok plugin marketplace add Ferry1231/EasyARIS`） | [Grok Build CLI 安装指南](grok-build.md) |
| 10 | **Kimi Code** | 原生插件直装（`/plugins install https://github.com/Ferry1231/EasyARIS`） | [Kimi Code 安装指南](kimi-code.md) |
| 11 | **OpenCode** | 在 `opencode.json` 中直接配置 GitHub 仓库插件（兼容 V1 与 V2 2.0.4+） | [OpenCode 安装指南](opencode.md) |
| 12 | **Pi** | 原生包直装（`pi install git:github.com/Ferry1231/EasyARIS`） | [Pi 安装指南](pi.md) |
| 13 | **Qwen Code** | 原生扩展直装（`qwen extensions install Ferry1231/EasyARIS`） | [Qwen Code 安装指南](qwen-code.md) |
| 14 | **Hermes Agent** | 原生插件直装（`hermes plugins install Ferry1231/EasyARIS --enable`） | [Hermes Agent 安装指南](hermes.md) |
| 15 | **Muse** | 克隆后本地原生插件安装（`muse plugins install ./EasyARIS && muse plugins approve autoresearch`） | [Muse 安装指南](muse.md) |
| 16 | **TRAE** | `npx skills add` / `./install.sh --host trae` / `.trae/skills/` | [TRAE 安装指南](trae.md) |
| 17 | **DeepSeek Harness（`dsh`）** | `./install.sh --host dsh` + 可选 Cordis 桥接插件（`plugins/dsh/`） | [DeepSeek Harness 安装指南](dsh.md) |
| 18 | **WorkBuddy** | 压缩包图形界面导入（`./install.sh --export-zip ./autoresearch-skill.zip`） | [WorkBuddy 安装指南](workbuddy.md) |

---

## 三、通用前置条件

- 系统路径中已安装 **Python 3.10 及以上版本**（14 个核心工具脚本均只依赖标准库，无需额外安装第三方依赖包）。
- 可选增强工具（工作区初始化时会自动探测并记录）：`pdflatex` / `latexmk`、`pdftoppm`、`matplotlib`、`numpy`、`sympy`、`pytest`。
- 各宿主的诚实兼容性与实测说明请查阅：[兼容性与实测状态矩阵](../compatibility.md)。
