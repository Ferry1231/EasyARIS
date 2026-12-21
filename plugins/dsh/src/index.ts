/**
 * Thin DeepSeek Harness (dsh) Cordis bridge for autoresearch-skill.
 *
 * Delegates all deterministic verification, state transitions, run recording,
 * blind-review packet generation, figure QA, and LaTeX auditing directly to
 * `skills/autoresearch/scripts/ar_cli.py` — zero duplicated business logic.
 */

import { execFile } from "node:child_process";
import { promisify } from "node:util";
import path from "node:path";
import { fileURLToPath } from "node:url";

// Peer-provided Cordis / dsh-tools types (resolved inside a dsh runtime)
// @ts-ignore — peer dependency installed by the host dsh environment
import { defineTool } from "@deepseek-ai/dsh-tools";

const execFileAsync = promisify(execFile);
const THIS_DIR = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_CLI_PATH = path.resolve(
  THIS_DIR,
  "../../../skills/autoresearch/scripts/ar_cli.py"
);

export interface ArCliToolInput {
  command:
    | "probe"
    | "infer"
    | "catalog"
    | "init"
    | "track"
    | "state"
    | "validate"
    | "run"
    | "tidy"
    | "pack"
    | "handoff"
    | "fig-render"
    | "paper-audit"
    | "release";
  args?: string[];
  cwd?: string;
}

export interface DshBridgeConfig {
  pythonBin?: string;
  cliPath?: string;
  timeoutMs?: number;
}

export const name = "autoresearch-bridge";
export const inject = ["tools"];

export function apply(ctx: any, config: DshBridgeConfig = {}): void {
  const pythonBin = config.pythonBin ?? "python3";
  const cliPath = config.cliPath ?? DEFAULT_CLI_PATH;
  const timeoutMs = config.timeoutMs ?? 120_000;

  const autoresearchCliTool = defineTool({
    name: "autoresearch_cli",
    description:
      "Run deterministic autoresearch-skill CLI subcommands (probe, infer, catalog, init, track, state, validate, run, tidy, pack, handoff, fig-render, paper-audit, release).",
    parameters: {
      command: {
        type: "string",
        required: true,
        enum: [
          "probe",
          "infer",
          "catalog",
          "init",
          "track",
          "state",
          "validate",
          "run",
          "tidy",
          "pack",
          "handoff",
          "fig-render",
          "paper-audit",
          "release",
        ],
        description: "Deterministic EasyARIS CLI subcommand to invoke.",
      },
      args: {
        type: "array",
        items: { type: "string" },
        description: "Additional CLI arguments forwarded to ar_cli.py.",
      },
      cwd: {
        type: "string",
        description: "Optional working directory for command execution.",
      },
    },
    output: {
      schema: { type: "string" },
      render: (_args: ArCliToolInput, value: string) => [{ type: "text", text: value }],
    },
    async execute(input: ArCliToolInput) {
      const cliArgs = [cliPath, input.command, ...(input.args ?? [])];
      const { stdout, stderr } = await execFileAsync(pythonBin, cliArgs, {
        cwd: input.cwd ?? process.cwd(),
        timeout: timeoutMs,
        maxBuffer: 8 * 1024 * 1024,
      });
      return JSON.stringify({
        ok: true,
        stdout: stdout.trim(),
        stderr: stderr.trim(),
      });
    },
  });

  if (ctx?.tools?.register) {
    ctx.tools.register(autoresearchCliTool);
  }
}
