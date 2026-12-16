# 在 Gemini CLI 中安装 EasyARIS 自主科研技能

[英文版](../../install/gemini-cli.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `gemini`
- **本仓库内置清单：** `gemini-extension.json` 与根目录 `GEMINI.md`
- **全局技能路径：** `~/.gemini/skills/autoresearch`
- **项目内置路径：** `<repo>/.gemini/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

---

## 方式 1：将安装提示词直接发送给 Gemini CLI（最推荐）

将下面这句话直接发给 Gemini CLI，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/gemini-cli.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：从 GitHub 安装原生命令行扩展（`gemini` 终端命令，直接从 GitHub 安装）

```bash
# 通过 Gemini CLI 直接从 GitHub 安装
gemini extensions install https://github.com/Ferry1231/EasyARIS

# 若尚未发布 GitHub 发行版本，可显式指定主分支
gemini extensions install https://github.com/Ferry1231/EasyARIS --ref=main

# 或从本地克隆目录安装（开发调试可用 `gemini extensions link ./EasyARIS`）
git clone https://github.com/Ferry1231/EasyARIS.git
gemini extensions install ./EasyARIS
```

Gemini CLI 会直接加载仓库根目录的 `gemini-extension.json` 与 `GEMINI.md`（其中通过 `@./skills/autoresearch/SKILL.md` 引入科研技能），并自动发现根目录下的 `skills/` 目录，无需官方市场审核。

详细分步示例见：[从 GitHub 安装原生插件命令行示例](methods-examples.md#direct-cli)。

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a gemini-cli
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent gemini-cli --scope user
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：上传压缩包导入（图形界面）

离线环境下可导出 `./autoresearch-skill.zip` 并解压至 `~/.gemini/skills/`。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.gemini/skills/autoresearch）
./install.sh --software gemini-cli --scope global

# 项目内置安装（<repo>/.gemini/skills/autoresearch）
./install.sh --software gemini-cli --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software gemini-cli -Scope global
.\install.ps1 -Software gemini-cli -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. 运行 `gemini extensions list`（或在 Gemini CLI 中询问已加载的扩展与技能），确认 `autoresearch` 已启用。
2. 使用一句话直接启动科研流程：

```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```

3. 或尝试内置 24 个学科之外的领域，体验自动定制领域模板与风格指南：

```text
帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture。
```

## 更新与卸载

```bash
# 卸载通过通用脚本安装的本地目录副本
./install.sh --software gemini-cli --scope global --uninstall
```

若通过原生命令行 GitHub 插件或扩展安装，可使用以下命令更新或卸载：

```bash
# 更新
gemini extensions update autoresearch
# 卸载
gemini extensions uninstall autoresearch
```

## 软件与命令行说明

- **为什么 `gemini-extension.json` 必须位于仓库根目录，而不能单独放进子文件夹？** Gemini CLI 官方扩展规范强制要求直接安装 GitHub 仓库时，清单文件位于 `<repo>/gemini-extension.json`（与根目录 `GEMINI.md` 及 `skills/` 同级）；一旦移入 `.gemini-plugin/` 等子文件夹，直接执行 `gemini extensions install https://github.com/Ferry1231/EasyARIS` 将因找不到清单而失败。
- 请确保运行 `gemini` 的终端环境中已配置 Python 3.10 及以上版本，以便正常调用本地校验工具 `ar_cli.py`。
