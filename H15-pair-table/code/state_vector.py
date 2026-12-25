"""A DMRG state of 16 sites as a full vector, and the pair correlator G - F of that vector with the exact code.
    python state_vector.py STATE.pt [--open] [--apy] OUT.json
Tensors {(l, p, r): matrix}, l = (particles, 2 x spin); |r, m_r> = sum <l m_l; p m_p | r m_r> A |l m_l> |p m_p>, sites in the order of creation operators, doubly occupied = c+_up c+_dn |0>."""
import json, os, sys, numpy as np, torch
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import ed44; from measure import cg
LOC = {(0, 0): [(0, 0, 0)], (1, 1): [(1, 1, 0), (-1, 0, 1)], (2, 0): [(0, 1, 1)]}                          # p: (m_p, up, dn)
def configs(n, nu, nd):                                                                                # sorted codes up | dn << 8 of n sites
    u, d = ed44.strings(n, nu), ed44.strings(n, nd); return np.sort((u[:, None] | d[None] << 8).ravel())
def half(A, right):                                                                                    # {(l, m): (dimension of l, configurations)} at the middle bond
    n = len(A); V = {((14, 0), 0) if right else ((0, 0), 0): np.ones((1, 1))}; code = {(0, 0): np.zeros(1, int)}
    for k in range(n):
        B = A[n - 1 - k] if right else A[k]; out = {}; new = {}
        for (l, p, r), a in B.items():
            a = np.asarray(a)
            for mp, up, dn in LOC[p]:
                src, dst = (r, l) if right else (l, r)
                for m in range(-src[1], src[1] + 1, 2):
                    if (src, m) not in V: continue
                    ml, mr = (m - mp, m) if right else (m, m + mp)
                    c = cg(l[1], p[1], r[1], ml, mp, mr) if abs(ml) <= l[1] and abs(mr) <= r[1] else 0.
                    if not c: continue
                    v = V[src, m]; nu, nd = [((14 - src[0]) + s * -m) // 2 if right else (src[0] + s * m) // 2 for s in (1, -1)]; old = code[nu, nd]; key = (nu + up, nd + dn)
                    if key not in new: new[key] = configs(k + 1, *key)
                    ad = (old << 1 | up | dn << 8) if right else (old | up << k | dn << (8 + k)); ix = np.searchsorted(new[key], ad); q = (dst, ml if right else mr)
                    if q not in out: out[q] = np.zeros(((a.shape[0] if right else a.shape[1]), len(new[key])))
                    out[q][:, ix] += c * ((a if right else a.T) @ v)
        V, code = out, new
    return V, code
def inner(c, n): u, d = c & 255, c >> 8; s = np.zeros(len(c), int); [s.__iadd__((d >> i & 1) * np.array([bin(x >> (i + 1)).count('1') for x in u])) for i in range(n)]; return 1 - 2 * (s % 2)      # sign of moving all up operators to the left
def vector(A):
    L, cl = half(A[:8], False); R, cr = half(A[8:], True); st = ed44.strings(16, 7); psi = np.zeros((len(st), len(st)))
    for (nu, nd), c in cl.items():
        if (7 - nu, 7 - nd) not in cr: continue
        e = cr[7 - nu, 7 - nd]; M = sum(L[l, m].T @ R[l, m] for l, m in L if (l, m) in R and l[0] == nu + nd and m == nu - nd)
        if np.isscalar(M): continue
        M = M * (inner(c, 8)[:, None] * inner(e, 8)[None] * (-1) ** (nd * (7 - nu))); a = np.searchsorted(st, ((c & 255)[:, None] | (e & 255)[None] << 8)); b = np.searchsorted(st, ((c >> 8)[:, None] | (e >> 8)[None] << 8)); psi[a, b] = M
    return psi
def summary(X, xs):                                                                                    # X[start, site]: five displacements and the row averages, starts on one rung
    X = np.asarray(X).reshape(len(xs), 4, 4); o = {}
    for k, x in enumerate(xs):
        x0, y0 = divmod(x, 4)
        for i in range(4):
            for j in range(4): d = tuple(sorted((min((i - x0) % 4, (x0 - i) % 4), min((j - y0) % 4, (y0 - j) % 4)))); o.setdefault(f'C{d}', []).append(X[k, i, j])
        for d in (1, 2): o.setdefault(f'S({d})', []).append(X[k, (x0 + d) % 4].mean())
    return {k: float(np.mean(v)) for k, v in o.items()}
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; T, eta = ed44.lattice(4, 4, -.2, '--apy' in sys.argv, '--open' not in sys.argv); h = ed44.Hub(T, 8., 7); v = vector(torch.load(a[0], weights_only=False)); nrm = float(np.linalg.norm(v)); sym = float(abs(v - v.T).max()); v /= nrm
    E = float(np.vdot(v, h.apply(v, 1))); xs = [4, 5, 6, 7]; rho, G, F = ed44.correlators(h, v, eta, xs); r = dict(E=E, norm=nrm, asymmetry=sym, **summary(G - F, xs)); json.dump(dict(r, xs=xs, G=G.tolist(), F=F.tolist(), rho=rho.tolist()), open(a[1], 'w')); print(a[0].split('/')[-1], {k: round(x, 8) for k, x in r.items()})
