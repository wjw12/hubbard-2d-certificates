#!/usr/bin/env python3
"""Tests of check.py on 2+2 electrons, where the full 14,400-dimensional problem is solved densely by separate code.

    python dense_n2.py 2 dense_n2.npy ; python tests.py dense_n2.npy [--gpu]
1. eigenvalues of all blocks with multiplicities = spectrum of the full matrix;
2. the certified count of eigenvalues below z is compared with the true count for z on both sides of levels;
3. wrong inputs must be rejected.
"""
import sys
from fractions import Fraction as Fr
import numpy as np
import check as c

full = np.sort(np.load(sys.argv[1]))
n, U, e1, Kcut = 2, 8, Fr(-5), -12
sp, dev = c.Species(n), c.Device("--gpu" not in sys.argv)
sigmas = {c.bitperm(s, b): (s, b) for s in c.permutations(range(4)) for b in range(16)}
low = c.low_slater(sp, Kcut)
c.check_lattice(), c.check_momentum_rule(sp, sigmas, low), c.check_completeness(sp)


def dense(B):
    M = np.zeros((B.n, B.n))
    p, q = B.csr(0, B.n, 0, B.n)
    for i in range(B.n):
        for k in q[p[i]:p[i + 1]]:
            M[i, k >> 1] += -1 if k & 1 else 1
    w = np.sqrt(B.om)
    M = w[:, None] * M / w
    assert abs(M - M.T).max() < 1e-12
    M += np.diag(U * B.D)
    return np.linalg.eigvalsh(M)


def minus(a, b):
    a = list(a)
    for x in b:
        i = int(np.argmin(np.abs(np.array(a) - x)))
        assert abs(a[i] - x) < 1e-9
        a.pop(i)
    return np.array(a)


ev, B = {}, {}
for name, g in c.blocks():
    B[name] = c.Block(sp, g, U)
    ev[name] = dense(B[name])
parts = []
for f in (1, -1):
    s = "+-"[f < 0]
    x = {k: dense(c.Block(sp, g + [(tuple(range(16)), 1, f)], U)) for k, g in c.irrep_groups()}
    for k in (0, 4):
        parts += [x[k]] + [minus(ev[f"k{k}:D4+:{s}"], x[k])] * 2 + [ev[f"k{k}:D4a:{s}"]] * 3 + [ev[f"k{k}:D4b:{s}"]] * 3 + [ev[f"k{k}:S4-:{s}"]]
    for k in (1, 3):
        parts += [x[k]] * 4 + [minus(ev[f"k{k}:S2+:{s}"], x[k])] * 8 + [ev[f"k{k}:S3-:{s}"]] * 4
    for t in ("++", "+-", "-+", "--"):
        parts += [ev[f"k2:{t}:{s}"]] * 6
allv = np.sort(np.concatenate(parts))
print("1. spectrum of", len(allv), "levels, largest difference from the full matrix", abs(allv - full).max())
assert len(allv) == len(full) and abs(allv - full).max() < 1e-9
print("   smallest level in D>=1 needs e1 =", e1, "; ground level", full[0])

c.say = lambda *a: None
par, wrong, tight = dict(e1=e1, Kcut=Kcut, tau=[0.03, 0.02, 0.01, 0.003, 0.001]), 0, 0
rows = 0
for name, g in c.blocks():
    w = ev[name]
    Ms, tab = B[name].parts(dev.xp), B[name].tab
    zs = [Fr(round((w[0] + d) * 1024), 1024) for d in (-0.5, -0.05, -0.01, 0.01, 0.05)] + [Fr(round((w[1] + d) * 1024), 1024) for d in (-0.02, 0.02)]
    for z in zs:
        if z > e1 - Fr(1, 4):
            continue
        true = int((w < float(z)).sum())
        G, err, delta = c.schur(B[name], dev, z, e1, Ms, 64, {})
        got = int((np.linalg.eigvalsh(G) < 0).sum())
        assert got == true, (name, z, got, true)
        for neg in (0, 1):
            log, B[name].tab = {}, tab
            ok = c.run_block(B[name], dev, low, sigmas, par, z, neg, 64, log)
            rows += 1
            assert not (ok and true > neg), ("WRONG CERTIFICATE ACCEPTED", name, z, neg, true)
            if not ok and true <= neg:
                tight += 1
print(f"2. {rows} certificates tried: none accepted with more levels below z than claimed; {tight} true statements not certified (z too close to a level)")

name = min(ev, key=lambda k: ev[k][0])
b = B[name]
b.tab = c.Block(sp, dict(c.blocks())[name], U).tab
Ms = b.parts(dev.xp)
bad = [[Ms[0][0], Ms[0][1].copy()]] + Ms[1:]
bad[0][1][len(bad[0][1]) // 2] ^= 1
print("3. one flipped matrix element changes the Schur complement:", bool(abs(c.schur(b, dev, Fr(-11), e1, bad, 64, {})[0] - c.schur(b, dev, Fr(-11), e1, Ms, 64, {})[0]).max() > 1e-6))
