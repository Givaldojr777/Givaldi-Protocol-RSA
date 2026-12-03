# Deterministic Sexagesimal Matrix Geometry (v1.2)

**The $30 \times 4$ Topological Fold, Cascade Saturation Periods, and Zero-Load Factor Confinement**

- **Author:** Tec. Givaldo Antonio da Silva Junior (Givaldi Jr.)
- **Affiliation:** Independent Research Division, Floriano, Piauí, Brazil
- **ORCID:** [0009-0009-0007-0395](https://www.google.com/search?q=https%3A%2F%2Forcid.org%2F0009-0009-0007-0395)
- **Zenodo Archive:** DOI `10.5281/zenodo.23318998`
- **Correspondence:** `filegemas@gmail.com`

---

## Overview

This repository provides the reference implementation and audited benchmark suite for **Deterministic Sexagesimal Matrix Geometry**, a modular pre-filtering and bounded harmonic-probing framework built on the quotient ring $\mathbb{Z}_{60}$ and its Base-120 cylindrical extension $M_{30\times 4}$.

Rather than claiming an asymptotic break of general-purpose cryptographic factorization ([Lenstra 1987](https://pages.cs.wisc.edu/~cs812-1/Lenstra1987.pdf), [Lenstra \& Lenstra 1993](https://www.google.com/search?q=https%3A%2F%2Fbooks.google.lu%2Fbooks%3Fid%3D_QBvFRP69xEC)), this architecture optimizes **pre-division structural filtration** and **bounded harmonic probing** across four core pillars:

1. **High-Pass Modular Filtration ($\mathcal{B}_{16} = \mathbb{Z}_{60}^*$):** Deterministically eliminates 44 out of every 60 integers (73.33%, or $\Phi_{22} = 22$ non-coprime integers per 30-unit semi-cycle) prior to trial division.
2. **Topological Manifold Folding ($M_{30\times 4}$):** Couples the lower block ($01\text{--}60$) and upper mirror block ($61\text{--}120$) via exact antipodal jump operators $\Delta_{\text{fold}} \in \{+59, +61\}$.
3. **Cascade Saturation Period Confinement ($k^* = \lceil m/2 \rceil$):** Under recursive Base-60 Euclidean descent $C_k = (C_{k-1} - G_k)/60$, bounds balanced factor pairs $(Q, P)$ within $[C_{k^*}, C_{k^*-1}]$ and their primary cycle indices $(c_q, c_p)$ within $[C_{k^*+1}, C_{k^*}]$ whenever $1 \le P/Q \le \min(60^{2k^*}/N,\; N/60^{2(k^*-1)})$.
4. **Decoupled Two-Stage Protocol:** Separates lightweight modular descent from division, evaluating a fixed-size harmonic probe ($\le 96$ candidates across six discrete anchors, including `1:1`, `1:10`, `7:419`, and `10:1`) in $< 0.002\text{ s}$, backed by a deterministic $\mathcal{B}_{16}$-filtered scan within $[C_{k^*}, \lfloor\sqrt{N}\rfloor]$ for intermediate balanced ratios.

---

## Quickstart

Requires Python 3.8+ (standard library only, no external dependencies).

Run the default 14-digit demonstration ($N_{14} = 10000020999973$):

```bash
python3 separar_coprimos_periodo_k_star.py
```

Run the full 16-target audited benchmark suite (2 to 24 digits, including exact validated semiprimes `B5 = 3601923067` and `B8 = 360000000000000000011567`):

```bash
python3 separar_coprimos_periodo_k_star.py --suite
```

---

## Changelog (v1.1 → v1.2)

- **Cascade Midpoint Fix:** Updated $k^* = \lceil m/2 \rceil$ (`(m + 1) // 2`) so odd-level cascades (`m = 3, 5, 7`) align with Central Anchor Containment ($C_{k^*} \le \lfloor\sqrt{N}\rfloor \le C_{k^*-1}$).
- **Balanced Regime Bound:** Formalized the aspect-ratio hypothesis $\rho_{\max}(N)$ in Theorem 3.1 and separated unbalanced targets (`B5`, `B8`) explicitly.
- **Six Harmonic Anchors Aligned:** Added the missing `7:419` Saturation Harmonic Anchor to the reference Python implementation and included a deterministic $\mathcal{B}_{16}$ fallback scan inside $[C_{k^*}, \lfloor\sqrt{N}\rfloor]$.
- **Exact Table 2 Targets:** Replaced `B5` (`3601920247`, which had composite factor `76636601 = 1277 × 60013`) with exact semiprime `3601923067 = 47 × 76636661`, and replaced `B8` scientific notation with exact 24-digit semiprime `360000000000000000011567 = 7 × 51428571428571428573081`.

---

## Citation

```bibtex
@misc{silva_junior_2026_sexagesimal,
  author       = {da Silva Junior, Givaldo Antonio},
  title        = {Deterministic Sexagesimal Matrix Geometry: The 30x4 Topological Fold, Cascade Saturation Periods, and Zero-Load Factor Confinement (v1.2)},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.23318998}
}
```
