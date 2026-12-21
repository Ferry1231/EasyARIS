# USTC TokenWorks & DeepSeek Harness (`dsh`) Integration

This directory contains the native Cordis plugin entrypoints for **USTC TokenWorks (词元工坊)** and **DeepSeek Harness (`dsh`)**:

1. **`index.js` (Zero-Build Bundled Skill Plugin — Default)**
   - Wired via root `package.json` (`"dsh": { "bundle": { "patch": "./cordis.patch.yml" } }`, `"exports": { "./dsh": "./plugins/dsh/index.js" }`) and `locale/{en,zh}.json`.
   - Zero npm runtime dependencies and zero build step — installs directly in USTC TokenWorks (**Plugins -> Add Plugin** -> `https://github.com/Ferry1231/EasyARIS`) or via `dsh plugin add github:Ferry1231/EasyARIS`.
   - Registers `skills/autoresearch/SKILL.md` on `ctx.skills` at `BUNDLED_SKILL_RANK` (`600`) with its directory `resourceBase`, so any user- or workspace-level override takes precedence automatically.
2. **`src/index.ts` (Optional Typed `autoresearch_cli` Tool Bridge)**
   - Exposes `skills/autoresearch/scripts/ar_cli.py` as a structured `autoresearch_cli` Cordis tool via `@deepseek-ai/dsh-tools`.

## Install Directly as a Native Plugin

- **USTC TokenWorks:** Open sidebar **Plugins -> Add Plugin**, paste `https://github.com/Ferry1231/EasyARIS` (keep the install source on the default npm/mirror registry; do not paste the GitHub URL into Custom registry), click install, and restart.
- **DeepSeek Harness (`dsh`) CLI:**
  ```bash
  dsh plugin add github:Ferry1231/EasyARIS
  ```

## Standalone Skill Copy (Optional)

```bash
# USTC TokenWorks isolated data dir (tokenworks-desktop-harness/skills/autoresearch)
./install.sh --software tokenworks --scope global

# Stock DeepSeek Harness (dsh)
./install.sh --software dsh --target-dir ~/.dsh/skills
```

## Optional Cordis Tool Bridge Build

Inside a `dsh` workspace providing `@deepseek-ai/cordis` and `@deepseek-ai/dsh-tools`:

```bash
cd plugins/dsh
npm install
npm run build
```

See [docs/install/tokenworks.md](../../docs/install/tokenworks.md) and [docs/install/dsh.md](../../docs/install/dsh.md) for complete setup and verification steps.
