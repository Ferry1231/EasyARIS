# 安装中心：23 款 AI 编程软件与 7 种安装方式

[英文版](../../install/README.md) | **中文版**

EasyARIS（`Ferry1231/EasyARIS`）现已支持 **23 款主流 AI 编程软件**，且**全程不依赖任何官方商店审核**。仓库根目录已内置各软件的自建插件市场与原生插件清单，所有方式均指向同一份核心技能目录 `skills/autoresearch/`。

> **初次安装想看完整操作示例？** 请查阅 [各安装方式分步使用示例](methods-examples.md)，涵盖**向智能体发提示词（最推荐）**、各类命令行、ZIP 压缩包图形上传、离线解压与通用脚本安装的完整演示。

---

## 一、七种核心安装方式总览

请为每款软件**任选一种**最顺手的方式：

| 序号 | 安装方式 | 核心命令或机制 | 适用软件与场景 | 分步使用示例 |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **发送安装提示词给智能体（最推荐）** | 复制一句安装指令发给智能体，让它读取对应软件的安装指南并自动执行 | 零门槛、无需记忆路径与参数，适用于所有具备联网或终端能力的软件 | [查看示例](methods-examples.md#agent-prompt) |
| **2** | **自建插件市场安装（命令行 / 交互界面）** | 添加本仓库为自建 GitHub 插件市场，再安装 `autoresearch@easyaris-marketplace` | Claude Code（`claude`）、Codex（`codex`）、Cursor / Grok Build 桌面端（`cursor-agent`）、Factory Droid（`droid`）、GitHub Copilot CLI（`copilot`）、Grok Build CLI（`grok`）、MiniMax Code 桌面端（`mcode`）、Qoder（`qoder`）、Qoder CN（`qodercn`）、TRAE CLI（`traecli`）、WorkBuddy / CodeBuddy Code CLI（`codebuddy`）、ZCode（`zcode`） | [查看示例](methods-examples.md#custom-marketplace) |
| **3** | **从 GitHub 安装原生插件或扩展** | 由软件命令行或插件管理页直接从 GitHub 仓库或本地克隆目录安装插件 | Antigravity（`agy`）、DeepSeek Harness（`dsh`）、Devin CLI（`devin`）、Gemini CLI（`gemini`）、Kimi Code（`kimi`）、MiniMax Code 命令行（`mcode` 本地 V1 插件）、OpenCode（`opencode`）、Pi（`pi`）、Qwen Code（`qwen`）、Hermes Agent（`hermes`）、Muse（`muse`）、中国科大词元工坊（USTC TokenWorks 插件页） | [查看示例](methods-examples.md#direct-cli) |
| **4** | **通过 `npx skills add` 安装** | `npx skills add Ferry1231/EasyARIS --skill autoresearch` | 希望用统一技能命令行快速安装到多款软件（需 Node.js 22.20 及以上） | [查看示例](methods-examples.md#npx-skills) |
| **5** | **通过 `gh skill install` 安装** | `gh skill install Ferry1231/EasyARIS autoresearch --scope user`（需 `gh` 2.90 及以上） | 已登录 GitHub 命令行工具的用户，支持 `--agent` 与 `--scope` | [查看示例](methods-examples.md#gh-skill) |
| **6** | **上传压缩包导入（图形界面）** | 运行 `./install.sh --export-zip ./autoresearch-skill.zip` 后在软件界面上传或导入目录 | WorkBuddy 桌面端、中国科大词元工坊（「导入文件夹」）、Qoder / Qoder CN 编辑器上传插件、支持技能包上传的桌面与网页端、离线内网环境 | [查看示例](methods-examples.md#zip-upload) |
| **7** | **手动安装与项目内置部署** | 克隆仓库、运行 `./install.sh --software <软件名>` 或 `.\install.ps1 -Software <软件名>`、或将技能目录放入项目 `.agents/skills/autoresearch` | 团队代码库共享、离线电脑、自定义目录结构 | [查看示例](methods-examples.md#manual-install) |

---

## 二、23 款软件独立中文安装文档索引（覆盖桌面端、编辑器与命令行）

点击任意软件查看对应的命令行指令、自建市场配置、验证、更新与卸载教程：

| 序号 | 软件名称 | 命令行入口 | 推荐安装方式 | 独立安装文档 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Claude Code** | `claude` | `claude plugin marketplace add Ferry1231/EasyARIS && claude plugin install autoresearch@easyaris-marketplace` | [Claude Code 安装指南](claude-code.md) |
| 2 | **Antigravity** | `agy` | `agy plugin install https://github.com/Ferry1231/EasyARIS` | [Antigravity 安装指南](antigravity.md) |
| 3 | **Codex（桌面端 / 命令行 / 编辑器）** | `codex` | `codex plugin marketplace add Ferry1231/EasyARIS`（随后在 `/plugins` 启用） | [Codex 安装指南](codex.md) |
| 4 | **Cursor / Grok Build 桌面端** | `cursor-agent`（`agent` / `grok`） | `cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS`（Grok Build 2.0 命令行：`grok plugin install ... --trust`） | [Cursor / Grok Build 桌面端安装指南](cursor.md) |
| 5 | **Devin CLI** | `devin` | `devin plugins install Ferry1231/EasyARIS -y` | [Devin CLI 安装指南](devin.md) |
| 6 | **Factory Droid** | `droid` | `droid plugin marketplace add https://github.com/Ferry1231/EasyARIS && droid plugin install autoresearch@easyaris-marketplace --scope user` | [Factory Droid 安装指南](factory-droid.md) |
| 7 | **Gemini CLI** | `gemini` | `gemini extensions install https://github.com/Ferry1231/EasyARIS` | [Gemini CLI 安装指南](gemini-cli.md) |
| 8 | **GitHub Copilot CLI** | `copilot` | `copilot plugin marketplace add Ferry1231/EasyARIS && copilot plugin install autoresearch@easyaris-marketplace`（或直接 `copilot plugin install Ferry1231/EasyARIS`） | [GitHub Copilot CLI 安装指南](github-copilot.md) |
| 9 | **Grok Build CLI** | `grok` | `grok plugin marketplace add Ferry1231/EasyARIS && grok plugin install autoresearch@easyaris-marketplace --trust` | [Grok Build CLI 安装指南](grok-build.md) |
| 10 | **Kimi Code** | `kimi` | `kimi plugin install https://github.com/Ferry1231/EasyARIS` | [Kimi Code 安装指南](kimi-code.md) |
| 11 | **OpenCode** | `opencode`（`opencode2`） | 在 `opencode.json` 中直接配置 GitHub 仓库插件（兼容 V1 `"plugin"` 与 V2 2.0.4+ `"plugins"`） | [OpenCode 安装指南](opencode.md) |
| 12 | **Pi** | `pi` | `pi install git:github.com/Ferry1231/EasyARIS` | [Pi 安装指南](pi.md) |
| 13 | **Qwen Code** | `qwen` | `qwen extensions install https://github.com/Ferry1231/EasyARIS` | [Qwen Code 安装指南](qwen-code.md) |
| 14 | **Hermes Agent** | `hermes` | `hermes plugins install Ferry1231/EasyARIS --enable` | [Hermes Agent 安装指南](hermes.md) |
| 15 | **Muse** | `muse` | `muse plugins install ./EasyARIS && muse plugins approve autoresearch` | [Muse 安装指南](muse.md) |
| 16 | **TRAE / TRAE CLI** | `traecli`（`trae-cli`） | `traecli plugin marketplace add Ferry1231/EasyARIS && traecli plugin install autoresearch@easyaris-marketplace` | [TRAE 安装指南](trae.md) |
| 17 | **DeepSeek Harness（`dsh`）** | `dsh` | `dsh plugin add github:Ferry1231/EasyARIS`（或 `./install.sh --software dsh --target-dir ~/.dsh/skills`） | [DeepSeek Harness 安装指南](dsh.md) |
| 18 | **WorkBuddy / CodeBuddy Code CLI** | `codebuddy` | `codebuddy plugin marketplace add Ferry1231/EasyARIS && codebuddy plugin install autoresearch@easyaris-marketplace`（桌面端可上传压缩包） | [WorkBuddy 安装指南](workbuddy.md) |
| 19 | **Qoder 国际版（编辑器 / 命令行）** | `qoder`（`qodercli`） | `qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git && qoder plugins install autoresearch@easyaris-marketplace` | [Qoder 国际版安装指南](qoder.md) |
| 20 | **Qoder CN 国内版（编辑器 / 命令行）** | `qodercn`（`qoderclicn`） | `qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git && qodercn plugins install autoresearch@easyaris-marketplace` | [Qoder CN 国内版安装指南](qoder-cn.md) |
| 21 | **ZCode（桌面端 / 命令行）** | `zcode` | `zcode plugins marketplace add Ferry1231/EasyARIS && zcode plugins install autoresearch@easyaris-marketplace --scope user`（桌面端：**插件市场 -> 添加 -> 添加插件市场**） | [ZCode 安装指南](zcode.md) |
| 22 | **MiniMax Code（桌面端 / `mcode` 命令行）** | `mcode` | `./install.sh --software minimax-code --scope global --install-plugin`（桌面端：**插件 -> 添加市场 -> `Ferry1231/EasyARIS`**；命令行：`mcode plugin enable autoresearch@local`） | [MiniMax Code 安装指南](minimax-code.md) |
| 23 | **中国科大词元工坊（USTC TokenWorks）** | 桌面端 / `tokenworks` | **插件 -> 添加插件** 粘贴 `https://github.com/Ferry1231/EasyARIS`（或 **技能 -> 导入文件夹** / `./install.sh --software tokenworks --scope global`） | [中国科大词元工坊安装指南](tokenworks.md) |

---

## 三、通用前置条件

- 系统路径中已安装 **Python 3.10 及以上版本**（`skills/autoresearch/scripts/` 下全部核心工具脚本均仅依赖标准库，无需额外安装第三方包）。
- 可选增强工具（工作区初始化时会自动检测并记录）：`pdflatex` / `latexmk`、`pdftoppm`、`matplotlib`、`numpy`、`sympy`、`pytest`。
- 各软件的兼容性与实测状态说明请查阅：[软件兼容性与实测状态说明](../compatibility.md)。

---

## 四、如何更新已安装的技能

- **最省心（所有软件通用）：** 直接发一句话给当前 AI 智能体：“请把当前软件里已安装的 EasyARIS autoresearch 技能更新到 https://github.com/Ferry1231/EasyARIS 的最新版本，并确认加载正常。”
- **内置一键自更新命令行（即使当初没克隆本仓库也能用）：**
  ```bash
  easyaris update --check
  easyaris update --all-installed
  # 或者直接运行已安装技能目录里的脚本：
  python3 <skill_dir>/scripts/ar_cli.py update --all-installed
  ```
- **克隆仓库通用更新脚本：** `./install.sh --update`（macOS / Linux）或 `.\install.ps1 -Update`（Windows）会自动 `git pull` 并刷新本机已检测到的全部技能副本；如需给图形界面重新上传压缩包，加上 `--export-zip ./autoresearch-skill.zip`。
- **原生插件 / 命令行工具：** 使用对应软件的更新命令（如 `claude plugin update autoresearch@easyaris-marketplace`、`zcode plugins update autoresearch@easyaris-marketplace`、`grok plugin update autoresearch@easyaris-marketplace`、`qoder plugins update autoresearch@easyaris-marketplace`、`gemini extensions update autoresearch`、`qwen extensions update autoresearch`、`npx skills add Ferry1231/EasyARIS --skill autoresearch` 或 `gh skill install Ferry1231/EasyARIS autoresearch --scope user --force`）。

