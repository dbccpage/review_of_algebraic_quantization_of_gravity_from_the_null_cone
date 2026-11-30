#!/usr/bin/env python3
"""Exact finite Gram completeness auditor (standard library only).

Given a PSD rational Gram matrix, with the first p preparations designated as
product-boundary preparations, return the residual Gram matrix of the remaining
preparations after orthogonal projection onto their span. Singular G_PP is
handled by choosing independent original columns; no floating pseudoinverse.

CLI: py -3.12 scripts/gram_audit.py records/gram_example.json
Input: {"gram": [["1", "0", ...], ...], "product_count": 3}
"""
import json
import sys
from fractions import Fraction as F


def matrix(values):
    # Reject floats and booleans: the intended certificate is exact and its input must say so.
    if any(isinstance(x, (float, bool)) for row in values for x in row):
        raise ValueError("Use integers or rational strings, not floating or boolean values")
    return [[F(x) for x in row] for row in values]


def pivot_columns(a):
    if not a:
        return []
    r = [row[:] for row in a]
    n, m = len(r), len(r[0])
    pivots, row = [], 0
    for col in range(m):
        k = next((k for k in range(row, n) if r[k][col]), None)
        if k is None:
            continue
        r[row], r[k] = r[k], r[row]
        scale = r[row][col]
        r[row] = [x / scale for x in r[row]]
        for k in range(n):
            if k != row:
                factor = r[k][col]
                r[k] = [x - factor * y for x, y in zip(r[k], r[row], strict=True)]
        pivots.append(col)
        row += 1
        if row == n:
            break
    return pivots


def inverse(a):
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("Inverse requires a square matrix")
    r = [row[:] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        k = next((k for k in range(i, n) if r[k][i]), None)
        if k is None:
            raise ValueError("Singular inverse")
        r[i], r[k] = r[k], r[i]
        scale = r[i][i]
        r[i] = [x / scale for x in r[i]]
        for k in range(n):
            if k != i:
                factor = r[k][i]
                r[k] = [x - factor * y for x, y in zip(r[k], r[i], strict=True)]
    return [row[n:] for row in r]


def positive_semidefinite(a):
    """Exact symmetric elimination, including the zero-pivot row condition."""
    n = len(a)
    if any(len(row) != n for row in a):
        return False
    if any(a[i][j] != a[j][i] for i in range(n) for j in range(n)):
        return False
    r = [row[:] for row in a]
    for i in range(n):
        pivot = r[i][i]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(r[i][j] != 0 for j in range(i + 1, n)):
                return False
            continue
        for j in range(i + 1, n):
            for k in range(j, n):
                value = r[j][k] - r[j][i] * r[i][k] / pivot
                r[j][k] = r[k][j] = value
        for j in range(i + 1, n):
            r[j][i] = r[i][j] = F(0)
    return True


def gram_residual(values, product_count):
    g = matrix(values)
    n, p = len(g), product_count
    if not isinstance(p, int) or isinstance(p, bool) or not 0 <= p <= n:
        raise ValueError("product_count must be an integer between zero and matrix size")
    if not positive_semidefinite(g):
        raise ValueError("Input Gram matrix is not symmetric positive semidefinite")
    pp = [row[:p] for row in g[:p]]
    independent = pivot_columns(pp)
    gi = [[g[i][j] for j in independent] for i in independent]
    inv = inverse(gi)
    connected = range(p, n)
    s = [
        [
            g[c][d]
            - sum(
                (
                    g[c][i] * inv[u][v] * g[j][d]
                    for u, i in enumerate(independent)
                    for v, j in enumerate(independent)
                ),
                F(0),
            )
            for d in connected
        ]
        for c in connected
    ]
    rank_p, rank_g, rank_s = len(independent), len(pivot_columns(g)), len(pivot_columns(s))
    if not positive_semidefinite(s):
        raise ValueError("Schur complement residual failed positive semidefinite check")
    if rank_g != rank_p + rank_s:
        raise ValueError("Schur rank identity failed")
    return {
        "independent_product_indices": independent,
        "residual_gram": [[str(x) for x in row] for row in s],
        "rank_product": rank_p,
        "rank_total": rank_g,
        "additional_independent_directions": rank_s,
        "complete_for_supplied_connected_preparations": rank_s == 0,
        "scope": "Only the supplied finite Gram data; no conclusion about omitted preparations",
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: py -3.12 gram_audit.py input.json")
    with open(sys.argv[1], encoding="utf-8") as f:
        request = json.load(f)
    print(json.dumps(gram_residual(request["gram"], request["product_count"]), indent=2))
