#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GIVALDI PROTOCOL: ZERO-LOAD COPRIME SEPARATOR & CASCADE ENGINE (v1.2)
Author: Tec. Givaldo Antonio da Silva Junior (Givaldi Jr.)
ORCID: 0009-0009-0007-0395 | Zenodo DOI: 10.5281/zenodo.23318998
Correspondence: filegemas@gmail.com
"""
import argparse
import math
import time

BASES_16 = [1, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 49, 53, 59]


def descer_cascata_leve(N: int):
    """Execute recursive Base-60 Euclidean modular descent down to C_m = 0."""
    niveis = []
    atual = N
    k = 1
    while atual > 0:
        gk = atual % 60
        prox = (atual - gk) // 60
        niveis.append((k, atual, gk, prox))
        atual = prox
        k += 1
    return niveis


def extrair_16_coprimos_da_ancora(val_ancora: int):
    """Extract the 16 coprime candidates (B_16 = Z_60*) in the 60-block of val_ancora."""
    ciclo = max(0, val_ancora // 60)
    bloco = 60 * ciclo
    return [(bloco + b, ciclo, b) for b in BASES_16 if (bloco + b) > 1]


def executar_protocolo_zero_carga(N: int, rotulo: str, usar_fallback_b16: bool = True, verbose: bool = True):
    """Run the two-stage Zero-Load Decoupled Protocol on semiprime target N."""
    t0 = time.perf_counter()

    # Stage 0: Base-60 ignition check for unbalanced small factors (Q < 60)
    for b in BASES_16:
        if b > 1 and N % b == 0:
            t_ign = time.perf_counter() - t0
            res = (b, N // b, "Ignition Hit (B16)", t_ign, 0.0, 15)
            if verbose:
                print(f"[{rotulo}] Digits: {len(str(N))} | Ignition Hit (B16): Q = {res[0]} x P = {res[1]} ({t_ign:.6f}s)")
            return res

    # Stage 1: Zero-load Base-60 cascade descent and 6-anchor mapping
    niveis = descer_cascata_leve(N)
    m = len(niveis)
    k_star = (m + 1) // 2  # ceil(m / 2)
    C_k_star = niveis[k_star - 1][3]
    C_k_star_m1 = niveis[k_star - 1][1]
    C2 = niveis[1][3] if m > 1 else 0
    raiz_n = math.isqrt(N)

    ancoras = [
        ("1. Borda Inferior k* (C_{k*})", C_k_star),
        ("2. Ancora Menor 1:10", 60 * math.isqrt(max(1, C2 // 10))),
        ("3. Ancora Saturacao 7:419", 60 * math.isqrt(max(1, (C2 * 7) // 419))),
        ("4. Ancora Central 1:1", raiz_n),
        ("5. Ancora Maior 10:1", 60 * math.isqrt(max(1, C2 * 10))),
        ("6. Borda Superior k* (C_{k*-1})", max(1, C_k_star_m1 - 60)),
    ]

    todos_coprimos = []
    vistos = set()
    for nome_a, val_a in ancoras:
        for cp, cic, b in extrair_16_coprimos_da_ancora(val_a):
            if cp not in vistos:
                vistos.add(cp)
                todos_coprimos.append((nome_a, cp, cic, b))
    t_fase1 = time.perf_counter() - t0

    # Stage 2: On-demand direct division over the isolated harmonic candidate set
    t1 = time.perf_counter()
    fator_encontrado = None
    for origem, cp, cic, bp in todos_coprimos:
        if N % cp == 0:
            quoc = N // cp
            fator_encontrado = (min(cp, quoc), max(cp, quoc), origem)
            break

    # Deterministic B16-filtered fallback within [C_{k*}, isqrt(N)] for intermediate balanced ratios
    if fator_encontrado is None and usar_fallback_b16:
        for ciclo in range(raiz_n // 60, max(0, C_k_star // 60) - 1, -1):
            bloco = 60 * ciclo
            for b in BASES_16:
                cp = bloco + b
                if 1 < cp <= raiz_n and N % cp == 0:
                    fator_encontrado = (cp, N // cp, "Fallback B16 [C_{k*}, sqrt(N)]")
                    break
            if fator_encontrado is not None:
                break
    t_fase2 = time.perf_counter() - t1

    if verbose:
        print(f"[{rotulo}] Digits: {len(str(N))} | m={m} | k*={k_star} | Probe Cands: {len(todos_coprimos)}")
        print(f"  Phase 1 (Filter): {t_fase1:.6f}s | Phase 2 (Division): {t_fase2:.6f}s")
        if fator_encontrado:
            print(f"  SUCCESS ({fator_encontrado[2]}): Q = {fator_encontrado[0]} x P = {fator_encontrado[1]}")
        else:
            print("  NO FACTOR FOUND IN BOUNDED RANGE")

    if fator_encontrado:
        return (fator_encontrado[0], fator_encontrado[1], fator_encontrado[2], t_fase1, t_fase2, len(todos_coprimos))
    return None


def rodar_suite_tabela_2():
    """Run all 16 audited 2-to-24-digit benchmark targets from Table 2."""
    targets = [
        ("B1", 91),
        ("B2", 119),
        ("P1", 47083),
        ("P2", 248263),
        ("B3", 403967),
        ("P3", 2157263),
        ("P5", 301381637),
        ("P6", 3022895207),
        ("B5", 3601923067),
        ("P7", 20001500027),
        ("P8", 840006100007),
        ("P9", 7000044500051),
        ("P10", 8100018900011),
        ("B6", 10000020999973),
        ("B7", 360000043200000767),
        ("B8", 360000000000000000011567),
    ]
    print("=== Audited Table 2 Benchmark Suite (2 to 24 Digits) ===")
    for cid, N in targets:
        executar_protocolo_zero_carga(N, cid, usar_fallback_b16=True, verbose=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Givaldi Protocol v1.2 — Sexagesimal Zero-Load Engine")
    parser.add_argument("--suite", action="store_true", help="Run all 16 audited Table 2 targets (2–24 digits)")
    args = parser.parse_args()
    if args.suite:
        rodar_suite_tabela_2()
    else:
        N_14 = 10000020999973
        executar_protocolo_zero_carga(N_14, "TARGET N_14 DEMO")