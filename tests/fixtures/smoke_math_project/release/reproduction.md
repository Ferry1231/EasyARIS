# Reproduction & Verification Guide

## 1. Verify Workspace Ledgers & Experiment Runs
```bash
python3 <skill_dir>/scripts/ar_cli.py validate --workspace .
python3 <skill_dir>/scripts/ar_cli.py run check --run-dir runs/run_001_exact_rational
```

## 2. Recorded Experiment Runs
- `runs/run_001_exact_rational` (status=`completed`, files=`2`, command=`python3 -S src/verify_bernstein_vs_sos.py --r-max 50 --out-dir runs/run_001_exact_rational`)

## 3. Environment Probe
- See `environment_capabilities.json` at the workspace root for exact OS, Python version, CPU/GPU, and TeX/package availability.
