#!/usr/bin/env python3
"""Zero-dependency exact rational verifier (runnable under `python3 -S`).

Certifies in exact Q arithmetic (fractions.Fraction):
1. Polynomial identity sum_{k=0}^r c_{k,r} * b_{k,r}(t) == 4t^2 - 4t + 1 for every r in [2, 50].
2. Exact minimum Bernstein coefficient min_k c_{k,r} == -1/(r - 1) for even r and -1/r for odd r.
3. Exact degree-2 SOS Gram identity m(x)^T Q m(x) == x^2 with Q = [[0, 0], [0, 1]] >= 0.
4. Exports decoupled raw plot_data/gap_scaling.json, metrics.json, and programmatic LaTeX table.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path


def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    return out


def poly_scale(a: list[Fraction], s: Fraction) -> list[Fraction]:
    return [c * s for c in a]


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            out[i + j] += ca * cb
    return out


def poly_pow(base: list[Fraction], exp: int) -> list[Fraction]:
    res = [Fraction(1)]
    for _ in range(exp):
        res = poly_mul(res, base)
    return res


def poly_trim(a: list[Fraction]) -> list[Fraction]:
    out = list(a)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def bernstein_basis_poly(k: int, r: int) -> list[Fraction]:
    """Exact monomial expansion in Q[t] of C(r, k) * t^k * (1 - t)^(r - k)."""
    coeff = Fraction(math.comb(r, k))
    t_pow = [Fraction(0)] * k + [Fraction(1)]
    one_minus_t_pow = poly_pow([Fraction(1), Fraction(-1)], r - k)
    return poly_scale(poly_mul(t_pow, one_minus_t_pow), coeff)


def exact_bernstein_coeffs_x2(r: int) -> list[Fraction]:
    """Exact degree-r Bernstein coefficients of p(t) = (2t - 1)^2."""
    return [Fraction((2 * k - r) ** 2 - r, r * (r - 1)) for k in range(r + 1)]


def verify_all(r_max: int = 50) -> dict:
    # Target polynomial p(t) = 1 - 4t + 4t^2 in Q[t]
    target_poly = [Fraction(1), Fraction(-4), Fraction(4)]

    # 1. Exact SOS degree-2 verification in Q[x]: m(x) = [1, x], Q = [[0, 0], [0, 1]]
    q_mat = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]]
    # Principal minors >= 0 check for 2x2 symmetric PSD
    q_symmetric = q_mat[0][1] == q_mat[1][0]
    m1 = q_mat[0][0]
    m2 = q_mat[1][1]
    det_q = q_mat[0][0] * q_mat[1][1] - q_mat[0][1] * q_mat[1][0]
    q_psd = q_symmetric and m1 >= 0 and m2 >= 0 and det_q >= 0

    # Expand m(x)^T Q m(x) in Q[x]
    monomials = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    sos_poly = [Fraction(0)]
    for i in range(2):
        for j in range(2):
            if q_mat[i][j] != 0:
                sos_poly = poly_add(sos_poly, poly_scale(poly_mul(monomials[i], monomials[j]), q_mat[i][j]))
    sos_poly = poly_trim(sos_poly)
    target_x2 = [Fraction(0), Fraction(0), Fraction(1)]
    sos_identity_exact = sos_poly == target_x2
    sos_gap = Fraction(0)

    if not (q_psd and sos_identity_exact):
        raise AssertionError("Exact SOS degree-2 certificate verification failed!")

    # 2. Exact Bernstein verification for all integers r in [2, r_max]
    rows = []
    for r in range(2, r_max + 1):
        coeffs = exact_bernstein_coeffs_x2(r)
        reconstructed = [Fraction(0)]
        for k, ck in enumerate(coeffs):
            reconstructed = poly_add(reconstructed, poly_scale(bernstein_basis_poly(k, r), ck))
        reconstructed = poly_trim(reconstructed)
        if reconstructed != target_poly:
            raise AssertionError(f"Polynomial reconstruction mismatch at r={r}: {reconstructed} != {target_poly}")

        gamma_bern = min(coeffs)
        expected = Fraction(-1, r - 1) if (r % 2 == 0) else Fraction(-1, r)
        if gamma_bern != expected:
            raise AssertionError(f"Minimum Bernstein coefficient mismatch at r={r}: {gamma_bern} != {expected}")

        rows.append(
            {
                "r": r,
                "parity": "even" if r % 2 == 0 else "odd",
                "bernstein_gap_exact": str(gamma_bern),
                "bernstein_gap_float": float(gamma_bern),
                "abs_bernstein_gap_float": float(-gamma_bern),
                "sos_gap_exact": str(sos_gap),
                "sos_gap_float": 0.0,
                "polynomial_identity_verified": True,
            }
        )

    return {
        "r_min": 2,
        "r_max": r_max,
        "degrees_checked": len(rows),
        "all_polynomial_identities_exact": True,
        "even_r2_gap_exact": str(Fraction(-1, 1)),
        "odd_r3_gap_exact": str(Fraction(-1, 3)),
        "even_r4_gap_exact": str(Fraction(-1, 3)),
        "even_r10_gap_exact": str(Fraction(-1, 9)),
        "even_r50_gap_exact": str(Fraction(-1, 49)),
        "sos_r2_psd_verified": q_psd,
        "sos_r2_identity_exact": sos_identity_exact,
        "sos_r2_gap_exact": "0",
        "rows": rows,
    }


def write_latex_table(rows: list[dict], out_path: Path) -> None:
    """Programmatically emit a clean booktabs LaTeX table (caption strictly ABOVE tabular)."""
    selected_rs = {2, 3, 4, 6, 10, 20, 50}
    subset = [row for row in rows if row["r"] in selected_rs]
    lines = [
        r"\begin{table}[t]",
        r"\centering",
        r"\caption{Exact rational lower-bound gaps $\gamma - f^*$ for $f(x) = x^2$ on $[-1, 1]$ ($f^* = 0$), verified symbolically in $\mathbb{Q}[t]$ and $\mathbb{Q}[x]$.}",
        r"\label{tab:exact-gaps}",
        r"\begin{tabular}{cccc}",
        r"\toprule",
        r"Degree $r$ & Parity & Bernstein Gap $\gamma_{\mathrm{Bern}}(r)$ & SOS Gap $\gamma_{\mathrm{SOS}}(r)$ \\",
        r"\midrule",
    ]
    for row in subset:
        lines.append(
            f"${row['r']}$ & {row['parity'].capitalize()} & ${row['bernstein_gap_exact']}$ & $0$ \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}", r"\end{table}", ""])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Exact rational Bernstein vs. SOS certificate verifier.")
    parser.add_argument("--r-max", type=int, default=50)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--table-out", type=Path, default=None)
    args = parser.parse_args()

    result = verify_all(r_max=args.r_max)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    plot_data_dir = args.out_dir / "plot_data"
    plot_data_dir.mkdir(parents=True, exist_ok=True)

    metrics = {k: v for k, v in result.items() if k != "rows"}
    (args.out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    (plot_data_dir / "gap_scaling.json").write_text(
        json.dumps({"rows": result["rows"]}, indent=2) + "\n", encoding="utf-8"
    )
    if args.table_out is not None:
        write_latex_table(result["rows"], args.table_out)

    print(json.dumps(metrics, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
