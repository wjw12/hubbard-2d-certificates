#!/usr/bin/env python3
"""Floating-point cross-check of the trial vector in the full space of 130,873,600 states (GPU, 4 GB).
The matrix-vector product is written separately: psi -> K1 psi + psi K1 + 8 D psi on the 11440 x 11440 matrix psi, with torus
coordinates and row-major site order (check.py uses the 4-cube labels)."""
import sys
from itertools import combinations
import numpy as np, cupy as cp
import check as c                                    # only for the orbit table of the trial vector

sp = c.Species(7)
B = c.Block(sp, dict(c.blocks())["k0:D4a:+"], 8)
v = np.load(sys.argv[1]).astype(np.float64)
psi = np.where(B.tab != 0, np.sign(B.tab) * v[np.abs(B.tab) - 1], 0).reshape(sp.C, sp.C)
del B
# relabel sites: cube label -> x + 4 y, with the reordering sign of the seven operators
gray = [0, 1, 3, 2]
new = {gray[x] | gray[y] << 2: x + 4 * y for x in range(4) for y in range(4)}
occ = np.array(sorted(sum(1 << i for i in s) for s in combinations(range(16), 7)))
where = {int(m): i for i, m in enumerate(occ)}
to, sg = np.zeros(sp.C, int), np.zeros(sp.C)
for i, m in enumerate(sp.conf):
    s = [new[k] for k in range(16) if m >> k & 1]
    to[i], sg[i] = where[sum(1 << k for k in s)], (-1) ** sum(a > b for a, b in combinations(s, 2))
back = np.argsort(to)
psi = psi[back][:, back] * sg[back][:, None] * sg[back]
r, q, a = [], [], []
for i, m in enumerate(occ):
    m = int(m)
    for x in range(4):
        for y in range(4):
            j = x + 4 * y
            if m >> j & 1:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    k = (x + dx) % 4 + 4 * ((y + dy) % 4)
                    if not m >> k & 1:
                        t = m ^ 1 << j
                        r.append(where[t | 1 << k]), q.append(i)
                        a.append(-(-1.0) ** (bin(t & ((1 << j) - 1)).count("1") + bin(t & ((1 << k) - 1)).count("1")))
order = np.argsort(np.array(r), kind="stable")
per = np.bincount(r, minlength=sp.C)
r, q, a = np.array(r)[order], np.array(q)[order], np.array(a)[order]
P, out = cp.asarray(psi), None
del psi
ptr = np.concatenate([[0], np.cumsum(per)])


def left(X):
    Y = cp.zeros_like(X)
    for s in range(per.max()):                       # s-th hop into every configuration
        k = np.flatnonzero(per > s)
        e = ptr[k] + s
        for z in range(0, len(k), 2000):
            Y[cp.asarray(k[z:z + 2000])] += cp.asarray(a[e[z:z + 2000]])[:, None] * X[cp.asarray(q[e[z:z + 2000]])]
    return Y


D = cp.asarray(np.bitwise_count(occ[:, None] & occ[None, :]).astype(np.float32))
n2 = float((P * P).sum())
Y = left(P)
cp.get_default_memory_pool().free_all_blocks()
Y += left(P.T.copy()).T
for z in range(0, len(P), 1000):
    Y[z:z + 1000] += 8 * D[z:z + 1000] * P[z:z + 1000]
rho = float((P * Y).sum()) / n2
Y -= rho * P
print(f"full space: Rayleigh quotient {rho:.13f}, squared residual {float((Y * Y).sum()) / n2:.3e}")
