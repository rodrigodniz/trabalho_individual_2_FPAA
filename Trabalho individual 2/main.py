#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MaxMin Select (Divide and Conquer)
----------------------------------
Implementa a seleção simultânea do menor e do maior elemento de uma sequência
usando a técnica de Divisão e Conquista (recursão).

Retorna também o número de comparações realizadas.

Uso rápido:
    python main.py 3 5 2 9 1 8
    echo "3, 5, 2, 9, 1, 8" | python main.py --stdin
    python main.py --test   # roda testes rápidos de sanidade
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple, Sequence
import argparse
import sys
import re
import random


@dataclass(frozen=True)
class MaxMinResult:
    minimo: float
    maximo: float
    comparacoes: int


def _maxmin_rec(arr: Sequence[float], lo: int, hi: int) -> MaxMinResult:
    """Resolve [lo..hi] (inclusive) por recursão.
    Base cases:
      - 1 elemento -> 0 comparações.
      - 2 elementos -> 1 comparação.
    Passo recursivo: divide em duas metades e combina com +2 comparações.
    """
    if lo == hi:
        # Um único elemento: min = max = arr[lo]; 0 comparações
        return MaxMinResult(arr[lo], arr[lo], 0)

    if hi == lo + 1:
        # Dois elementos: 1 comparação
        if arr[lo] <= arr[hi]:
            return MaxMinResult(arr[lo], arr[hi], 1)
        else:
            return MaxMinResult(arr[hi], arr[lo], 1)

    mid = (lo + hi) // 2
    left = _maxmin_rec(arr, lo, mid)
    right = _maxmin_rec(arr, mid + 1, hi)

    # Combinação: 2 comparações (min(left.min, right.min) e max(left.max, right.max))
    minimo = left.minimo if left.minimo <= right.minimo else right.minimo
    maximo = left.maximo if left.maximo >= right.maximo else right.maximo
    comparacoes = left.comparacoes + right.comparacoes + 2

    return MaxMinResult(minimo, maximo, comparacoes)


def maxmin_divide_and_conquer(arr: Sequence[float]) -> MaxMinResult:
    """Interface pública: valida entrada e chama a recursão."""
    if not arr:
        raise ValueError("A sequência não pode ser vazia.")
    return _maxmin_rec(arr, 0, len(arr) - 1)


def maxmin_linear(arr: Sequence[float]) -> MaxMinResult:
    """Versão linear (baseline) para comparação: varre o array e atualiza min/max.
    Conta comparações de forma explícita.
    """
    if not arr:
        raise ValueError("A sequência não pode ser vazia.")

    minimo = maximo = arr[0]
    comps = 0
    for x in arr[1:]:
        comps += 1
        if x < minimo:
            minimo = x
        else:
            comps += 1  # só comparamos com maximo quando não atualizamos o minimo
            if x > maximo:
                maximo = x
    return MaxMinResult(minimo, maximo, comps)


def _parse_numbers_from_stdin() -> List[float]:
    raw = sys.stdin.read()
    parts = re.split(r"[,\s]+", raw.strip())
    return [float(p) for p in parts if p]


def _build_cli() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="MaxMin Select (Divisão e Conquista)")
    p.add_argument("numeros", nargs="*", type=float, help="Sequência de números.")
    p.add_argument("--stdin", action="store_true", help="Ler números do stdin (separados por espaço ou vírgula).")
    p.add_argument("--baseline", action="store_true", help="Também calcular a versão linear para comparar comparações.")
    p.add_argument("--test", action="store_true", help="Executa testes rápidos de sanidade.")
    return p


def _run_tests() -> None:
    """Testes rápidos: compara com min()/max() do Python e confere limites de comparações."""
    # Casos simples
    for arr in ([42], [2, 1], [1, 2], [3, 1, 2], [5, -1, 5, 0, 10, 7]):
        r = maxmin_divide_and_conquer(arr)
        assert r.minimo == min(arr) and r.maximo == max(arr)

    # Aleatórios
    for n in range(1, 101):
        for _ in range(20):
            arr = [random.randint(-1000, 1000) for _ in range(n)]
            r = maxmin_divide_and_conquer(arr)
            assert r.minimo == min(arr) and r.maximo == max(arr)
            # Limite superior conhecido ~ ceil(3n/2) - 2 (suficiente para sanity check)
            import math
            assert r.comparacoes <= math.ceil(1.5 * n) - 1  # margem folgada

    print("✓ Testes OK (corretude e limites básicos).")


def main(argv: List[str] | None = None) -> int:
    args = _build_cli().parse_args(argv)

    if args.test:
        _run_tests()
        return 0

    if args.stdin:
        numeros = _parse_numbers_from_stdin()
    else:
        numeros = list(args.numeros)

    if not numeros:
        print("Forneça números (ex.: python main.py 3 5 2 9) ou use --stdin.", file=sys.stderr)
        return 2

    res = maxmin_divide_and_conquer(numeros)
    print(f"Entrada: {numeros}")
    print(f"Menor  : {res.minimo}")
    print(f"Maior  : {res.maximo}")
    print(f"Comparações (Divisão e Conquista): {res.comparacoes}")

    if args.baseline:
        base = maxmin_linear(numeros)
        print(f"Comparações (Linear baseline)   : {base.comparacoes}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
