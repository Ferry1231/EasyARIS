# Reproduction & Verification Guide

## 1. Verify Workspace Ledgers & Experiment Runs
```bash
easyaris check
easyaris run check --run-dir experiments/runs/run_001_exact_rational
```

## 2. Recorded Experiment Runs
- `experiments/runs/run_001_exact_rational` (status=`completed`, files=`2`, command=`python3 -S src/verify_bernstein_vs_sos.py --r-max 50 --out-dir runs/run_001_exact_rational`)

## 3. Environment Probe
- See `.autoresearch/environment.json` in the research workspace for exact OS, Python version, CPU/GPU, and TeX/package availability.
