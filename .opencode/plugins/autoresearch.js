/**
 * EasyARIS AutoResearch plugin for OpenCode (V1 & V2 compatible).
 *
 * Zero external dependencies: registers skills/autoresearch/SKILL.md cleanly
 * in both OpenCode V1 (named export AutoresearchPlugin) and OpenCode V2
 * (default export { id, server, setup }).
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const skillsDir = path.resolve(__dirname, '../../skills');

const parseFrontmatter = (raw) => {
  const match = raw.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
  if (!match) return { frontmatter: {}, content: raw.trim() };
  const frontmatter = {};
  for (const line of match[1].split(/\r?\n/)) {
    const idx = line.indexOf(':');
    if (idx <= 0) continue;
    const key = line.slice(0, idx).trim();
    const val = line.slice(idx + 1).trim().replace(/^["']|["']$/g, '');
    if (key) frontmatter[key] = val;
  }
  return { frontmatter, content: match[2].trim() };
};

export const AutoresearchPlugin = async () => {
  return {
    config: async (config) => {
      if (!config || Array.isArray(config.skills)) return;
      config.skills = config.skills || {};
      config.skills.paths = config.skills.paths || [];
      if (!config.skills.paths.includes(skillsDir)) {
        config.skills.paths.push(skillsDir);
      }
    },
  };
};

async function setup(ctx) {
  if (!ctx || !ctx.skill || typeof ctx.skill.transform !== 'function') {
    return;
  }
  try {
    const discovered = [];
    if (fs.existsSync(skillsDir)) {
      for (const entry of fs.readdirSync(skillsDir, { withFileTypes: true })) {
        if (!entry.isDirectory() || entry.name.startsWith('.')) continue;
        const skillPath = path.join(skillsDir, entry.name, 'SKILL.md');
        if (!fs.existsSync(skillPath)) continue;
        const { frontmatter, content } = parseFrontmatter(fs.readFileSync(skillPath, 'utf8'));
        discovered.push({
          id: entry.name,
          name: frontmatter.name || entry.name,
          ...(frontmatter.description ? { description: frontmatter.description } : {}),
          path: skillPath,
          content,
        });
      }
    }
    await ctx.skill.transform((draft) => {
      for (const skill of discovered) {
        try {
          draft.add(skill);
        } catch (err) {
          console.error(`[autoresearch] skipped skill "${skill.id}":`, err);
        }
      }
    });
  } catch (err) {
    console.error('[autoresearch] OpenCode V2 skill registration failed:', err);
  }
}

export default {
  id: 'autoresearch',
  server: AutoresearchPlugin,
  setup,
};
