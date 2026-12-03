#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reference diagnostic script aligned with:
"Deterministic Sexagesimal Matrix Geometry: The 30 x 4 Topological Fold,
Cascade Saturation Periods, and Zero-Load Factor Confinement" (v1.2)
Author: Tec. Givaldo Antonio da Silva Junior (ORCID: 0009-0009-0007-0395)
Zenodo DOI: 10.5281/zenodo.23318998 | Correspondence: filegemas@gmail.com
"""

import math
import time

B16 = (1, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 49, 53, 59)


def decompose_z60(n):
    """Decomposes n >= 0 into (C1, b_N) where n = 60 * C1 + b_N."""
    return n // 60, n % 60


def build_m30x4_base120():
    """
    Constructs rows for M_{30x4} across lower block (s=0, 01..60)
    and upper mirror block (s=1, 61..120).
    """
    rows = []
    for y in range(1, 16):
        rows.append(("lower", y, (y, 30 - y, 30 + y, 60 - y)))
    for y in range(1, 16):
        rows.append(("upper", y, (60 + y, 90 - y, 90 + y, 120 - y)))
    return rows


def locate_in_m30x4(residue, matrix_rows):
    """Locates a Base-60 residue in M_{30x4} and computes its +59/+61 fold partner."""
    target = 60 if residue == 0 else residue
    col_names = ("C1 (down)", "C2 (up)", "C3 (down)", "C4 (up)")
    for block, y, vals in matrix_rows:
        if block == "lower" and target in vals:
            col_idx = vals.index(target)
            delta = 59 if col_idx in (0, 2) else 61
            partner = target + delta if y > 1 else target + 60
            return block, y, col_names[col_idx], delta, partner
    return "lower", 0, "N/A", 0, 0


def cascade_descent(n):
    """
    Computes Euclidean modular descent in Base 60:
    G_k = C_{k-1} mod 60, C_k = (C_{k-1} - G_k) // 60 until C_m == 0.
    Returns (levels, k_star) where k_star = ceil(m / 2).
    """
    levels = []
    current = n
    k = 0
    while current > 0:
        g_next = current % 60
        c_next = (current - g_next) // 60
        k += 1
        levels.append((k, current, g_next, c_next))
        current = c_next
    m = len(levels)
    k_star = (m + 1) // 2
    return levels, k_star


def harmonic_anchors(n, levels, k_star):
    """Computes the six harmonic anchor bounds defined in Section 4."""
    c_values = {0: n}
    for lvl, _, _, c_val in levels:
        c_values[lvl] = c_val
    c_k_star = c_values.get(k_star, 0)
    c_k_prev = c_values.get(k_star - 1, n)
    c_2 = c_values.get(2, 0)

    return {
        "lower_period_C_k_star": c_k_star,
        "minor_1_10": 60 * math.isqrt(c_2 // 10) if c_2 >= 10 else 0,
        "saturation_7_419": 60 * math.isqrt((c_2 * 7) // 419) if c_2 > 0 else 0,
        "central_sqrt_N": math.isqrt(n),
        "major_10_1": 60 * math.isqrt(10 * c_2) if c_2 > 0 else 0,
        "upper_period_bound": max(1, c_k_prev - 60) if c_k_prev > 0 else 1,
    }


def verify_target(n):
    start = time.perf_counter()
    matrix_rows = build_m30x4_base120()
    c1, b_n = decompose_z60(n)
    in_b16 = b_n in B16
    block, row_y, col_name, delta_fold, mirror_partner = locate_in_m30x4(b_n, matrix_rows)
    levels, k_star = cascade_descent(n)
    m = len(levels)
    anchors = harmonic_anchors(n, levels, k_star)
    elapsed = time.perf_counter() - start

    print("=" * 72)
    print("GIVALDI PROTOCOL - M_30x4 & CASCADE SATURATION VERIFICATION (v1.2)")
    print("=" * 72)
    print(f"N (digits):          {len(str(n))}")
    print(f"Z_60 decomposition:  C1={c1}, b_N={b_n}, b_N in B16={in_b16}")
    print(f"M_30x4 coordinates:  {block} block, L_{row_y:02d}, {col_name} | fold +{delta_fold} -> {mirror_partner}")
    print(f"Cascade depth m:     {m} | Central period k*={k_star} (ceil(m/2))")
    for lvl, c_prev, g_val, c_next in levels:
        marker = " <-- k* (factor confinement)" if lvl == k_star else ""
        marker = " <-- k*+1 (cycle confinement)" if lvl == k_star + 1 else marker
        print(f"  Level {lvl}: C_{lvl-1}={c_prev} -> G_{lvl}={g_val:02d}, C_{lvl}={c_next}{marker}")
    print("Harmonic anchors:")
    for name, val in anchors.items():
        print(f"  - {name}: {val}")
    print(f"Elapsed time:        {elapsed:.6f} s")


if __name__ == "__main__":
    sample_n14 = 10000020999973
    verify_target(sample_n14)