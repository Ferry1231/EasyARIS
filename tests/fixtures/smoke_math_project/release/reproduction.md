# Reproduction & Verification Guide

## 1. Verify Sealed Experimental Archives
```bash
python3 <skill_dir>/scripts/ar_cli.py validate --workspace .
python3 <skill_dir>/scripts/ar_cli.py seal verify --run-dir runs/run_001_exact_rational
```

## 2. Sealed Runs Included
- `runs/run_001_exact_rational` (`bundle_sha256=e6f14e3934e1e5b9dd9c7559cbca95a80f53a3db1ccaaf59087e3df7bd8db824`, files=`2`)

## 3. Environment Probe
- See `environment_capabilities.json` at the workspace root for exact OS, Python version, CPU/GPU, and TeX/package availability.
