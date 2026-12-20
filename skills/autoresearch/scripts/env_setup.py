#!/usr/bin/env python3
"""Workspace-isolated environment setup and tiered dependency planner for EasyARIS.

Permission Policy (enforced in code):
  - Tier 1 (workspace `.venv` Python packages): allowed automatically inside `<workspace>/.venv`
    without touching global Python or requiring administrator privileges.
  - Tier 2 (system package managers, `sudo`, TeX Live / Tectonic, Poppler, native solvers):
    NEVER executed automatically. Always surfaced as a structured `system_actions_requiring_confirmation`
    plan so the AI agent asks the user once before running, or degrades gracefully.

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import platform
import shutil
import subprocess
import sys
import venv
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import append_event, atomic_write_json, has_workspace_state, load_json, utc_now, ws_path  # noqa: E402
from env_probe import probe_environment  # noqa: E402

# Map pip distribution name -> Python import module name
DIST_TO_IMPORT: dict[str, str] = {
    "numpy": "numpy",
    "scipy": "scipy",
    "matplotlib": "matplotlib",
    "pytest": "pytest",
    "sympy": "sympy",
    "cvxpy": "cvxpy",
    "z3-solver": "z3",
    "pandas": "pandas",
    "pypdfium2": "pypdfium2",
    "pillow": "PIL",
}

BASE_PYTHON_PACKAGES = ("numpy", "scipy", "matplotlib", "pytest")

DOMAIN_EXTRA_PACKAGES: dict[str, tuple[str, ...]] = {
    "mathematics": ("sympy",),
    "theoretical-physics": ("sympy",),
    "algorithms-learning-theory": ("sympy",),
    "numerical-analysis": ("sympy",),
    "information-theory": ("sympy",),
    "control-theory": ("sympy",),
    "operations-research": ("sympy", "cvxpy"),
    "computational-finance": ("sympy", "cvxpy", "pandas"),
    "computational-economics": ("sympy", "cvxpy"),
    "statistics-causal-inference": ("pandas",),
    "data-mining-databases": ("pandas",),
    "computational-social-science": ("pandas",),
    "computational-biology-medicine": ("pandas",),
    "formal-methods": ("z3-solver",),
    "cryptography-security": ("sympy", "z3-solver"),
    "pl-software-engineering": ("z3-solver",),
}


def venv_python_path(workspace: Path) -> Path:
    venv_dir = workspace / ".venv"
    if sys.platform == "win32":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def _probe_packages_in_python(python_exe: Path, dist_names: list[str]) -> dict[str, bool]:
    """Check which Python distributions are importable inside a specific interpreter."""
    if not python_exe.exists():
        return {d: False for d in dist_names}
    mapping = {d: DIST_TO_IMPORT.get(d, d.replace("-", "_")) for d in dist_names}
    code = (
        "import importlib.util, json, sys; "
        "m = json.loads(sys.argv[1]); "
        "print(json.dumps({k: importlib.util.find_spec(v) is not None for k, v in m.items()}))"
    )
    try:
        proc = subprocess.run(
            [str(python_exe), "-c", code, json.dumps(mapping)],
            capture_output=True,
            text=True,
            timeout=10.0,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return dict(json.loads(proc.stdout.strip()))
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError):
        pass
    return {d: False for d in dist_names}


def select_domain_packages(
    domain_id: str | None,
    probe_report: dict[str, Any],
    extra_packages: list[str] | None = None,
) -> list[str]:
    """Compute minimal, domain-calibrated Tier-1 Python packages for `<workspace>/.venv`."""
    pkgs: list[str] = list(BASE_PYTHON_PACKAGES)
    if domain_id and domain_id in DOMAIN_EXTRA_PACKAGES:
        for p in DOMAIN_EXTRA_PACKAGES[domain_id]:
            if p not in pkgs:
                pkgs.append(p)

    # If system `pdftoppm` is missing, include pure-wheel `pypdfium2` + `pillow` inside .venv
    # so 300 DPI PDF->PNG visual QA works with zero sudo/system Poppler install!
    has_pdftoppm = bool(probe_report.get("binaries", {}).get("pdftoppm", {}).get("available"))
    if not has_pdftoppm:
        for p in ("pypdfium2", "pillow"):
            if p not in pkgs:
                pkgs.append(p)

    for p in extra_packages or []:
        clean = p.strip()
        if clean and clean not in pkgs:
            pkgs.append(clean)
    return pkgs


def _detect_system_package_manager() -> str:
    sys_name = platform.system().lower()
    if sys_name == "darwin":
        return "brew" if shutil.which("brew") else "macos_manual"
    if sys_name == "windows":
        if shutil.which("winget"):
            return "winget"
        if shutil.which("choco"):
            return "choco"
        return "windows_manual"
    for mgr in ("apt-get", "dnf", "pacman"):
        if shutil.which(mgr):
            return mgr
    return "linux_manual"


def build_system_confirmation_actions(probe_report: dict[str, Any]) -> list[dict[str, Any]]:
    """Generate Tier-2 system install recommendations (NEVER executed without user confirmation)."""
    actions: list[dict[str, Any]] = []
    bins = probe_report.get("binaries", {})
    has_pdflatex = bool(bins.get("pdflatex", {}).get("available"))
    has_tectonic = bool(bins.get("tectonic", {}).get("available"))
    mgr = _detect_system_package_manager()

    if not has_pdflatex and not has_tectonic:
        if mgr == "brew":
            lightweight_cmd = "brew install tectonic"
            full_cmd = "brew install --cask mactex-no-gui"
        elif mgr == "apt-get":
            lightweight_cmd = "sudo apt-get update && sudo apt-get install -y texlive-latex-base texlive-latex-extra texlive-science"
            full_cmd = "sudo apt-get update && sudo apt-get install -y texlive-full"
        elif mgr == "dnf":
            lightweight_cmd = "sudo dnf install -y texlive-scheme-medium"
            full_cmd = "sudo dnf install -y texlive-scheme-full"
        elif mgr == "pacman":
            lightweight_cmd = "sudo pacman -S --needed tectonic"
            full_cmd = "sudo pacman -S --needed texlive-meta"
        elif mgr == "winget":
            lightweight_cmd = "winget install --id Tectonic.Tectonic -e"
            full_cmd = "winget install --id MiKTeX.MiKTeX -e"
        else:
            lightweight_cmd = "Install Tectonic (https://tectonic-typesetting.github.io) or TeX Live"
            full_cmd = "Install TeX Live (https://tug.org/texlive/)"

        actions.append(
            {
                "id": "install_latex_engine",
                "tool": "latex (tectonic / pdflatex)",
                "requires_user_confirmation": True,
                "reason": "Neither pdflatex nor tectonic was found; needed only for compiling TikZ figures and LaTeX PDFs.",
                "recommended_command": lightweight_cmd,
                "alternative_full_command": full_cmd,
                "graceful_fallback": "If declined or offline, EasyARIS still completes research, proofs, experiments, and clean LaTeX/Markdown sources without compiling PDFs.",
            }
        )

    has_pdftoppm = bool(bins.get("pdftoppm", {}).get("available"))
    has_pypdfium2 = bool(probe_report.get("python_packages", {}).get("pypdfium2", {}).get("available"))
    if not has_pdftoppm and not has_pypdfium2:
        if mgr == "brew":
            poppler_cmd = "brew install poppler"
        elif mgr == "apt-get":
            poppler_cmd = "sudo apt-get update && sudo apt-get install -y poppler-utils"
        elif mgr == "dnf":
            poppler_cmd = "sudo dnf install -y poppler-utils"
        elif mgr == "pacman":
            poppler_cmd = "sudo pacman -S --needed poppler"
        elif mgr == "winget":
            poppler_cmd = "winget install --id oschwartz10612.Poppler -e"
        else:
            poppler_cmd = "Install Poppler (pdftoppm / pdfinfo)"

        actions.append(
            {
                "id": "install_poppler_optional",
                "tool": "poppler (pdftoppm / pdfinfo)",
                "requires_user_confirmation": True,
                "reason": "Optional native PDF rendering tools (note: Tier-1 workspace .venv automatically installs pypdfium2 as a no-sudo fallback).",
                "recommended_command": poppler_cmd,
                "graceful_fallback": "Workspace .venv pypdfium2 renders 300 DPI PNGs without administrator privileges.",
            }
        )

    return actions


def plan_environment_setup(
    workspace: str | Path,
    domain_id: str | None = None,
    extra_packages: list[str] | None = None,
    probe_report: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Build a deterministic two-tier environment bootstrap plan without mutating the system."""
    ws = Path(workspace).resolve()
    state_p = ws_path(ws, "state")
    state = load_json(state_p) if state_p.exists() else {}
    resolved_domain = domain_id or state.get("domain_id")
    report = probe_report if probe_report is not None else probe_environment(workspace=ws)

    desired_pkgs = select_domain_packages(resolved_domain, report, extra_packages=extra_packages)
    venv_py = venv_python_path(ws)
    venv_exists = venv_py.exists()

    if venv_exists:
        present_map = _probe_packages_in_python(venv_py, desired_pkgs)
    else:
        present_map = {p: False for p in desired_pkgs}

    missing_in_venv = [p for p in desired_pkgs if not present_map.get(p, False)]
    installer_backend = "uv" if shutil.which("uv") else "venv+pip"
    system_actions = build_system_confirmation_actions(report)

    return {
        "schema_version": "1.0",
        "workspace": str(ws),
        "domain_id": resolved_domain,
        "permission_policy": {
            "workspace_venv_auto_install": True,
            "system_packages_require_confirmation": True,
            "remote_template_downloads_require_confirmation": True,
        },
        "tier1_workspace_venv": {
            "auto_allowed": True,
            "venv_dir": str(ws / ".venv"),
            "python_executable": str(venv_py),
            "venv_exists": venv_exists,
            "installer_backend": installer_backend,
            "desired_packages": desired_pkgs,
            "already_present": [p for p in desired_pkgs if present_map.get(p, False)],
            "missing_packages": missing_in_venv,
            "needs_action": (not venv_exists) or len(missing_in_venv) > 0,
        },
        "tier2_system_actions_requiring_confirmation": system_actions,
    }


def setup_workspace_environment(
    workspace: str | Path,
    domain_id: str | None = None,
    extra_packages: list[str] | None = None,
    plan_only: bool = False,
    no_install: bool = False,
) -> dict[str, Any]:
    """Create `<workspace>/.venv` and auto-install missing Tier-1 Python packages; never run sudo/system installers."""
    ws = Path(workspace).resolve()
    ws.mkdir(parents=True, exist_ok=True)
    plan = plan_environment_setup(ws, domain_id=domain_id, extra_packages=extra_packages)
    if plan_only:
        return {"ok": True, "mode": "plan_only", **plan}

    tier1 = plan["tier1_workspace_venv"]
    venv_dir = Path(tier1["venv_dir"])
    venv_py = Path(tier1["python_executable"])
    uv_bin = shutil.which("uv")
    actions_taken: list[str] = []
    warnings: list[str] = []
    errors: list[str] = []

    # Step 1: Create isolated workspace .venv if absent
    if not venv_py.exists():
        try:
            if uv_bin:
                proc = subprocess.run(
                    [uv_bin, "venv", str(venv_dir)],
                    capture_output=True,
                    text=True,
                    timeout=120.0,
                    check=False,
                )
                if proc.returncode == 0 and venv_py.exists():
                    actions_taken.append(f"Created isolated workspace venv via uv at {venv_dir}")
                else:
                    venv.EnvBuilder(with_pip=True).create(venv_dir)
                    actions_taken.append(f"Created isolated workspace venv via python -m venv at {venv_dir}")
            else:
                venv.EnvBuilder(with_pip=True).create(venv_dir)
                actions_taken.append(f"Created isolated workspace venv via python -m venv at {venv_dir}")
        except Exception as exc:
            errors.append(f"Failed to create workspace .venv: {exc}")

    # Step 2: Install missing Tier-1 Python packages inside <workspace>/.venv only
    missing = list(tier1["missing_packages"])
    if not errors and missing and not no_install:
        if uv_bin:
            cmd = [uv_bin, "pip", "install", "--python", str(venv_py), *missing]
        else:
            cmd = [str(venv_py), "-m", "pip", "install", "--disable-pip-version-check", *missing]
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300.0,
                check=False,
            )
            if proc.returncode == 0:
                actions_taken.append(f"Installed Tier-1 packages into .venv: {', '.join(missing)}")
            else:
                tail = (proc.stderr or proc.stdout or "").strip()[-500:]
                warnings.append(
                    f"Workspace .venv package install exited {proc.returncode} (continuing with graceful fallback): {tail}"
                )
        except (OSError, subprocess.TimeoutExpired) as exc:
            warnings.append(f"Workspace .venv package install failed ({exc}); continuing with stdlib fallback")
    elif not missing:
        actions_taken.append("All Tier-1 Python packages already available in workspace .venv")

    # Step 3: Re-probe environment including workspace .venv and persist report
    updated_probe = probe_environment(workspace=ws)
    atomic_write_json(ws_path(ws, "environment"), updated_probe)
    updated_plan = plan_environment_setup(
        ws,
        domain_id=plan["domain_id"],
        extra_packages=extra_packages,
        probe_report=updated_probe,
    )

    if has_workspace_state(ws):
        append_event(
            ws,
            "workspace_env_setup",
            {
                "venv_dir": str(venv_dir),
                "actions_taken": actions_taken,
                "warnings": warnings,
                "errors": errors,
                "remaining_missing_tier1": updated_plan["tier1_workspace_venv"]["missing_packages"],
                "tier2_confirmation_count": len(updated_plan["tier2_system_actions_requiring_confirmation"]),
            },
        )

    return {
        "ok": len(errors) == 0,
        "mode": "applied",
        "timestamp": utc_now(),
        "actions_taken": actions_taken,
        "warnings": warnings,
        "errors": errors,
        **updated_plan,
        "capabilities_summary": updated_probe["capabilities_summary"],
    }


def main(argv: list[str] | None = None) -> int:
    from _common import resolve_workspace

    parser = argparse.ArgumentParser(
        description="Auto-setup isolated workspace .venv Python packages and plan confirmation-gated system installs."
    )
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None, help="Target research workspace directory")
    parser.add_argument("--domain", default=None, help="Optional domain ID override")
    parser.add_argument(
        "--extra-pkg",
        action="append",
        default=[],
        help="Additional Python package to install into <workspace>/.venv (repeatable)",
    )
    parser.add_argument(
        "--plan",
        "--dry-run",
        dest="plan_only",
        action="store_true",
        help="Inspect the two-tier install plan without creating .venv or installing packages",
    )
    parser.add_argument(
        "--no-install",
        action="store_true",
        help="Create .venv if absent but skip pip/uv package installation (offline smoke testing)",
    )
    args = parser.parse_args(argv)

    ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=False)
    res = setup_workspace_environment(
        workspace=ws,
        domain_id=args.domain,
        extra_packages=args.extra_pkg,
        plan_only=args.plan_only,
        no_install=args.no_install,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
