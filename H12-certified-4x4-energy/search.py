#!/usr/bin/env python3
"""Floating-point search: lowest levels of every block, choice of the constants, trial vector. Nothing here is trusted."""
import argparse, json, os, time
from fractions import Fraction as Fr
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
import check as c

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=7), ap.add_argument("--out", default="cert_new"), ap.add_argument("--cpu", action="store_true")
ap.add_argument("--only"), ap.add_argument("--z", default="-759/64"), ap.add_argument("--nu", default="-23/2"), ap.add_argument("--e1", default="-21/2"), ap.add_argument("--Kcut", type=int, default=-20)
a = ap.parse_args()
sp, dev, U, lev, best = c.Species(a.n), c.Device(a.cpu), 8, {}, None
xp = dev.xp
for i, (name, g) in enumerate(c.blocks()):
    if a.only and i not in map(int, a.only.split(",")):
        continue
    t = time.time()
    B = c.Block(sp, g, U)
    M, sq = [xp.asarray(v) for v in B.csr(0, B.n, 0, B.n)], np.sqrt(B.om.astype(float))
    dg = xp.asarray(U * B.D, np.float64)

    def H(v):
        y = xp.zeros((B.n, 1))
        dev.mul(M, xp.asarray(v.ravel() / sq)[:, None], y, 1.0, dg)
        return (y if xp is np else y.get())[:, 0] * sq

    w, V = eigsh(LinearOperator((B.n, B.n), H, dtype=float), k=3, which="SA", tol=1e-9, ncv=30, v0=np.random.default_rng(0).standard_normal(B.n))
    o = np.argsort(w)
    lev[name] = [float(x) for x in w[o]]
    print(i, name, B.n, B.n0, lev[name], f"{time.time() - t:.0f} s", flush=True)
    if best is None or w[o[0]] < best[0]:
        v = V[:, o[0]]
        w0, v = eigsh(LinearOperator((B.n, B.n), H, dtype=float), k=1, which="SA", tol=0, ncv=20, v0=v)
        best = w0[0], name, v[:, 0] / sq
os.makedirs(a.out, exist_ok=True)
x = best[2]
q = 30 - int(np.ceil(np.log2(np.abs(x).max())))
x = np.rint(x * 2.0 ** q).astype(np.int32)
np.save(f"{a.out}/ground_vector.npy", x)
lo, up, _ = c.temple(c.Block(sp, dict(c.blocks())[best[1]], U), x, Fr(a.nu))
claim = [c.dec(min(lo, Fr(a.z)), 12, False), c.dec(up, 12, True)]
other = min((l[0] for k, l in lev.items() if k != best[1]), default=None)
print("E0", best[:2], "second level in block", lev[best[1]][1], "lowest elsewhere", other)
json.dump(lev, open(f"{a.out}/levels_floating_point.json", "w"), indent=1)
json.dump(dict(n=a.n, U=U, z=a.z, nu=a.nu, e1=a.e1, Kcut=a.Kcut, tau=[0.03, 0.02, 0.01], ground_block=best[1], vector="ground_vector.npy", claim=claim), open(f"{a.out}/certificate.json", "w"), indent=1)
