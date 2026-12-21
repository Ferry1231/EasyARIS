"""Tests for concise CLI entrypoints, auto-workspace discovery, progress reports, and human review."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from state_manager import GateBlockedError, load_state, transition_state  # noqa: E402


class TestCliErgonomicsAndReview(unittest.TestCase):
    def _run_easyaris(
        self,
        args: list[str],
        *,
        cwd: Path | None = None,
        env_extra: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        if env_extra:
            env.update(env_extra)
        return subprocess.run(
            [sys.executable, str(REPO_ROOT / "easyaris"), *args],
            cwd=str(cwd or REPO_ROOT),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_concise_infer_and_start_commands(self) -> None:
        # Concise positional infer + --brief
        p1 = self._run_easyaris(
            ["infer", "Find a feasible topic in optimal transport targeting ICML.", "--brief"]
        )
        self.assertEqual(p1.returncode, 0, p1.stderr)
        self.assertIn("Inferred Mode:", p1.stdout)
        self.assertIn("ICML", p1.stdout)

        # Backwards-compatible --prompt flag still works
        p2 = self._run_easyaris(["infer", "--prompt", "Research visual hallucination targeting NeurIPS"])
        self.assertEqual(p2.returncode, 0, p2.stderr)
        data = json.loads(p2.stdout)
        self.assertEqual(data["venue_id"], "neurips")

        # One-line start command (offline: --no-venv --skip-probe)
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "ws"
            p3 = self._run_easyaris(
                [
                    "start",
                    "Research KV cache compression targeting ICML using ICML template",
                    "-w",
                    str(ws),
                    "--no-venv",
                    "--skip-probe",
                ]
            )
            self.assertEqual(p3.returncode, 0, p3.stderr)
            self.assertIn("Workspace ready:", p3.stdout)
            self.assertIn("Template:", p3.stdout)
            self.assertTrue((ws / ".autoresearch" / "state.json").is_file())
            self.assertTrue((ws / "README.md").is_file())
            self.assertTrue((ws / "manuscript" / "main.tex").is_file())

    def test_auto_workspace_discovery_report_and_human_review_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "my_ws"
            p_init = self._run_easyaris(
                ["start", "Research sparse SOS targeting ICML", "-w", str(ws), "--no-venv", "--skip-probe", "--json"]
            )
            self.assertEqual(p_init.returncode, 0, p_init.stderr)

            # Advance to DECIDE so we can test report, revise-blocker, pause, approve, and backtrack
            for nxt in ("SCOUT", "SELECT", "SPECIFY", "RED_TEAM", "EXECUTE", "VERIFY", "DECIDE"):
                transition_state(ws, nxt)

            # Auto-discover workspace from a nested subdirectory (no -w needed!)
            sub = ws / "manuscript" / "figures"
            p_rep = self._run_easyaris(["report", "--save"], cwd=sub)
            self.assertEqual(p_rep.returncode, 0, p_rep.stderr)
            self.assertIn("# EasyARIS Progress & Deliverables Report", p_rep.stdout)
            self.assertIn("[*] DECIDE", p_rep.stdout)
            self.assertTrue((ws / "process" / "checkpoints" / "REPORT_latest.md").is_file())

            # JSON report via EASYARIS_WORKSPACE env var
            p_rep_json = self._run_easyaris(
                ["report", "--json"],
                cwd=Path(td),
                env_extra={"EASYARIS_WORKSPACE": str(ws)},
            )
            self.assertEqual(p_rep_json.returncode, 0, p_rep_json.stderr)
            rep_data = json.loads(p_rep_json.stdout)
            self.assertEqual(rep_data["stage"]["current"], "DECIDE")

            # Concise status, check, tracks, env --plan, template inspect from inside workspace
            self.assertEqual(self._run_easyaris(["status"], cwd=ws).returncode, 0)
            self.assertEqual(self._run_easyaris(["check"], cwd=ws).returncode, 0)
            self.assertEqual(self._run_easyaris(["tracks"], cwd=ws).returncode, 0)
            self.assertEqual(self._run_easyaris(["env", "--plan"], cwd=ws).returncode, 0)
            self.assertEqual(self._run_easyaris(["template", "inspect"], cwd=ws).returncode, 0)

            # Pause & approve via concise commands
            p_pause = self._run_easyaris(["pause", "Checking proofs"], cwd=ws)
            self.assertEqual(p_pause.returncode, 0, p_pause.stderr)
            self.assertTrue(load_state(ws)["paused"])

            p_app = self._run_easyaris(["review", "Proof outline verified", "-a", "approve"], cwd=ws)
            self.assertEqual(p_app.returncode, 0, p_app.stderr)
            self.assertFalse(load_state(ws)["paused"])
            self.assertTrue((ws / "process" / "review" / "reviews" / "HUMAN_REV-001.json").is_file())

            # Human blocker review must block transition into WRITE_MODULAR!
            p_blk = self._run_easyaris(
                ["review", "Missing strong baseline comparison", "-a", "revise", "--severity", "blocker"],
                cwd=ws,
            )
            self.assertEqual(p_blk.returncode, 0, p_blk.stderr)
            with self.assertRaises(GateBlockedError):
                transition_state(ws, "WRITE_MODULAR", note="Should be blocked by human blocker")

            # Human backtrack transitions cleanly to SPECIFY and records decision + review + checkpoint
            p_bt = self._run_easyaris(
                ["review", "Narrow scope to compact domains first", "-a", "backtrack", "--to", "SPECIFY"],
                cwd=ws,
            )
            self.assertEqual(p_bt.returncode, 0, p_bt.stderr)
            bt_data = json.loads(p_bt.stdout)
            self.assertEqual(bt_data["transitioned_to"], "SPECIFY")
            self.assertEqual(load_state(ws)["current_state"], "SPECIFY")
            self.assertTrue((ws / "process" / "verification" / "decisions" / f"{bt_data['decision_id']}.json").is_file())

    def test_config_command_updates_parameters_and_syncs_state_yaml_tracks_and_loop(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td) / "cfg_ws"
            # 1. Start with explicit parameter flags
            p_start = self._run_easyaris(
                [
                    "start",
                    "Research KV cache compression targeting ICML",
                    "-w",
                    str(ws),
                    "--review-rounds",
                    "4",
                    "--max-rounds",
                    "10",
                    "--max-runs",
                    "20",
                    "--max-hours",
                    "3.5",
                    "--page-limit",
                    "8",
                    "--no-venv",
                    "--skip-probe",
                ]
            )
            self.assertEqual(p_start.returncode, 0, p_start.stderr)

            # Inspect via `easyaris config --json` from inside workspace
            p_get = self._run_easyaris(["config", "--json"], cwd=ws)
            self.assertEqual(p_get.returncode, 0, p_get.stderr)
            cfg = json.loads(p_get.stdout)["config"]
            self.assertEqual(cfg["review_rounds"], 4)
            self.assertEqual(cfg["max_rounds"], 10)
            self.assertEqual(cfg["max_execution_runs"], 20)
            self.assertEqual(cfg["max_wall_seconds"], 12600)
            self.assertEqual(cfg["page_limit"], 8)

            # 2. Start a review loop (should pick up workspace default 4), then resize via `easyaris config --review-rounds 3`
            p_loop = self._run_easyaris(["review-loop", "start", "--json"], cwd=ws)
            self.assertEqual(p_loop.returncode, 0, p_loop.stderr)
            loop_data = json.loads(p_loop.stdout)
            self.assertEqual(loop_data["max_rounds"], 4)
            self.assertEqual(loop_data["current_round"], 1)

            # 3. Update rounds, review panel, budgets, oversight/entry/progression modes, venue, and page limit via `easyaris config`
            p_upd = self._run_easyaris(
                [
                    "config",
                    "--review-rounds",
                    "3",
                    "--review-panel",
                    "deep",
                    "--max-rounds",
                    "16",
                    "--max-runs",
                    "35",
                    "--max-hours",
                    "6",
                    "--mode",
                    "guided",
                    "--entry-mode",
                    "topic-driven",
                    "--progression",
                    "adaptive",
                    "--venue",
                    "neurips",
                    "--page-limit",
                    "9",
                    "--json",
                ],
                cwd=ws,
            )
            self.assertEqual(p_upd.returncode, 0, p_upd.stderr)
            upd = json.loads(p_upd.stdout)
            self.assertTrue(upd["ok"])
            new_cfg = upd["config"]
            self.assertEqual(new_cfg["review_rounds"], 3)
            self.assertEqual(new_cfg["review_panel"], "deep")
            self.assertEqual(new_cfg["max_rounds"], 16)
            self.assertEqual(new_cfg["max_execution_runs"], 35)
            self.assertEqual(new_cfg["max_wall_seconds"], 21600)
            self.assertEqual(new_cfg["mode"], "guided")
            self.assertEqual(new_cfg["entry_mode"], "topic-driven")
            self.assertEqual(new_cfg["progression_mode"], "adaptive")
            self.assertEqual(new_cfg["venue_id"], "neurips")
            self.assertEqual(new_cfg["page_limit"], 9)
            self.assertEqual(new_cfg["active_review_loop"]["max_rounds"], 3)
            self.assertEqual(new_cfg["active_review_loop"]["rounds_remaining"], 2)

            # Verify tracks.json, research.yaml, and events.jsonl all stayed in sync
            tracks_data = json.loads((ws / "process" / "planning" / "tracks" / "tracks.json").read_text(encoding="utf-8"))
            self.assertEqual(tracks_data["progression_mode"], "adaptive")
            yaml_text = (ws / "research.yaml").read_text(encoding="utf-8")
            self.assertIn("max_rounds: 16", yaml_text)
            self.assertIn("max_execution_runs: 35", yaml_text)
            self.assertIn("mode: guided", yaml_text)
            self.assertIn("venue_id: neurips", yaml_text)
            events_text = (ws / ".autoresearch" / "events.jsonl").read_text(encoding="utf-8")
            self.assertIn("workspace_config_updated", events_text)

            # 4. Reject invalid parameter values cleanly
            self.assertNotEqual(self._run_easyaris(["config", "--review-rounds", "0"], cwd=ws).returncode, 0)
            self.assertNotEqual(self._run_easyaris(["config", "--venue", "nonexistent-venue"], cwd=ws).returncode, 0)
            self.assertNotEqual(
                self._run_easyaris(["config", "--max-hours", "2", "--max-wall-seconds", "3600"], cwd=ws).returncode,
                0,
            )


if __name__ == "__main__":
    unittest.main()
