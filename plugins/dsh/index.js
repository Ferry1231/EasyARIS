/**
 * Zero-dependency Cordis bundled skill plugin for USTC TokenWorks (词元工坊)
 * and DeepSeek Harness (dsh).
 *
 * Registers EasyARIS `skills/autoresearch/SKILL.md` on `ctx.skills` at
 * BUNDLED_SKILL_RANK (600) with its directory `resourceBase`, so installing
 * `https://github.com/Ferry1231/EasyARIS` directly in TokenWorks ("插件 -> 添加插件")
 * or `dsh plugin add github:Ferry1231/EasyARIS` works with zero build step and
 * zero npm runtime dependencies, while letting user/project overrides win cleanly.
 */

import { readFileSync } from "node:fs";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const name = "easyaris-autoresearch";
export const inject = ["skills"];

export const BUNDLED_SKILL_RANK = 600;
export const PROVIDER_NAME = "easyaris-autoresearch";

const THIS_DIR = path.dirname(fileURLToPath(import.meta.url));
export const SKILL_DIR = path.resolve(THIS_DIR, "../../skills/autoresearch");
export const SKILL_MD_PATH = path.join(SKILL_DIR, "SKILL.md");

const FRONTMATTER_RE = /^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/;
const INVOCATION = Object.freeze({ modelInvocable: true, userInvocable: true });

/**
 * Parse YAML frontmatter (`name`, `description`) and markdown body from SKILL.md.
 * @param {string} raw
 * @returns {{ name: string, description: string, content: string }}
 */
export function parseSkillMarkdown(raw) {
  const normalized = raw.replace(/^\uFEFF/, "");
  const match = FRONTMATTER_RE.exec(normalized);
  if (!match) {
    return {
      name: "autoresearch",
      description:
        "Run an end-to-end scientific research workflow from one sentence across 24 domains and 97 venues.",
      content: normalized.trim(),
    };
  }
  const fields = {};
  for (const line of match[1].split(/\r?\n/)) {
    const idx = line.indexOf(":");
    if (idx <= 0) continue;
    const key = line.slice(0, idx).trim();
    const val = line.slice(idx + 1).trim().replace(/^["']|["']$/g, "");
    if (key) fields[key] = val;
  }
  return {
    name: fields.name || "autoresearch",
    description:
      fields.description ||
      "Run an end-to-end scientific research workflow from one sentence across 24 domains and 97 venues.",
    content: normalized.slice(match[0].length).trim(),
  };
}

/**
 * Build a DSH / TokenWorks `SkillProvider` backed by the packaged `skills/autoresearch` tree.
 * @param {string} [skillDir]
 */
export function createAutoresearchSkillProvider(skillDir = SKILL_DIR) {
  const resolvedDir = path.resolve(skillDir);
  const skillMdPath = path.join(resolvedDir, "SKILL.md");
  const resourceBase = Object.freeze({
    kind: "directory",
    path: resolvedDir.split(path.sep).join("/"),
  });

  async function loadParsed(signal) {
    const raw = await readFile(skillMdPath, { encoding: "utf8", signal });
    return parseSkillMarkdown(raw);
  }

  return {
    name: PROVIDER_NAME,
    async list(options = {}) {
      const parsed = await loadParsed(options?.signal);
      return [
        {
          name: parsed.name,
          description: parsed.description,
          invocation: INVOCATION,
          provider: PROVIDER_NAME,
          source: "bundled",
          rank: BUNDLED_SKILL_RANK,
          resourceBase,
          locator: skillMdPath,
        },
      ];
    },
    async get(candidate, options = {}) {
      const parsed = await loadParsed(options?.signal);
      if (candidate?.name && candidate.name !== parsed.name) {
        return undefined;
      }
      return {
        name: parsed.name,
        description: parsed.description,
        invocation: INVOCATION,
        provider: PROVIDER_NAME,
        source: "bundled",
        resourceBase,
        content: parsed.content,
      };
    },
  };
}

/**
 * Cordis plugin lifecycle hook invoked by USTC TokenWorks and DeepSeek Harness (dsh).
 * @param {any} ctx
 */
export function apply(ctx) {
  if (!ctx?.skills) return;
  if (typeof ctx.skills.registerProvider === "function") {
    const provider = createAutoresearchSkillProvider(SKILL_DIR);
    return ctx.skills.registerProvider(() => provider);
  }
  if (typeof ctx.skills.register === "function") {
    const parsed = parseSkillMarkdown(readFileSync(SKILL_MD_PATH, "utf8"));
    return ctx.skills.register({
      name: parsed.name,
      description: parsed.description,
      invocation: INVOCATION,
      provider: PROVIDER_NAME,
      source: "bundled",
      resourceBase: {
        kind: "directory",
        path: SKILL_DIR.split(path.sep).join("/"),
      },
      content: parsed.content,
    });
  }
}

export default { name, inject, apply, createAutoresearchSkillProvider, parseSkillMarkdown };
