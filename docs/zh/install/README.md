# 安装中心：18 款智能体宿主与 7 种自建安装方式

[英文版](../../install/README.md) | **中文版**

EasyARIS（`Ferry1231/EasyARIS`）现已覆盖 **18 款主流编程智能体宿主**，且**全程不依赖任何官方商店审核**。仓库根目录直接提供各宿主的自建插件市场与原生插件清单，所有方式均指向同一份核心技能目录 `skills/autoresearch/`。

---

## 一、七种核心安装方式总览

可根据你的宿主软件与网络环境自由选择最顺手的方式：

| 序号 | 安装方式 | 核心命令或机制 | 适用场景 |
| :-: | :--- | :--- | :--- |
| **1** | **自建插件市场安装（命令行 / 交互界面）** | 添加本仓库为自建 GitHub 插件市场，再安装 `autoresearch@easyaris-marketplace` | Claude Code（`claude`）、Codex（`codex`）、Cursor（`cursor-agent`）、Factory Droid（`droid`）、GitHub Copilot CLI（`copilot`）、Grok Build CLI（`grok`）、TRAE CLI（`traecli`）、WorkBuddy / CodeBuddy Code CLI（`codebuddy`） |
| **2** | **原生插件或扩展命令行直装** | 由宿主命令行直接从 GitHub 仓库或本地克隆目录安装插件 | Antigravity（`agy`）、Devin CLI（`devin`）、Gemini CLI（`gemini`）、Kimi Code（`kimi`）、OpenCode（`opencode`）、Pi（`pi`）、Qwen Code（`qwen`）、Hermes Agent（`hermes`）、Muse（`muse`） |
| **3** | **发送安装提示词给智能体** | 复制一句安装指令发给智能体，令其抓取对应宿主的原始安装指南并自动执行 | 任意具备联网或终端能力的命令行或编辑器智能体，无需记忆路径 |
| **4** | **通过 `npx skills add` 安装** | `npx skills add Ferry1231/EasyARIS --skill autoresearch` | 希望用统一技能命令行快速安装到多款宿主 |
| **5** | **通过 `gh skill install` 安装** | `gh skill install Ferry1231/EasyARIS autoresearch --scope user`（需 `gh` 2.90 及以上） | 已登录 GitHub 命令行工具的开发者，支持 `--agent` 与 `--scope` |
| **6** | **压缩包导入（图形界面上传）** | 运行 `./install.sh --export-zip ./autoresearch-skill.zip` 后在软件界面上传 | WorkBuddy 桌面端、支持技能包上传的桌面与网页端、离线内网环境 |
| **7** | **手动安装与项目内置部署** | 克隆仓库、运行 `./install.sh` 或 `.\install.ps1`、或将技能目录直接放入项目 `.agents/skills/autoresearch` | 团队代码库共享、严格离线环境、自定义目录结构 |

---

## 二、18 款宿主独立中文安装文档索引（全面覆盖命令行与图形界面）

点击任意宿主查看对应的命令行指令、自建市场配置、验证、更新与卸载教程：

| 序号 | 宿主软件 | 命令行入口 | 推荐自建命令行安装方式 | 独立安装文档 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Claude Code** | `claude` | `claude plugin marketplace add Ferry1231/EasyARIS && claude plugin install autoresearch@easyaris-marketplace` | [Claude Code 安装指南](claude-code.md) |
| 2 | **Antigravity** | `agy` | `agy plugin install https://github.com/Ferry1231/EasyARIS` | [Antigravity 安装指南](antigravity.md) |
| 3 | **Codex（桌面端 / 命令行 / 编辑器）** | `codex` | `codex plugin marketplace add Ferry1231/EasyARIS`（随后 `/plugins`） | [Codex 安装指南](codex.md) |
| 4 | **Cursor（编辑器 / 命令行）** | `cursor-agent`（`agent`） | `cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS` 或 `npx skills add ... -a cursor` | [Cursor 安装指南](cursor.md) |
| 5 | **Devin CLI** | `devin` | `devin plugins install Ferry1231/EasyARIS -y` | [Devin CLI 安装指南](devin.md) |
| 6 | **Factory Droid** | `droid` | `droid plugin marketplace add https://github.com/Ferry1231/EasyARIS && droid plugin install autoresearch@easyaris-marketplace --scope user` | [Factory Droid 安装指南](factory-droid.md) |
| 7 | **Gemini CLI** | `gemini` | `gemini extensions install https://github.com/Ferry1231/EasyARIS` | [Gemini CLI 安装指南](gemini-cli.md) |
| 8 | **GitHub Copilot CLI** | `copilot` | `copilot plugin marketplace add Ferry1231/EasyARIS && copilot plugin install autoresearch@easyaris-marketplace`（或直接 `copilot plugin install Ferry1231/EasyARIS`） | [GitHub Copilot CLI 安装指南](github-copilot.md) |
| 9 | **Grok Build CLI** | `grok` | `grok plugin marketplace add Ferry1231/EasyARIS && grok plugin install autoresearch@easyaris-marketplace` | [Grok Build CLI 安装指南](grok-build.md) |
| 10 | **Kimi Code** | `kimi` | `kimi plugin install https://github.com/Ferry1231/EasyARIS` | [Kimi Code 安装指南](kimi-code.md) |
| 11 | **OpenCode** | `opencode`（`opencode2`） | 在 `opencode.json` 中直接配置 GitHub 仓库插件（兼容 V1 `"plugin"` 与 V2 2.0.4+ `"plugins"`） | [OpenCode 安装指南](opencode.md) |
| 12 | **Pi** | `pi` | `pi install git:github.com/Ferry1231/EasyARIS` | [Pi 安装指南](pi.md) |
| 13 | **Qwen Code** | `qwen` | `qwen extensions install https://github.com/Ferry1231/EasyARIS` | [Qwen Code 安装指南](qwen-code.md) |
| 14 | **Hermes Agent** | `hermes` | `hermes plugins install Ferry1231/EasyARIS --enable` | [Hermes Agent 安装指南](hermes.md) |
| 15 | **Muse** | `muse` | `muse plugins install ./EasyARIS && muse plugins approve autoresearch` | [Muse 安装指南](muse.md) |
| 16 | **TRAE / TRAE CLI** | `traecli`（`trae-cli`） | `traecli plugin marketplace add Ferry1231/EasyARIS && traecli plugin install autoresearch@easyaris-marketplace` | [TRAE 安装指南](trae.md) |
| 17 | **DeepSeek Harness（`dsh`）** | `dsh` | `./install.sh --host dsh --target-dir ~/.dsh/skills` + 可选 Cordis 桥接插件（`plugins/dsh/`） | [DeepSeek Harness 安装指南](dsh.md) |
| 18 | **WorkBuddy / CodeBuddy Code CLI** | `codebuddy` | `codebuddy plugin marketplace add Ferry1231/EasyARIS && codebuddy plugin install autoresearch@easyaris-marketplace`（桌面端可用压缩包上传） | [WorkBuddy 安装指南](workbuddy.md) |

---

## 三、通用前置条件

- 系统路径中已安装 **Python 3.10 及以上版本**（14 个核心工具脚本均只依赖标准库，无需额外安装第三方依赖包）。
- 可选增强工具（工作区初始化时会自动探测并记录）：`pdflatex` / `latexmk`、`pdftoppm`、`matplotlib`、`numpy`、`sympy`、`pytest`。
- 各宿主的诚实兼容性与实测说明请查阅：[兼容性与实测状态矩阵](../compatibility.md)。
