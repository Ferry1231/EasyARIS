# 在 Devin CLI 中安装 EasyARIS 自主科研技能

[英文版](../../install/devin.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `devin`
- **本仓库内置清单：** `.devin-plugin/plugin.json`
- **全局技能路径：** `~/.config/devin/skills/autoresearch`
- **项目内置路径：** `<repo>/.agents/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

---

## 方式 1：将安装提示词直接发送给 Devin CLI（最推荐）

将下面这句话直接发给 Devin CLI，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/devin.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：从 GitHub 安装原生命令行插件（`devin` 终端命令，直接从 GitHub 安装）

```bash
# 个人范围安装（同步至 Devin CLI 与云端会话）
devin plugins install Ferry1231/EasyARIS -y

# 或仅在当前机器实时软链接本地克隆目录
git clone https://github.com/Ferry1231/EasyARIS.git
devin plugins install --local ./EasyARIS
```

Devin CLI 会读取仓库根目录的 `.devin-plugin/plugin.json`，直接从 GitHub 或本地克隆目录加载 `skills/autoresearch/`，无需官方市场审核。

详细分步示例见：[从 GitHub 安装原生插件命令行示例](methods-examples.md#direct-cli)。

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：上传压缩包导入（图形界面）

在受限企业内网或沙箱环境中，可先导出 `./autoresearch-skill.zip` 再导入工作区。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.config/devin/skills/autoresearch）
./install.sh --software devin --scope global

# 项目内置安装（<repo>/.agents/skills/autoresearch）
./install.sh --software devin --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software devin -Scope global
.\install.ps1 -Software devin -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. 运行 `devin plugins list`，或在 Devin CLI 会话中查询可用技能列表，确认 `autoresearch` 已启用。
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
./install.sh --software devin --scope global --uninstall
```

若通过原生命令行 GitHub 插件或扩展安装，可使用以下命令更新或卸载：

```bash
# 更新
devin plugins update autoresearch
# 卸载
devin plugins uninstall autoresearch
```

## 软件与命令行说明

- 使用 `--local ./EasyARIS` 会直接软链接到本地仓库目录，修改自定义领域指南后下次会话即可实时生效。
