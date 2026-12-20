"""Tests for Layout v2.0 workspace organization, hygiene auditing, legacy v1 migration, and one-click packaging."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "autoresearch" / "scripts"
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"
AR_CLI = SCRIPTS_DIR / "ar_cli.py"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from _common import (  # noqa: E402
    STANDARD_ROOT_DIRS,
    atomic_write_json,
    detect_workspace_layout,
    load_json,
    read_jsonl,
    write_jsonl_atomic,
)
from figure_qa import run_figure_qa  # noqa: E402
from init_project import init_workspace  # noqa: E402
from ledger_validator import validate_workspace  # noqa: E402
from run_recorder import record_run, verify_run  # noqa: E402
from workspace_manager import audit_workspace_hygiene, pack_workspace, tidy_workspace  # noqa: E402


class TestWorkspaceOrganization(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp_root = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _run_cli(self, args: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(AR_CLI)] + args,
            cwd=str(cwd or REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )

    def test_fresh_init_creates_clean_layout_v2_and_passes_strict_hygiene(self) -> None:
        ws = self.tmp_root / "clean_v2_ws"
        proc = self._run_cli(
            [
                "start",
                "Research sparse SOS certificates targeting ICML",
                "-w",
                str(ws),
                "--no-venv",
                "--skip-probe",
            ]
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(detect_workspace_layout(ws), "2.0")

        visible_dirs = sorted(p.name for p in ws.iterdir() if p.is_dir() and not p.name.startswith("."))
        expected_visible = sorted(d for d in STANDARD_ROOT_DIRS if not d.startswith("."))
        self.assertEqual(visible_dirs, expected_visible)
        self.assertTrue((ws / "README.md").is_file())
        self.assertTrue((ws / "research.yaml").is_file())
        self.assertTrue((ws / ".autoresearch" / "state.json").is_file())
        self.assertTrue((ws / ".autoresearch" / "events.jsonl").is_file())
        self.assertTrue((ws / ".autoresearch" / "scratch").is_dir())
        self.assertFalse((ws / "state.json").exists())

        p_check = self._run_cli(["tidy", "--check", "--strict", "--json"], cwd=ws)
        self.assertEqual(p_check.returncode, 0, p_check.stdout + p_check.stderr)
        audit = json.loads(p_check.stdout)
        self.assertTrue(audit["clean"])
        self.assertEqual(audit["layout_version"], "2.0")
        self.assertEqual(audit["visible_root_dir_count"], 6)

        p_rep = self._run_cli(["report"], cwd=ws)
        self.assertEqual(p_rep.returncode, 0, p_rep.stderr)
        self.assertIn("v2.0", p_rep.stdout)
        self.assertIn("hygiene=`clean`", p_rep.stdout)

    def test_tidy_migrates_messy_19_folder_v1_workspace_safely_and_rewrites_references(self) -> None:
        ws = self.tmp_root / "messy_v1_ws"
        # Initialize as legacy v1.0 workspace, then populate all 19 flat folders + stray clutter
        init_workspace(
            workspace=ws,
            project_id="messy-repro",
            prompt="Research KV cache scheduling targeting OSDI",
            layout="legacy",
            skip_probe=True,
        )
        self.assertEqual(detect_workspace_layout(ws), "1.0")

        # Populate representative artifacts across legacy flat folders + stray root folders
        (ws / "tmp").mkdir(exist_ok=True)
        (ws / "tmp" / "scratch_debug.py").write_text("print('scratch')\n", encoding="utf-8")
        (ws / "plot_data").mkdir(exist_ok=True)
        (ws / "plot_data" / "curve.csv").write_text("x,y\n1,2\n", encoding="utf-8")
        (ws / "proofs" / "lemma1.md").write_text("# Proof of Lemma 1\n", encoding="utf-8")
        (ws / "src" / "eval.py").write_text("print('ok')\n", encoding="utf-8")
        (ws / "src" / "__pycache__").mkdir(exist_ok=True)
        (ws / "src" / "__pycache__" / "eval.cpython-312.pyc").write_bytes(b"pyc")
        (ws / "manuscript" / "main.aux").write_text("\\relax\n", encoding="utf-8")
        (ws / "manuscript" / "main.out").write_text("\\BOOKMARK\n", encoding="utf-8")
        (ws / "manuscript" / "main.log").write_text("This is pdfTeX\n", encoding="utf-8")
        (ws / "manuscript" / "figures" / "qa_pass1").mkdir(parents=True, exist_ok=True)
        (ws / "manuscript" / "figures" / "qa_pass1" / "preview.png").write_bytes(b"png")

        # Add recorded run in legacy runs/
        run_dir = ws / "runs" / "run_001_kv"
        run_dir.mkdir(parents=True, exist_ok=True)
        atomic_write_json(run_dir / "metrics.json", {"latency_ms": 12.4})
        record_run(run_dir, workspace=ws, command="python3 src/eval.py --seed 42", seeds=[42])

        # Add claim & decision referencing legacy paths so pointer rewriting is tested
        write_jsonl_atomic(
            ws / "claims" / "ledger.jsonl",
            [
                {
                    "schema_version": "1.0",
                    "claim_id": "CLM-001",
                    "version": 1,
                    "kind": "empirical_finding",
                    "statement": "Dynamic scheduling lowers tail latency by 18%.",
                    "assumptions": [],
                    "depends_on": [],
                    "dependency_versions": {},
                    "theory_status": "not_applicable",
                    "experimental_status": "supported_finite",
                    "allowed_in_manuscript_as": "empirical_observation",
                    "proof_artifacts": ["proofs/lemma1.md"],
                    "evidence_runs": ["runs/run_001_kv"],
                    "stale": False,
                    "stale_reason": None,
                    "updated_at": "2026-01-01T00:00:00Z",
                }
            ],
        )
        atomic_write_json(
            ws / "reviews" / "REV-001.json",
            {
                "schema_version": "1.0",
                "review_id": "REV-001",
                "round": 1,
                "target_artifact": "claims/ledger.jsonl",
                "reviewer_role": "critical_reviewer",
                "isolation_mode": "subagent",
                "simulated_score_disallowed": True,
                "verdict": "pass",
                "issues": [],
                "summary": "Clean.",
                "created_at": "2026-01-01T00:00:00Z",
            },
        )
        atomic_write_json(
            ws / "decisions" / "DEC-001.json",
            {
                "schema_version": "1.0",
                "decision_id": "DEC-001",
                "round": 1,
                "decision_type": "proceed",
                "rationale": "Verified.",
                "from_state": "DECIDE",
                "to_state": "WRITE_MODULAR",
                "affected_claims": ["CLM-001"],
                "evidence_refs": ["reviews/REV-001.json", "runs/run_001_kv/metrics.json"],
                "created_at": "2026-01-01T00:00:00Z",
            },
        )
        # Ambiguous user file at root must NEVER be deleted or silently moved
        (ws / "my_personal_notes.txt").write_text("Do not delete my personal scratchpad.\n", encoding="utf-8")

        # 1. Strict check MUST fail and pinpoint every clutter category
        p_chk = self._run_cli(["tidy", "--check", "--strict", "--json"], cwd=ws)
        self.assertEqual(p_chk.returncode, 1)
        pre = json.loads(p_chk.stdout)
        self.assertFalse(pre["clean"])
        self.assertTrue(pre["needs_migration"])
        self.assertIn("tmp", pre["stray_scratch_dirs"])
        self.assertTrue(any(d["path"] == "plot_data" for d in pre["misplaced_dirs"]))
        self.assertGreater(pre["build_clutter_count"], 0)
        self.assertTrue(any(item["path"] == "my_personal_notes.txt" for item in pre["stray_root_files"]))

        # 2. Dry-run previews actions without touching disk
        dry = tidy_workspace(ws, dry_run=True, clean_build=True)
        self.assertTrue(dry["dry_run"])
        self.assertGreater(dry["action_count"], 5)
        self.assertEqual(detect_workspace_layout(ws), "1.0")
        self.assertTrue((ws / "tmp" / "scratch_debug.py").is_file())

        # 3. Actual tidy migrates v1 -> v2, cleans build junk, preserves main.log & user notes
        res = tidy_workspace(ws, dry_run=False, clean_build=True)
        self.assertTrue(res["ok"])
        self.assertEqual(res["layout_version_before"], "1.0")
        self.assertEqual(res["layout_version_after"], "2.0")
        self.assertEqual(detect_workspace_layout(ws), "2.0")

        # Verify canonical placements
        self.assertTrue((ws / ".autoresearch" / "state.json").is_file())
        self.assertTrue((ws / ".autoresearch" / "events.jsonl").is_file())
        self.assertTrue((ws / ".autoresearch" / "scratch" / "tmp" / "scratch_debug.py").is_file())
        self.assertTrue((ws / "experiments" / "plot_data" / "curve.csv").is_file())
        self.assertTrue((ws / "experiments" / "runs" / "run_001_kv" / "run_manifest.json").is_file())
        self.assertTrue((ws / "process" / "verification" / "claims" / "ledger.jsonl").is_file())
        self.assertTrue((ws / "process" / "review" / "reviews" / "REV-001.json").is_file())
        self.assertTrue((ws / "process" / "verification" / "decisions" / "DEC-001.json").is_file())
        self.assertTrue((ws / "README.md").is_file())
        self.assertFalse((ws / "tmp").exists())
        self.assertFalse((ws / "plot_data").exists())
        self.assertFalse((ws / "claims").exists())
        self.assertFalse((ws / "runs").exists())

        # Verify build junk cleaned EXCEPT manuscript/main.log (needed by paper_auditor)
        self.assertFalse((ws / "manuscript" / "main.aux").exists())
        self.assertFalse((ws / "manuscript" / "main.out").exists())
        self.assertFalse((ws / "src" / "__pycache__").exists())
        self.assertFalse((ws / "manuscript" / "figures" / "qa_pass1").exists())
        self.assertTrue((ws / "manuscript" / "main.log").is_file())

        # Ambiguous user file preserved safely & reported in unclassified_items
        self.assertTrue((ws / "my_personal_notes.txt").is_file())
        self.assertTrue(any(u["path"] == "my_personal_notes.txt" for u in res["unclassified_items"]))

        # Verify relative pointers rewritten cleanly
        claims_after = read_jsonl(ws / "process" / "verification" / "claims" / "ledger.jsonl")
        self.assertEqual(claims_after[0]["evidence_runs"], ["experiments/runs/run_001_kv"])
        dec_after = load_json(ws / "process" / "verification" / "decisions" / "DEC-001.json")
        self.assertIn("process/review/reviews/REV-001.json", dec_after["evidence_refs"])
        self.assertIn("experiments/runs/run_001_kv/metrics.json", dec_after["evidence_refs"])
        state_after = load_json(ws / ".autoresearch" / "state.json")
        self.assertEqual(state_after["layout_version"], "2.0")
        self.assertEqual(state_after["recorded_runs"][0]["path"], "experiments/runs/run_001_kv")

        # Workspace passes full ledger validation & run check after migration
        val = validate_workspace(ws)
        self.assertTrue(val["ok"], f"Validation errors after migration: {val['errors']}")
        self.assertTrue(verify_run(ws / "experiments" / "runs" / "run_001_kv")["ok"])

    def test_one_click_pack_creates_clean_categorized_release_and_portable_zip(self) -> None:
        ws = self.tmp_root / "smoke_pack_ws"
        shutil.copytree(FIXTURES_DIR / "smoke_math_project", ws)

        # Plant clutter that must be cleaned before/excluded from release & ZIP
        (ws / "tmp").mkdir(exist_ok=True)
        (ws / "tmp" / "junk.txt").write_text("temp\n", encoding="utf-8")
        (ws / "manuscript" / "main.aux").write_text("\\relax\n", encoding="utf-8")
        (ws / "manuscript" / "main.log").write_text("pdfTeX log\n", encoding="utf-8")
        (ws / "manuscript" / "figures" / "qa_pass1").mkdir(parents=True, exist_ok=True)
        (ws / "manuscript" / "figures" / "qa_pass1" / "fig.png").write_bytes(b"png")
        (ws / "src" / "__pycache__").mkdir(exist_ok=True)
        (ws / "src" / "__pycache__" / "mod.pyc").write_bytes(b"pyc")

        p_pack = self._run_cli(["pack", "--tidy", "--json"], cwd=ws)
        self.assertEqual(p_pack.returncode, 0, p_pack.stderr)
        packed = json.loads(p_pack.stdout)
        self.assertTrue(packed["ok"])
        self.assertEqual(packed["bundle_status"], "verified_draft")
        self.assertEqual(packed["layout_version"], "2.0")
        self.assertTrue(packed["hygiene"]["clean"])

        # Standardized release/ categories exist and contain zero build/cache clutter
        rel_dir = ws / "release"
        for sub in ("paper", "code", "proofs", "results", "reports"):
            self.assertTrue((rel_dir / sub).is_dir(), f"Missing release/{sub}/")
        self.assertTrue((rel_dir / "README.md").is_file())
        self.assertTrue((rel_dir / "manifest.json").is_file())
        self.assertTrue((rel_dir / "reports" / "claim_evidence.md").is_file())
        self.assertTrue((rel_dir / "reports" / "limitations.md").is_file())
        self.assertTrue((rel_dir / "reports" / "disclosure.md").is_file())
        self.assertTrue((rel_dir / "reports" / "reproduction.md").is_file())

        release_files = [p.relative_to(rel_dir).as_posix() for p in rel_dir.rglob("*") if p.is_file()]
        for rf in release_files:
            self.assertFalse(rf.endswith((".aux", ".log", ".out", ".pyc")), f"Clutter leaked into release/: {rf}")
            self.assertNotIn("__pycache__", rf)
            self.assertNotIn("qa_pass", rf)

        # Verify exported portable ZIP structure and cleanliness
        zip_path = Path(packed["zip_path"])
        self.assertTrue(zip_path.is_file())
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = zf.namelist()
            self.assertTrue(any(n.endswith("/paper/main.tex") for n in names))
            self.assertTrue(any(n.endswith("/code/verify_bernstein_vs_sos.py") for n in names))
            self.assertTrue(any(n.endswith("/proofs/clm_001_bernstein_gap.md") for n in names))
            self.assertTrue(any(n.endswith("/results/run_001_exact_rational/metrics.json") for n in names))
            self.assertTrue(any(n.endswith("/reports/limitations.md") for n in names))
            self.assertFalse(any(n.endswith((".aux", ".log", ".pyc")) for n in names))
            self.assertFalse(any("/process_archive/" in n for n in names))

        # Packing with --include-process bundles process_archive/ inside the ZIP
        packed_full = pack_workspace(ws, tidy=False, include_process=True, output_zip=self.tmp_root / "full_with_process.zip")
        with zipfile.ZipFile(packed_full["zip_path"], "r") as zf:
            names = zf.namelist()
            self.assertTrue(any("/process_archive/verification/claims/ledger.jsonl" in n for n in names))
            self.assertTrue(any("/process_archive/literature/ledger.jsonl" in n for n in names))

    def test_legacy_v1_workspace_remains_fully_compatible_without_migration(self) -> None:
        ws = self.tmp_root / "legacy_v1_compat"
        shutil.copytree(FIXTURES_DIR / "replay_negative_gate", ws)
        self.assertEqual(detect_workspace_layout(ws), "1.0")

        audit = audit_workspace_hygiene(ws)
        self.assertEqual(audit["layout_version"], "1.0")
        self.assertTrue(audit["needs_migration"])
        self.assertFalse(audit["clean"])

        # Core CLI commands still read legacy v1.0 seamlessly without forced migration
        self.assertEqual(self._run_cli(["status"], cwd=ws).returncode, 0)
        self.assertEqual(self._run_cli(["report"], cwd=ws).returncode, 0)
        p_chk = self._run_cli(["check"], cwd=ws)
        chk_data = json.loads(p_chk.stdout)
        self.assertEqual(chk_data["layout_version"], "1.0")
        self.assertGreaterEqual(chk_data["claims"]["count"], 2)
        self.assertEqual(self._run_cli(["peer-review"], cwd=ws).returncode, 0)
        self.assertEqual(self._run_cli(["release"], cwd=ws).returncode, 0)
        self.assertTrue((ws / "release" / "reports" / "limitations.md").is_file())

    def test_figure_qa_routes_scratch_into_autoresearch_on_v2_workspace(self) -> None:
        ws = self.tmp_root / "fig_v2_ws"
        init_workspace(workspace=ws, project_id="fig-qa-v2", skip_probe=True)
        fig_script = ws / "manuscript" / "figures" / "fig_demo.py"
        fig_script.write_text("print('ok')\n", encoding="utf-8")

        rep = run_figure_qa(fig_script, pass_index=1)
        self.assertTrue(rep["compile_ok"])
        out_dir = Path(rep["out_dir"])
        self.assertTrue(str(out_dir).startswith(str(ws / ".autoresearch" / "scratch" / "figure_qa")))
        self.assertFalse((ws / "manuscript" / "figures" / "qa_pass1").exists())
        self.assertTrue(audit_workspace_hygiene(ws)["clean"])


if __name__ == "__main__":
    unittest.main()
