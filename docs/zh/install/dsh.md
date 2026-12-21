# 在 DeepSeek Harness (dsh) 中安装 EasyARIS 自主科研技能

[英文版](../../install/dsh.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `dsh` *（若使用中国科大词元工坊桌面版，请直接查看 [中国科大词元工坊安装指南](tokenworks.md)）*
- **本仓库内置清单：** `package.json`（含 `dsh.bundle`）、`cordis.patch.yml`、`plugins/dsh/index.js`、`skills/autoresearch/SKILL.md` 及可选 Cordis 工具桥接插件 `plugins/dsh/src/index.ts`
- **全局技能路径：** `~/.dsh/skills/autoresearch` 与 `~/.agents/skills/autoresearch`
- **项目内置路径：** `<repo>/.dsh/skills/autoresearch` 与 `<repo>/.agents/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

---

## 方式 1：将安装提示词直接发送给 DeepSeek Harness (dsh)（最推荐）

将下面这句话直接发给 DeepSeek Harness (dsh)，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/dsh.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：原生零构建 Cordis 组合包插件与可选命令行工具桥接

EasyARIS 根目录已内置零依赖、免编译的原生 Cordis 组合包配置（`package.json` + `cordis.patch.yml` + `plugins/dsh/index.js`），无需额外构建步骤即可直接安装：

```bash
# 直接从 GitHub 安装原生 DSH 插件
dsh plugin add github:Ferry1231/EasyARIS

# 或部署独立技能副本至 ~/.dsh/skills/autoresearch
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --software dsh --target-dir ~/.dsh/skills

# 可选：为 dsh 命令行构建 Cordis 工具桥接插件
cd plugins/dsh && npm install && npm run build
```

自动通过 `ctx.skills` 注册 `skills/autoresearch/SKILL.md`（随包优先级 `600`），并可选编译 `plugins/dsh/` 将 `skills/autoresearch/scripts/ar_cli.py` 封装为结构化 `autoresearch_cli` 工具。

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

离线环境下可导出 `./autoresearch-skill.zip` 并解压至你配置的 `dsh` 技能目录。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.agents/skills/autoresearch）
./install.sh --software dsh --scope global

# 项目内置安装（<repo>/.agents/skills/autoresearch）
./install.sh --software dsh --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software dsh -Scope global
.\install.ps1 -Software dsh -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. 若你的 `dsh` 命令行环境装有 `dsh-skill-lint`，可运行 `dsh-skill-lint ~/.agents/skills/autoresearch`（或自定义目录）校验技能包规范。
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
./install.sh --software dsh --scope global --uninstall
```

## 软件与命令行说明

- 若你的 `dsh` 命令行使用自定义技能路径，可在安装时通过 `./install.sh --software dsh --target-dir <路径>` 指定目标位置。
