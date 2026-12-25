"""Singlet pair correlations of an SU(2) MPS between all nearest-neighbour bonds that do not interleave in the site order.
    S_ab^+ = (c+_a,up c+_b,dn - c+_a,dn c+_b,up)/sqrt(2),   C[(a,b),(c,d)] = <S_ab^+ S_cd>  for max(a,b) < min(c,d).
S_ab^+ is a scalar under spin rotations, so its environments are diagonal in the spin of the bond and all later sites enter with factor 1. Only the
sites between a and b need recoupling coefficients, which are summed here from Clebsch-Gordan coefficients. The MPS is right-canonical (centre at site 0)."""
import numpy as np
from functools import lru_cache
from math import factorial as f, sqrt
@lru_cache(None)
def cg(a, b, c, A, B, C):                        # <a/2 A/2; b/2 B/2 | c/2 C/2>, all arguments doubled
    if A + B != C or not abs(a - b) <= c <= a + b or (a + b + c) % 2 or abs(A) > a or abs(B) > b or abs(C) > c or (a + A) % 2 or (b + B) % 2: return 0.
    h = lambda x: f(x // 2)
    p = sqrt((c + 1) * h(a + b - c) * h(a - b + c) * h(-a + b + c) / h(a + b + c + 2)) * sqrt(h(a + A) * h(a - A) * h(b + B) * h(b - B) * h(c + C) * h(c - C))
    s = 0.
    for k in range(0, 200, 2):
        d = [k, a + b - c - k, a - A - k, b + B - k, c - b + A + k, c - a - B + k]
        if min(d) >= 0: s += (-1) ** (k // 2) / np.prod([float(h(x)) for x in d])
    return p * s
@lru_cache(None)
def rec(l1, p1, r1, l, p, r, k1, k2, k):         # <(l1 p1) r1 || [A^k1 x B^k2]^k || (l p) r> for unit reduced elements of A and B, spins doubled
    t = 0.
    for m1 in (r1,):
        for q in range(-k, k + 1, 2):
            m = m1 - q; n = cg(r, k, r1, m, q, m1)
            if not n: continue
            s = 0.
            for ml in range(-l, l + 1, 2):
                mp = m - ml; c0 = cg(l, p, r, ml, mp, m)
                if not c0: continue
                for q1 in range(-k1, k1 + 1, 2):
                    q2 = q - q1; s += c0 * cg(k1, k2, k, q1, q2, q) * cg(l, k1, l1, ml, q1, ml + q1) * cg(p, k2, p1, mp, q2, mp + q2) * cg(l1, p1, r1, ml + q1, mp + q2, m1)
            return s / n
    return 0.
def elements(sgn):                               # reduced elements <n' 2s'||op||n 2s> on one site: c+ = (c+_up, c+_dn) and d = (c_dn, -c_up); sgn: sign of the doubly occupied basis state
    return {'c': {((1, 1), (0, 0)): 1., ((2, 0), (1, 1)): -sgn * sqrt(2)}, 'd': {((0, 0), (1, 1)): -sqrt(2), ((1, 1), (2, 0)): -sgn}, 'n': {((1, 1), (1, 1)): 1., ((2, 0), (2, 0)): 2.}, 's': {((1, 1), (1, 1)): sqrt(3) / 2}}
class Arr:                                         # the few array operations used below, for NumPy or for PyTorch on a device
    def __init__(s, torch=None, dtype=None, device=None):
        s.eye = (lambda n: torch.eye(n, dtype=dtype, device=device)) if torch else np.eye; s.one = (lambda: torch.ones((1, 1, 1), dtype=dtype, device=device)) if torch else (lambda: np.ones((1, 1, 1)))
        s.zeros = (lambda *n: torch.zeros(n, dtype=dtype, device=device)) if torch else (lambda *n: np.zeros(n)); s.cat = torch.cat if torch else np.concatenate; s.dot = (lambda e, r: (e * r).sum((1, 2)).double().cpu().numpy()) if torch else (lambda e, r: np.tensordot(e, r, 2)); s.get = (lambda t: t.to(device)) if torch else (lambda t: t); s.host = (lambda t: t.to('cpu')) if torch else (lambda t: t)
class Chain:
    @classmethod
    def of(cls, tensors, nel, xp, sgn=1., bra=None): s = cls.__new__(cls); s.N, s.T, s.nel, s.xp, s.el, s.cache = len(tensors), tensors, nel, xp, elements(sgn), {}; s.B = tensors if bra is None else bra; return s        # bra: another state for matrix elements <bra| |ket>
    def __init__(s, mps, sgn=1.):
        s.xp = Arr()
        from pyblock2.algebra.io import MPSTools
        key = lambda q: (int(q.n), int(q.twos)); t = MPSTools.from_block2(mps).tensors; s.N = len(t); s.T = []; s.el = elements(sgn); s.cache = {}
        for i, x in enumerate(t):
            B = {}
            for b in x.blocks:
                q = [key(y) for y in b.q_labels]; a = np.asarray(b.reduced, float)
                if len(q) == 2: q = [(0, 0)] + q if i == 0 else q + [None]; a = a.reshape(1, -1) if i == 0 else a.reshape(-1, 1)
                B[tuple(q)] = a.reshape(a.shape[0], a.shape[-1])
            s.T.append(B)
        s.B = s.T
        l, p, _ = next(iter(s.T[-1])); s.nel = l[0] + p[0]; s.T[-1] = {(l, p, (s.nel, 0)): a for (l, p, _), a in s.T[-1].items()}
    def terms(s, i, op, dn, k1, k):               # list of (bra tensor, ket tensor, coefficient). op None, 'c' or 'd' acts on site i after a left operator of rank k1 and charge dn; total rank k
        if (i, op, dn, k1, k) not in s.cache:
            out = []; T = s.T[i]; Tb = s.B[i]; mv = {None: 0, 'n': 0, 's': 0, 'c': 1, 'd': -1}[op]; rk = {'c': 1, 'd': 1, 's': 2}.get(op, 0)
            byp = {}
            for (l, p, r) in Tb: byp.setdefault(p, []).append((l, r))
            for (l, p, r) in T:
                for p1 in byp:
                    if op is None and p1 != p or op and (p1, p) not in s.el[op]: continue
                    for l1, r1 in byp[p1]:
                        if l1[0] - l[0] != dn or r1[0] - r[0] != dn + mv or abs(l1[1] - l[1]) > k1 or abs(r1[1] - r[1]) > k: continue
                        c = rec(l1[1], p1[1], r1[1], l[1], p[1], r[1], k1, rk, k) * (s.el[op][p1, p] * (-1) ** (l[0] * rk) if op else 1.)
                        if abs(c) > 1e-14: out.append(((l1, p1, r1), (l, p, r), c))
            s.cache[i, op, dn, k1, k] = out
        return s.cache[i, op, dn, k1, k]
    def fwd(s, E, i, op=None, dn=0, k1=0, k=0):   # left environments {(q_bra, q_ket): [n_op, m_bra, m_ket]} from the bond left of i to the bond right of i
        out, x, last = {}, None, None
        for b, a, c in s.terms(i, op, dn, k1, k):
            if (b[0], a[0]) not in E: continue
            if (b[0], a) != last: e = E[b[0], a[0]]; last = (b[0], a); x = (e.reshape(-1, e.shape[2]) @ s.xp.get(s.T[i][a])).reshape(e.shape[0], e.shape[1], -1)
            y = (s.xp.get(s.B[i][b]).T * c) @ x; q = (b[2], a[2]); out[q] = out[q] + y if q in out else y
        return out
    def bwd(s, R, i, op=None, dn=0, k1=0, k=0):   # the adjoint map: right environments {(q_bra, q_ket): matrix}
        out = {}
        for b, a, c in s.terms(i, op, dn, k1, k):
            if (b[2], a[2]) in R: y = c * (s.xp.get(s.B[i][b]) @ (R[b[2], a[2]] @ s.xp.get(s.T[i][a]).T)); q = (b[0], a[0]); out[q] = out[q] + y if q in out else y
        return out
    def close(s, a, b):                            # right environment of S_ab at the bond left of a, all later sites being right-canonical
        R = {}
        for (l, p, r), t in s.T[b].items(): R[r, r] = s.xp.eye(t.shape[1])
        R = s.bwd(R, b, 'd', 1, 1, 0)
        for i in range(b - 1, a, -1): R = s.bwd(R, i, None, 1, 1, 1)
        R = s.bwd(R, a, 'd', 2, 0, 1); return {q: -r for q, r in R.items()}
class Sites:                                       # tensors read from the host when needed, the last `keep` sites stay on the device; load(i) returns the blocks {(l,p,r): matrix} of site i
    def __init__(s, load, n, keep): s.load, s.n, s.keep, s.c = load, n, keep, {}
    def __len__(s): return s.n
    def __getitem__(s, i):
        if i not in s.c:
            while len(s.c) >= s.keep: del s.c[next(iter(s.c))]
            s.c[i] = s.load(i)
        return s.c[i]
def parts(items, batch): return [items[k:k + batch] for k in range(0, len(items), batch)] if batch else [items]
def norms(ch, at):                                 # density on every site, norm, and the left environments at the bonds `at` (kept on the host)
    E = {((0, 0), (0, 0)): ch.xp.one()}; out = {}; n = np.zeros(ch.N); at = set(at); tr = lambda e: sum(float(x[0].trace()) for x in e.values())
    for i in range(ch.N):
        if i in at: out[i] = {q: ch.xp.host(x) for q, x in E.items()}
        n[i] = tr(ch.fwd(E, i, 'n')); E = ch.fwd(E, i)
    return n, tr(E), out
def pairs(ch, bonds, batch=0, first=None):
    """C[m,n] = <S_m^+ S_n> for every pair of bonds with max(m) < min(n); the other entries are nan. Returns C and the norm of the state.
    batch: number of start sites of the left bonds treated in one pass (0: all); first: only these bonds (indices) on the left, C is then filled for them alone."""
    N = ch.N; B = [tuple(sorted(b)) for b in bonds]; C = np.full((len(B),) * 2, np.nan); byst = {}; closed = {}
    for n, (a, b) in enumerate(B): byst.setdefault(a, []).append(n)
    use = sorted({B[n][0] for n in (range(len(B)) if first is None else first)}); P = parts(use, batch); _, norm, left = norms(ch, [p[0] for p in P]); sel = set(range(len(B)) if first is None else first)
    for part in P:
        start = {a: [n for n in byst[a] if n in sel] for a in part}; end = {}; E = {q: ch.xp.get(x) for q, x in left[part[0]].items()}; op, pair, idx = {}, {}, []
        for a in part:
            for n in start[a]: end.setdefault(B[n][1], []).append(n)
        for i in range(part[0], N):
            for n in byst.get(i, []) if idx else []:
                if n in closed: R = {q: ch.xp.get(x) for q, x in closed[n].items()}
                else:
                    R = ch.close(*B[n])
                    if len(P) > 1: closed[n] = {q: ch.xp.host(x) for q, x in R.items()}
                v = np.zeros(len(idx))
                for q, e in pair.items():
                    if q in R: v += ch.xp.dot(e, R[q])
                C[idx, n] = C[n, idx] = v
            done = {n: ch.fwd(op[B[n][0]], i, 'c', 1, 1, 0) for n in end.get(i, [])}
            op = {a: ch.fwd(e, i, None, 1, 1, 1) for a, e in op.items() if max(B[n][1] for n in start[a]) > i}
            if i in start: op[i] = ch.fwd(E, i, 'c', 0, 0, 1)
            pair = ch.fwd(pair, i, None, 2, 0, 0) if idx else {}
            if i < part[-1]: E = ch.fwd(E, i)
            if done:
                stack = [(len(idx), pair)] * bool(idx) + [(1, e) for e in done.values()]; dim = {q: tuple(e.shape[1:]) for _, X in stack for q, e in X.items()}
                pair = {q: ch.xp.cat([X[q] if q in X else ch.xp.zeros(m, *sh) for m, X in stack]) for q, sh in dim.items()}; idx += list(done)
    return C, norm
def one(ch, batch=0, rows=None):
    """rho_ij = <c+_i,up c_j,up> for a state of total spin 0: -(1/sqrt 2) <(c+_i d_j)_0> for i < j, half the density for i = j. rows: only these i (and the diagonal); batch: number of i in one pass."""
    N = ch.N; P = parts(list(range(N)) if rows is None else sorted(rows), batch); n, _, left = norms(ch, [p[0] for p in P]); rho = np.diag(n / 2)
    if rows is not None: rho[~np.eye(N, dtype=bool)] = np.nan
    for part in P:
        norm = {q: ch.xp.get(x) for q, x in left[part[0]].items()}; E, idx = {}, []
        for j in range(part[0], N):
            if idx:
                R = {}
                for (l, p, r), t in ch.T[j].items(): R[r, r] = ch.xp.eye(t.shape[1])
                R = ch.bwd(R, j, 'd', 1, 1, 0); rho[idx, j] = rho[j, idx] = -sum(ch.xp.dot(e, R[q]) for q, e in E.items() if q in R) / sqrt(2)
            old = ch.fwd(E, j, None, 1, 1, 1) if idx else {}
            if j in part:
                new = ch.fwd(norm, j, 'c', 0, 0, 1); dim = {q: tuple(x.shape[1:]) for d in (old, new) for q, x in d.items()}
                old = {q: ch.xp.cat([old[q] if q in old else ch.xp.zeros(len(idx), *sh), new[q] if q in new else ch.xp.zeros(1, *sh)]) if idx else new[q] for q, sh in dim.items()}; idx = idx + [j]
            E = old
            if j < part[-1]: norm = ch.fwd(norm, j)
    return rho
def amplitude(ch, bonds, charge=2):
    """<bra| S_m^+ |ket> for every bond, ch.B = bra with `charge` more particles than the ket ch.T, both of total spin 0. Also returns the norms of both states (1 for right-canonical states)."""
    N = ch.N; B = [tuple(sorted(b)) for b in bonds]; byst = {}; last = {}; v = np.zeros(len(B))
    for n, (a, b) in enumerate(B): byst.setdefault(a, []).append(n); last[a] = max(last.get(a, 0), b)
    R = {((ch.nel + charge, 0), (ch.nel, 0)): ch.xp.one()[0]}; Rs = {N: R}
    for i in range(N - 1, 0, -1): R = ch.bwd(R, i, None, charge, 0, 0); Rs[i] = {q: ch.xp.host(x) for q, x in R.items()}
    E = {((0, 0), (0, 0)): ch.xp.one()}; op = {}
    for i in range(N):
        for a, e in op.items():
            for n in byst[a]:
                if B[n][1] == i: P = ch.fwd(e, i, 'c', 1, 1, 0); v[n] = sum(float(ch.xp.dot(x, ch.xp.get(Rs[i + 1][q]))[0]) for q, x in P.items() if q in Rs[i + 1])
        op = {a: ch.fwd(e, i, None, 1, 1, 1) for a, e in op.items() if last[a] > i}
        if i in byst: op[i] = ch.fwd(E, i, 'c', 0, 0, 1)
        E = ch.fwd(E, i)
    return v
def local(ch, bonds):
    """<S_b^+ S_b> = <n_i n_j>/4 - <S_i.S_j> for every bond (i, j)."""
    B = [tuple(sorted(b)) for b in bonds]; byst = {}; v = np.zeros(len(B)); E = {((0, 0), (0, 0)): ch.xp.one()}; op = {}; tr = lambda e: sum(float(x[0].trace()) for q, x in e.items() if q[0] == q[1])
    for n, (a, b) in enumerate(B): byst.setdefault(a, []).append(n)
    for i in range(ch.N):
        for a, (en, es) in op.items():
            for n in byst[a]:
                if B[n][1] == i: v[n] = tr(ch.fwd(en, i, 'n')) / 4 + sqrt(3) * tr(ch.fwd(es, i, 's', 0, 2, 0))
        op = {a: (ch.fwd(en, i), ch.fwd(es, i, None, 0, 2, 2)) for a, (en, es) in op.items() if max(B[n][1] for n in byst[a]) > i}
        if i in byst: op[i] = (ch.fwd(E, i, 'n'), ch.fwd(E, i, 's', 0, 0, 2))
        E = ch.fwd(E, i)
    return v
