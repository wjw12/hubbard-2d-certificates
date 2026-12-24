#!/usr/bin/env python3
"""Checker for energy bounds of the Hubbard model on the periodic 4x4 lattice (t=1, U=8, n up + n down).

    python check.py cert/certificate.json [--log blocks.jsonl] [--only 0,5,...] [--quick] [--cpu]

--quick: dimension count, the four smallest blocks, exact Rayleigh quotient and residual; prints no claim of proof.
--log: records finished blocks and lets an interrupted run continue; a run that takes blocks from it never prints PROVED.
Exit status: 0 only if all 32 blocks passed in this run; 1 refused or failed; 2 blocks not run; 3 blocks taken from a log.

It rebuilds everything from the Hamiltonian; the certificate holds only a few rational numbers, the name of the
ground-state block and one integer trial vector. proof.md explains each step; [L1]..[L6] refer to its lemmas.
All matrix-vector products that enter a bound are exact: they are integers held in float64, with every partial
sum below 2^53 (tested). The other floating-point steps are explicit loops with the rounding bounds given below;
no library linear algebra (BLAS, LAPACK) enters a bound, only guesses that are checked afterwards.
"""
import argparse, hashlib, json, math, os, sys, time
from fractions import Fraction as Fr
from itertools import combinations, permutations

import numba as nb
import numpy as np

if sys.flags.optimize or not __debug__:
    sys.exit("check.py refuses to run with python -O")


class Rejected(Exception):
    """a test that protects the result has failed"""


def require(ok, what):
    """every safety test goes through this function; there are no assert statements"""
    if not ok:
        raise Rejected(what)


N, u = 16, 2.0 ** -53
gam = lambda k: k * u / (1 - k * u)                 # standard rounding constant
def say(*a):  # text from an input file cannot start a new line or move the cursor
    print(*("".join(c if " " <= c <= "~" else f"\\x{ord(c):02x}" for c in str(x)) for x in a), flush=True)


# ------------------------------------------------------------------ one spin species on the 4-cube = 4x4 torus
def sgn_below(s, lo, hi):
    """(-1)^(number of occupied sites strictly between lo and hi)"""
    return 1 - 2 * (np.bitwise_count(s & (((1 << hi) - 1) & ~((1 << (lo + 1)) - 1))).astype(np.int64) & 1)


LEVEL = [2 * k.bit_count() - 4 for k in range(N)]    # one-particle hopping energies on the 4-cube


def check_lattice():
    gray = [0, 1, 3, 2]
    site = lambda x, y: gray[x % 4] | gray[y % 4] << 2
    torus = {frozenset((site(x, y), site(x + a, y + b))) for x in range(4) for y in range(4) for a, b in ((1, 0), (0, 1))}
    cube = {frozenset((i, i ^ 1 << b)) for i in range(N) for b in range(4)}
    require(torus == cube and len(cube) == 32, "the torus is the 4-cube")
    w = [[(-1) ** (k & x).bit_count() for x in range(N)] for k in range(N)]
    for k in range(N):                               # w_k: hopping energy LEVEL[k], an even integer; orthogonal
        require(all(-sum(w[k][x ^ 1 << b] for b in range(4)) == LEVEL[k] * w[k][x] for x in range(N)) and LEVEL[k] % 2 == 0, "one-particle levels")
        require(all(sum(p * q for p, q in zip(w[k], w[l])) == 0 for l in range(k)), "one-particle functions orthogonal")


@nb.njit(cache=True)
def _apply_K(ptr, to, sg, v):
    y = np.zeros_like(v)
    for i in range(len(v)):
        for k in range(ptr[i], ptr[i + 1]):
            for j in range(v.shape[1]):
                y[i, j] -= sg[k] * v[to[k], j]
    return y


class Species:
    def __init__(s, n):
        s.n, s.conf = n, np.array(sorted(sum(1 << i for i in c) for c in combinations(range(N), n)), np.int64)
        s.C = len(s.conf)
        s.index = np.full(1 << N, -1, np.int64)
        s.index[s.conf] = np.arange(s.C)
        fr, to, sg = [], [], []
        for b in range(4):
            for i in range(N):
                j = i ^ 1 << b                       # c+_j c_i
                k = np.flatnonzero((s.conf >> i & 1) & ~(s.conf >> j) & 1)
                fr.append(k), to.append(s.index[s.conf[k] ^ 1 << i ^ 1 << j]), sg.append(sgn_below(s.conf[k], min(i, j), max(i, j)))
        fr, to, sg = map(np.concatenate, (fr, to, sg))
        o = np.lexsort((to, fr))
        s.ptr, s.to, s.sg = np.concatenate([[0], np.cumsum(np.bincount(fr, minlength=s.C))]), to[o].astype(np.int32), sg[o].astype(np.int8)
        require((s.sg == s.sg[np.lexsort((fr[o], to[o]))]).all(), "hopping matrix symmetric")

    def K(s, v):
        """K v for integer columns v[state, column]; K = -sum c+_i c_j"""
        return _apply_K(s.ptr, s.to, s.sg, v)

    def act(s, p):
        """site permutation p on configurations: p|c> = sign |image>"""
        out, inv = np.zeros_like(s.conf), np.zeros(s.C, np.int64)
        for i in range(N):
            on = s.conf >> i & 1
            inv += on * np.bitwise_count(out >> (p[i] + 1)).astype(np.int64)
            out |= on << p[i]
        return s.index[out].astype(np.int32), (1 - 2 * (inv & 1)).astype(np.int8)


# ------------------------------------------------------------------ symmetry blocks [L1]
def bitperm(sigma, b=0):
    """site map x -> sigma(x) xor b, bit i of x moves to position sigma[i]"""
    return tuple(sum((x >> i & 1) << sigma[i] for i in range(4)) ^ b for x in range(N))


def transposition(i, j):
    s = list(range(4))
    s[i], s[j] = j, i
    return tuple(s)


def blocks():
    """(name, [(site permutation, swap spins?, sign)]) : 32 blocks that together meet every eigenspace"""
    out = []
    t, e, dbl = transposition, tuple(range(4)), lambda a, b: tuple(a[i] for i in b)
    for k in range(5):
        flips = [(bitperm(e, 1 << i), 0, -1 if i < k else 1) for i in range(4)]
        if k in (0, 4):
            v1, v2 = (1, 0, 3, 2), (2, 3, 0, 1)
            subs = [("D4+", [(v1, 1), (v2, 1), (t(0, 1), 1)]), ("D4a", [(v1, 1), (v2, -1), (t(0, 1), 1)]),
                    ("D4b", [(v1, 1), (v2, -1), (t(0, 1), -1)]), ("S4-", [(t(0, 1), -1), (t(1, 2), -1), (t(2, 3), -1)])]
        elif k in (1, 3):
            a, b, c = (1, 2, 3) if k == 1 else (0, 1, 2)
            subs = [("S2+", [(t(a, b), 1)]), ("S3-", [(t(a, b), -1), (t(b, c), -1)])]
        else:
            subs = [(f"{'+-'[x < 0]}{'+-'[y < 0]}", [(t(0, 1), x), (t(2, 3), y)]) for x in (1, -1) for y in (1, -1)]
        for name, g in subs:
            for f in (1, -1):
                out.append((f"k{k}:{name}:{'+-'[f < 0]}", flips + [(bitperm(s), 0, c) for s, c in g] + [(tuple(range(N)), 1, f)]))
    return out


def closure(gens):
    e = (tuple(range(N)), 0)
    have, todo = {e: 1}, [e]
    while todo:
        g = todo.pop()
        for p, w, c in gens:
            k = tuple(p[i] for i in g[0]), g[1] ^ w
            if k not in have:
                have[k] = have[g] * c
                todo.append(k)
            require(have[k] == have[g] * c, "the signs are a representation")
    return have


def irrep_groups():
    """extra characters used only for the dimension count: (coefficients of the irreducible multiplicities)"""
    t, e = transposition, tuple(range(4))
    for k in range(5):
        flips = [(bitperm(e, 1 << i), 0, -1 if i < k else 1) for i in range(4)]
        if k in (0, 4):
            yield k, flips + [(bitperm(t(i, i + 1)), 0, 1) for i in range(3)]
        elif k in (1, 3):
            a, b, c = (1, 2, 3) if k == 1 else (0, 1, 2)
            yield k, flips + [(bitperm(t(a, b)), 0, 1), (bitperm(t(b, c)), 0, 1)]


def dimension(sp, G):
    """trace of the projector onto the block, in integers"""
    tot = 0
    for (p, w), c in G.items():
        a, s = sp.act(p)
        s = s.astype(np.int64)
        tot += c * (int((s * s[a])[a[a] == np.arange(sp.C)].sum()) if w else int(s[a == np.arange(sp.C)].sum()) ** 2)
    require(tot % len(G) == 0, "integer dimension")
    return tot // len(G)


def check_completeness(sp):
    dim = {name: dimension(sp, closure(g)) for name, g in blocks()}
    tot = 0
    for f in (1, -1):
        c, x = "+-"[f < 0], {k: dimension(sp, closure(g + [(tuple(range(N)), 1, f)])) for k, g in irrep_groups()}
        for k in (0, 4):
            q = lambda s: dim[f"k{k}:{s}:{c}"]
            tot += x[k] + 2 * (q("D4+") - x[k]) + 3 * q("D4a") + 3 * q("D4b") + q("S4-")
        for k in (1, 3):
            tot += 4 * x[k] + 8 * (dim[f"k{k}:S2+:{c}"] - x[k]) + 4 * dim[f"k{k}:S3-:{c}"]
        tot += 6 * sum(dim[f"k2:{s}:{c}"] for s in ("++", "+-", "-+", "--"))
    require(tot == sp.C ** 2, "the dimensions of all symmetry sectors add up")
    return dim


@nb.njit(cache=True)
def _reps(img, sg, sw, chi, C):
    G, ru, rd, om = len(sw), [0][:0], [0][:0], [0][:0]
    for a in range(C):
        for b in range(C):
            key, st, ok = a * C + b, 0, True
            for g in range(G):
                x, y = img[a, g], img[b, g]
                k = np.int64(y) * C + x if sw[g] else np.int64(x) * C + y
                if k < key:
                    ok = False
                    break
                if k == key:
                    st += 1
                    if chi[g] * sg[a, g] * sg[b, g] < 0:
                        st = -1 << 30                # the state is projected to zero
            if ok and st > 0:
                ru.append(a)
                rd.append(b)
                om.append(G // st)
    return np.array(ru, np.int32), np.array(rd, np.int32), np.array(om, np.int64)


@nb.njit(cache=True)
def _table(img, sg, sw, chi, C, ru, rd):
    tab = np.zeros(C * C, np.int32)
    for r in range(len(ru)):
        for g in range(len(sw)):
            x, y = img[ru[r], g], img[rd[r], g]
            k = np.int64(y) * C + x if sw[g] else np.int64(x) * C + y
            v = np.int32(chi[g] * sg[ru[r], g] * sg[rd[r], g] * (r + 1))
            if tab[k] != 0 and tab[k] != v:
                return tab[:0]                       # inconsistent signs; refused by the caller
            tab[k] = v
    return tab


@nb.njit(cache=True)
def _csr(ru, rd, tab, C, hp, ht, hs, r0, r1, c0, c1):
    """hopping part of H, rows r0..r1, columns c0..c1; entry = column*2 + (1 if the element is -1 else 0)"""
    ptr, col = np.zeros(r1 - r0 + 1, np.int32), np.empty(0, np.uint32)
    for fill in (False, True):
        if fill:
            col = np.empty(ptr[-1], np.uint32)
        n = 0
        for r in range(r0, r1):
            a, b = ru[r], rd[r]
            for spin in range(2):
                for h in range(hp[b if spin else a], hp[(b if spin else a) + 1]):
                    v = tab[np.int64(a) * C + ht[h] if spin else np.int64(ht[h]) * C + b]
                    c = abs(v) - 1
                    if v != 0 and c0 <= c < c1:
                        if fill:
                            col[n] = 2 * (c - c0) + (1 if hs[h] * v > 0 else 0)
                        n += 1
            if not fill:
                ptr[r - r0 + 1] = n
    return ptr, col


# ------------------------------------------------------------------ dense-times-sparse kernels, GPU or CPU
SRC = """
template<class T> __global__ void mulT(int n,int m,const int*ptr,const unsigned*col,int hd,const T*dg,T f,const T*x,T*y){
  long i=blockIdx.x; int c=threadIdx.x+blockDim.x*blockIdx.y; if(c>=m) return;   // y += f*(dg*x + M x)
  T s=0; for(int k=ptr[i];k<ptr[i+1];k++){ unsigned q=col[k]; T v=x[(long)(q>>1)*m+c]; s+=(q&1)?-v:v; }
  T r=y[i*m+c]+f*s; if(hd) r+=dg[i]*x[i*m+c]; y[i*m+c]=r; }
template<class T> __global__ void stepT(int n,int m,const T*di,T a,T b,const T*r,T*d,T*x){
  long i=blockIdx.x; int c=threadIdx.x+blockDim.x*blockIdx.y; if(c>=m) return;
  T v=a*d[i*m+c]+b*di[i]*r[i*m+c]; d[i*m+c]=v; x[i*m+c]+=v; }
extern "C" __global__ void norms(int n,int m,int h,const double*om,const double*R,double*out){
  long b=blockIdx.x; int c=threadIdx.x+blockDim.x*blockIdx.y; if(c>=m) return;      // sum of om*R^2 over h rows
  double s=0; for(long i=b*h;i<(b+1)*h && i<n;i++) s+=om[i]*R[i*m+c]*R[i*m+c]; out[b*m+c]=s; }
extern "C" __global__ void inner(int n,int p,int m,int h,const double*om,const int*F,const double*W,double*out){
  long g=blockIdx.x,b=g/p; int o=g%p,c=threadIdx.x+blockDim.x*blockIdx.y; if(c>=m) return;   // sum of F*om*W over h rows
  double s=0; for(long i=b*h;i<(b+1)*h && i<n;i++) s+=F[i*p+o]*om[i]*W[i*m+c]; out[(b*p+o)*m+c]=s; }
extern "C" __global__ void slat(int n,int p,const int*op,const int*ku,const int*kd,const int*sg,int w,const int*Dt,const int*ru,const int*rd,int*F){
  long i=blockIdx.x; int c=threadIdx.x+blockDim.x*blockIdx.y; if(c>=p) return;
  const int*A=Dt+(long)ru[i]*w,*B=Dt+(long)rd[i]*w; int s=0;
  for(int k=op[c];k<op[c+1];k++) s+=sg[k]*A[ku[k]]*B[kd[k]]; F[i*p+c]=s; }
"""


@nb.njit(parallel=True, cache=True)
def _mul(n, m, ptr, col, hd, dg, f, x, y):
    for i in nb.prange(n):
        s = np.zeros(m, x.dtype)
        for k in range(ptr[i], ptr[i + 1]):
            c = col[k] >> 1
            if col[k] & 1:
                for j in range(m):
                    s[j] -= x[c, j]
            else:
                for j in range(m):
                    s[j] += x[c, j]
        for j in range(m):
            y[i, j] += f * s[j]
        if hd:
            for j in range(m):
                y[i, j] += dg[i] * x[i, j]


@nb.njit(parallel=True, cache=True)
def _step(n, m, di, a, b, r, d, x):
    for i in nb.prange(n):
        for j in range(m):
            d[i, j] = a * d[i, j] + b * di[i] * r[i, j]
            x[i, j] += d[i, j]


@nb.njit(parallel=True, cache=True)
def _slat(n, p, op, ku, kd, sg, w, Dt, ru, rd, F):
    for i in nb.prange(n):
        for c in range(p):
            s = 0
            for k in range(op[c], op[c + 1]):
                s += sg[k] * Dt[ru[i], ku[k]] * Dt[rd[i], kd[k]]
            F[i, c] = s


@nb.njit(cache=True)
def _norms(n, m, om, R, out):
    for i in range(n):
        for c in range(m):
            out[0, c] += om[i] * R[i, c] * R[i, c]


@nb.njit(parallel=True, cache=True)
def _inner(n, p, m, om, F, W, out):
    for o in nb.prange(p):
        for i in range(n):
            f = F[i, o] * om[i]
            for c in range(m):
                out[o, c] += f * W[i, c]


@nb.njit(cache=True)
def _gram(D):
    G = np.zeros((D.shape[1], D.shape[1]), np.int64)
    for x in range(len(D)):
        for i in range(D.shape[1]):
            for j in range(D.shape[1]):
                G[i, j] += D[x, i] * D[x, j]
    return G


class Device:
    def __init__(s, cpu):
        s.cpu = cpu
        if cpu:
            s.xp = np
            return
        import cupy as cp
        s.xp = cp
        mod = cp.RawModule(code=SRC, name_expressions=["mulT<float>", "mulT<double>", "stepT<float>"])
        s.fm = {np.dtype(np.float32): mod.get_function("mulT<float>"), np.dtype(np.float64): mod.get_function("mulT<double>")}
        s.fs, s.fl, s.fn, s.fi = mod.get_function("stepT<float>"), *(mod.get_function(k) for k in ("slat", "norms", "inner"))

    def grid(s, n, m):
        b = min(m, 128)
        return (n, -(-m // b)), (b,)

    def mul(s, M, x, y, f=1.0, dg=None):
        """y += f * M x + dg * x"""
        n, m, T = len(M[0]) - 1, x.shape[1], x.dtype.type
        require(y.shape == (n, m) and y.dtype == x.dtype and (dg is None or dg.dtype == x.dtype), "matching arrays")
        require(x.flags.c_contiguous and y.flags.c_contiguous, "contiguous arrays")
        if n == 0:
            return
        if s.cpu:
            _mul(n, m, M[0], M[1], dg is not None, x[:0, 0] if dg is None else dg, T(f), x, y)
        else:
            s.fm[x.dtype](*s.grid(n, m), (np.int32(n), np.int32(m), M[0], M[1], np.int32(dg is not None), M[0] if dg is None else dg, T(f), x, y))

    def step(s, di, a, b, r, d, x):
        n, m = r.shape
        if n == 0:
            return
        if s.cpu:
            _step(n, m, di, np.float32(a), np.float32(b), r, d, x)
        else:
            s.fs(*s.grid(n, m), (np.int32(n), np.int32(m), di, np.float32(a), np.float32(b), r, d, x))

    def norms(s, om, R):
        """partial sums of om_i R_ij^2, explicit loops"""
        (n, m), h = R.shape, 1 << 12
        if s.cpu:
            out = np.zeros((1, m))
            _norms(n, m, om, R, out)
            return out
        out = s.xp.zeros((-(-n // h), m))
        if n:
            s.fn(*s.grid(len(out), m), (np.int32(n), np.int32(m), np.int32(h), om, R, out))
        return out.get()

    def inner(s, om, F, W):
        """sum_i F_io om_i W_ic by explicit loops"""
        (n, p), m, h = F.shape, W.shape[1], 1 << 15
        if s.cpu:
            out = np.zeros((p, m))
            _inner(n, p, m, om, F, W, out)
            return out
        k = -(-n // h)
        out = s.xp.zeros((k * p, m))
        s.fi(*s.grid(k * p, m), (np.int32(n), np.int32(p), np.int32(m), np.int32(h), om, F, W, out))
        return out.get().reshape(k, p, m).sum(0)

    def slater(s, op, ku, kd, sg, Dt, ru, rd):
        n, p, F = len(ru), len(op) - 1, s.xp.empty((len(ru), len(op) - 1), np.int32)
        if s.cpu:
            _slat(n, p, op, ku, kd, sg, Dt.shape[1], Dt, ru, rd, F)
        else:
            s.fl(*s.grid(n, p), (np.int32(n), np.int32(p), op, ku, kd, sg, np.int32(Dt.shape[1]), Dt, ru, rd, F))
        return F


# ------------------------------------------------------------------ approximate solves; nothing here is trusted
class Solver:
    """A = f*M + diag(dg) with integer f, dg. Returns integer X with A X close to 2^q * B0 (B0 = f*rhs)."""

    def __init__(s, dev, M, f, dg):
        s.dev, s.M, s.f, s.dg, xp = dev, M, f, dg, dev.xp
        s.dg64 = xp.asarray(dg, np.float64)
        s.di = (1 / s.dg64).astype(np.float32)
        s.mdg = -s.dg64.astype(np.float32)

    def interval(s, om, steps=40):
        """rough extreme eigenvalues of diag^-1 A from a few Lanczos steps"""
        xp, n = s.dev.xp, len(s.dg)
        if n == 0:
            s.lo, s.hi = 0.5, 1.5
            return s.lo, s.hi
        w = xp.asarray(om, np.float64) * s.dg64
        ip = lambda a, b: float((w * a[:, 0].astype(np.float64) * b[:, 0]).sum())
        x = xp.asarray(np.random.default_rng(1).standard_normal((n, 1)).astype(np.float32))
        x /= np.float32(ip(x, x) ** 0.5)
        al, be, xo = [], [], xp.zeros_like(x)
        for _ in range(min(steps, n)):
            y = xp.zeros_like(x)
            s.dev.mul(s.M, x, y, s.f)
            y = y * s.di[:, None] + x
            a = ip(x, y)
            y -= np.float32(a) * x + (np.float32(be[-1]) * xo if be else 0)
            b = ip(y, y) ** 0.5
            al.append(a), be.append(b)
            if b < 1e-6:
                break
            xo, x = x, y / np.float32(b)
        ev = np.linalg.eigvalsh(np.diag(al) + np.diag(be[:-1], 1) + np.diag(be[:-1], -1))
        s.lo, s.hi = 0.92 * ev[0], 1.02 * ev[-1]
        require(s.lo > 0, "solver: positive spectrum")
        return s.lo, s.hi

    def cheb(s, r, tol):
        """float32 Chebyshev iteration for diag^-1 A x = diag^-1 r; r is overwritten"""
        xp, th, de = s.dev.xp, (s.hi + s.lo) / 2, (s.hi - s.lo) / 2
        x, d, rho, s1 = xp.zeros_like(r), xp.zeros_like(r), de / th, th / de
        rate = s1 - (s1 * s1 - 1) ** 0.5
        k = max(2, int(np.ceil(np.log(2 / tol) / -np.log(rate))))
        s.dev.step(s.di, 0, 1 / th, r, d, x)
        for _ in range(k - 1):
            s.dev.mul(s.M, d, r, -s.f, s.mdg)
            rn = 1 / (2 * s1 - rho)
            s.dev.step(s.di, rn * rho, 2 * rn / de, r, d, x)
            rho = rn
        return x, k

    def solve(s, rhs, q, tol=1e-7):
        """rhs(): fresh float64 array holding the exact right-hand side times 2^q. Returns X, R = rhs - A X (exact)."""
        xp, its = s.dev.xp, 0
        R = rhs()
        X = xp.zeros_like(R)
        for t in (tol ** 0.5, tol ** 0.5):
            x, k = s.cheb((R * 2.0 ** -q).astype(np.float32), t)
            its += k
            for a in range(0, len(X), 1 << 17):
                X[a:a + (1 << 17)] += xp.rint(x[a:a + (1 << 17)].astype(np.float64) * 2.0 ** q)
            del x
            R = rhs()
            s.dev.mul(s.M, X, R, -s.f, -s.dg64)
        big = float(abs(X).max()) * (s.f * 56 + float(s.dg64.max())) + float(abs(R).max()) if len(X) else 0
        require(big < 2.0 ** 52, "every partial sum is an exact integer")
        s.its = its
        return X, R


def colnorm2(dev, om, R):
    """upper bounds for sum_i om_i R_ij^2 (sums of fewer than 2^27 non-negative terms, any order)"""
    return dev.norms(om, R).sum(0) * (1 + 1e-6)


@nb.njit(cache=True, fastmath={"reassoc", "contract"})
def _cholesky(A):
    """in-place Cholesky factorization by inner products (sums may be reordered or fused); False if a pivot is not positive"""
    n, B = len(A), 8
    for i0 in range(0, n, B):
        i1 = min(n, i0 + B)
        for j in range(i1):
            for i in range(max(i0, j), i1):
                t = 0.0
                for k in range(j):
                    t += A[i, k] * A[j, k]
                t = A[i, j] - t
                if i > j:
                    A[i, j] = t / A[j, j]
                elif t > 0:
                    A[j, j] = np.sqrt(t)
                else:
                    return False
    return True


def lower_eig(G, err, tau):
    """[L5] a rigorous lower bound for the smallest eigenvalue of the exact symmetric matrix G*, |G*-G|_inf-norm <= err."""
    n = len(G)
    A = G.copy()
    A[np.diag_indices(n)] -= tau
    if not _cholesky(A):
        return -np.inf
    f2 = sum(float((np.tril(A[a:a + 512], a) ** 2).sum()) for a in range(0, n, 512))      # squared Frobenius norm of L
    require(np.isfinite(f2), "finite factor")
    return tau - 1.01 * (gam(n + 4) * (f2 + n * tau) + err)


# ------------------------------------------------------------------ low-kinetic-energy Slater determinants [L3]
def low_slater(sp, Kcut):
    """integer amplitudes Dt[config, k-set] = det[(-1)^(k.x)] for all k-sets that occur in a pair with K <= Kcut"""
    ek = np.array(LEVEL)
    eset = np.array([sum(ek[i] for i in range(N) if c >> i & 1) for c in sp.conf])
    require(type(Kcut) is int and Kcut % 2 == 0 and Kcut >= 2 * eset.min(), "the cut is an even integer not below the lowest level")
    use = np.flatnonzero(eset + eset.min() <= Kcut)
    masks = np.arange(1 << N)
    after = [1 - 2 * (np.bitwise_count(masks >> (x + 1)).astype(np.int64) & 1) for x in range(N)]
    has = [np.flatnonzero(masks >> x & 1) for x in range(N)]
    cache = {(): (masks == 0).astype(np.int64)}

    def wedge(ks):
        if ks not in cache:
            old, new = wedge(ks[:-1]), np.zeros(1 << N, np.int64)
            for x in range(N):
                m = has[x]
                new[m] += after[x][m] * (1 - 2 * (bin(x & ks[-1]).count("1") & 1)) * old[m ^ 1 << x]
            if len(ks) == sp.n:
                return new
            cache[ks] = new
        return cache[ks]

    Dt = np.stack([wedge(tuple(i for i in range(N) if sp.conf[c] >> i & 1))[sp.conf] for c in use], 1)
    require((sp.K(Dt) == Dt * eset[use]).all(), "Slater determinants are exact eigenvectors of K")
    require((_gram(Dt) == N ** sp.n * np.eye(len(use), dtype=np.int64)).all(), "Slater determinants are orthogonal")
    return use, eset, Dt


def momentum_rule(sp, sig, fl, use, pos):
    """images and signs of the k-sets under x -> sig(x) xor fl"""
    im, s = sp.act(bitperm(sig))                     # bit permutations act on momenta k as on sites x
    s = s.astype(np.int64)
    for k in range(N):                               # flips multiply w_k by (-1)^(k.b)
        if bin(k & fl).count("1") & 1:
            s = s * (1 - 2 * (sp.conf[im] >> k & 1))
    require((pos[im[use]] >= 0).all(), "the low set is invariant")
    return pos[im[use]], s[use]


@nb.njit(cache=True)
def _same(D, xi, xs, g, h):
    for i in range(D.shape[0]):
        for j in range(D.shape[1]):
            if D[xi[i], g[j]] * h[j] != xs[i] * D[i, j]:
                return False
    return True


def check_momentum_rule(sp, sigmas, low):
    use, _, Dt = low
    pos, D = np.full(sp.C, -1), Dt.astype(np.int32)
    pos[use] = np.arange(len(use))
    for p, (sig, fl) in sigmas.items():
        (g, h), (xi, xs) = momentum_rule(sp, sig, fl, use, pos), sp.act(p)
        require(_same(D, xi, xs, g, h), "transformation rule of the Slater determinants")


def low_orbits(sp, G, sigmas, low, Kcut):
    """projections of the low pairs onto the block: lists of (k-set up, k-set down, sign) per orbit"""
    use, eset, Dt = low
    pos = np.full(sp.C, -1)
    pos[use] = np.arange(len(use))
    a, b = np.nonzero(eset[use][:, None] + eset[use][None, :] <= Kcut)
    pid = np.full((len(use), len(use)), -1)
    pid[a, b] = np.arange(len(a))
    n = len(a)
    img, sg = np.empty((len(G), n), np.int64), np.empty((len(G), n), np.int64)
    for i, ((p, w), c) in enumerate(G.items()):
        sig, fl = sigmas[p]
        g, h = momentum_rule(sp, sig, fl, use, pos)
        x, y = (g[b], g[a]) if w else (g[a], g[b])
        img[i], sg[i] = pid[x, y], c * h[a] * h[b]
    require((img >= 0).all(), "the low pairs are invariant")
    op, ku, kd, s, size = [0], [], [], [], []
    seen = np.zeros(n, bool)
    for r in range(n):
        if seen[r]:
            continue
        seen[img[:, r]] = True
        if (sg[img[:, r] == r, r] < 0).any():
            continue                                 # projected to zero
        m, first = np.unique(img[:, r], return_index=True)
        ku += list(a[m]); kd += list(b[m]); s += list(sg[first, r]); op.append(len(ku)); size.append(len(m))
    return [np.array(v, np.int32) for v in (op, ku, kd, s)], np.array(size), n


# ------------------------------------------------------------------ one symmetry block
class Block:
    def __init__(s, sp, gens, U):
        s.sp, s.U, s.G = sp, U, closure(gens)
        act = {p: sp.act(p) for p in {p for p, _ in s.G}}
        img, sg = np.stack([act[p][0] for p, _ in s.G], 1), np.stack([act[p][1] for p, _ in s.G], 1)
        sw, chi = np.array([w for _, w in s.G]), np.array(list(s.G.values()))
        ru, rd, om = _reps(img, sg, sw, chi, sp.C)
        D = np.bitwise_count(sp.conf[ru] & sp.conf[rd]).astype(np.int64)
        o = np.argsort(D > 0, kind="stable")
        s.ru, s.rd, s.om, s.D = ru[o], rd[o], om[o], D[o]
        s.n, s.n0 = len(o), int((D == 0).sum())
        s.tab = _table(img, sg, sw, chi, sp.C, s.ru, s.rd)
        require(len(s.tab) == sp.C ** 2, "orbit signs consistent")

    def csr(s, r0, r1, c0, c1):
        return _csr(s.ru, s.rd, s.tab, s.sp.C, s.sp.ptr, s.sp.to, s.sp.sg, r0, r1, c0, c1)

    def parts(s, xp):
        """H11, H10, H01, H00; index 0: no doubly occupied site, index 1: at least one"""
        a, b = (0, s.n0), (s.n0, s.n)
        return [[xp.asarray(v) for v in s.csr(*r, *c)] for r, c in ((b, b), (b, a), (a, b), (a, a))]


def step1(B, dev, low, sigmas, e1, Kcut, M11, batch, log):
    """[L3] H >= e1 on the part of the block with at least one doubly occupied site"""
    xp, sp, n0 = dev.xp, B.sp, B.n0
    gap = B.U + Kcut + 2 - e1                        # H - e1 >= gap on D>=1 orthogonal to the low states
    require(gap > 0 and type(Kcut) is int and Kcut % 2 == 0, "gap above the cut; hopping levels are even integers")
    (op, ku, kd, sg), size, nlow = low_orbits(sp, B.G, sigmas, low, Kcut)
    p, om = len(op) - 1, xp.asarray(B.om[n0:], np.float64)
    log["low_states"], log["low_block"] = nlow, p
    if p == 0:
        return
    F = dev.slater(*(xp.asarray(v) for v in (op, ku, kd, sg)), xp.asarray(low[2].astype(np.int32)), xp.asarray(B.ru[n0:]), xp.asarray(B.rd[n0:]))
    require(int(size.max()) * int(np.abs(low[2]).max()) ** 2 < 2 ** 31, "32-bit amplitudes")
    f, q = e1.denominator, 40
    sol = Solver(dev, M11, f, f * B.U * B.D[n0:] - e1.numerator)
    log["cheb1"] = sol.interval(B.om[n0:])
    h = np.rint(np.log2(size) / 2).astype(int)       # columns F = orbit sum * 2^(-4n-h), norm about 1
    scale = xp.asarray(f * 2.0 ** (q - 4 * sp.n - h))
    require((f * 2.0 ** (q - 4 * sp.n - h) >= 1).all(), "integer right-hand sides")
    P, w2, r2 = np.empty((p, p)), 0.0, 0.0
    for a in range(0, p, batch):
        rhs = lambda: F[:, a:a + batch] * scale[a:a + batch]
        W, R = sol.solve(rhs, q)
        r2 += colnorm2(dev, om, R).sum() * (f * 2.0 ** q) ** -2
        w2 += colnorm2(dev, om, W).sum() * 2.0 ** (-2 * q)
        P[:, a:a + batch] = dev.inner(om, F, W)
        del W, R
    P *= (2.0 ** (-4 * sp.n - h))[:, None] * 2.0 ** -q
    f2 = p * 1.0 * (1 + 1e-6) * max(size * 4.0 ** -h)             # |F|^2 <= sum of orbit norms
    G = (P + P.T) / 2
    err = gam(len(om) + 200) * (w2 * f2) ** 0.5                   # rounding of the inner products, Frobenius norm
    lam = np.linalg.eigvalsh(G)[0]
    low_b = lower_eig(G, err, 0.5 * lam) if lam > 0 else -np.inf
    needed = (w2 * r2) ** 0.5 + r2 / float(gap)
    log["step1"] = dict(min_eig=float(lam), certified=float(low_b), needed=float(needed))
    require(low_b > needed * (1 + 1e-9), "lower bound for D >= 1")


def schur(B, dev, z, e1, Ms, batch, log):
    """[L4] rows/columns with D=0: scaled matrix G and bound delta with Schur complement >= G - delta"""
    xp, n0 = dev.xp, B.n0
    f, zn, q = z.denominator, z.numerator, 34
    mu = float(e1 - z)
    require(mu > 0, "threshold below e1")
    om0, om1 = B.om[:n0], xp.asarray(B.om[n0:], np.float64)
    M11, M10, M01, M00 = Ms
    sol = Solver(dev, M11, f, f * B.U * B.D[n0:] - zn)
    log["cheb2"], T, r2 = sol.interval(B.om[n0:]), np.empty((n0, n0)), 0.0
    t = time.time()
    for a in range(0, n0, batch):
        m = min(batch, n0 - a)
        I = xp.zeros((n0, m))
        I[xp.arange(a, a + m), xp.arange(m)] = 1

        def rhs():
            y = xp.zeros((B.n - n0, m))
            dev.mul(M10, I, y, f * 2.0 ** q)
            return y

        X, R = sol.solve(rhs, q)
        r2 += float((colnorm2(dev, om1, R) / om0[a:a + m]).sum()) * (1 + 1e-9) * (f * 2.0 ** q) ** -2
        Y = I * (-zn * 2.0 ** q)
        dev.mul(M00, I, Y, f * 2.0 ** q)
        dev.mul(M01, X, Y, -f)
        T[:, a:a + m] = Y if xp is np else Y.get()
        del X, R, Y
        if a // batch % 20 == 0:
            say(f"    columns {a + m}/{n0}  {time.time() - t:.0f} s  |R|^2 so far {r2:.2e}")
    log["its"], log["solve_s"] = sol.its, round(time.time() - t, 1)
    require(np.abs(T).max() < 2.0 ** 52, "exact Schur matrix")
    T *= om0[:, None]
    s = 1 / np.sqrt(2 * f * 2.0 ** q * om0)
    log["asym"] = float(max((np.abs(T[a] - T[:, a]) * s[a] * s).max() for a in range(n0)))
    G = T + T.T
    # roundings per entry: 1 product T*om, 2 in each of the two factors s, 1 sum, 2 products = 8; 12 also covers the row sum
    err = 12 * u * max(((np.abs(T[a]) + np.abs(T[:, a])) * s[a] * s).sum() for a in range(n0))
    del T
    G *= s[:, None]
    G *= s
    delta = 24 * r2 ** 0.5 / mu * (1 + 1e-9)         # |B| <= |K| <= 24, |A^-1| <= 1/mu
    log["delta"], log["R"] = float(delta), r2 ** 0.5
    return G, err, delta


def run_block(B, dev, low, sigmas, par, z, negatives, batch, log):
    """number of eigenvalues of H below z in this block is at most `negatives` (0 or 1)"""
    say(f"  {B.n} states, {B.n0} without double occupancy")
    t, Ms = time.time(), B.parts(dev.xp)
    B.tab = None
    log["n"], log["n0"], log["nnz"] = B.n, B.n0, int(Ms[0][0][-1])
    step1(B, dev, low, sigmas, par["e1"], par["Kcut"], Ms[0], batch, log)
    log["step1_s"] = round(time.time() - t, 1)
    say("  step 1:", log.get("step1"))
    G, err, delta = schur(B, dev, z, par["e1"], Ms, batch, log)
    if negatives:                                    # [L5] a positive rank-one term removes at most one negative eigenvalue
        w, V = np.linalg.eigh(G)
        log["schur_low"] = [float(x) for x in w[:3]]
        P = (V[:, 0] * (2 * abs(w[0]) + 1))[:, None] * V[:, 0]
        G, err = G + P, err + 4 * u * (np.abs(G) + 2 * np.abs(P)).sum(1).max()
        del P, V
    for tau in par["tau"]:
        lam = lower_eig(G, err, tau)
        if lam > delta:
            break
    log["schur_bound"], log["z"], log["negatives"] = float(lam), str(z), negatives
    log["pass"] = bool(lam > delta)
    say(f"  certified: Schur complement >= {lam:.5f}, needed > {delta:.2e} ->", "PASS" if log["pass"] else "FAIL")
    return log["pass"]


def temple(B, x, nu):
    """[L6] exact rational Rayleigh quotient and Temple bound; x integer amplitudes on the block's representatives"""
    require(x.ndim == 1 and x.dtype.kind == "i" and len(x) == B.n, "integer vector of the length of the block")
    require(-2 ** 50 < int(x.min()) and int(x.max()) < 2 ** 50 and x.any(), "vector entries below 2^50, not all zero")
    ptr, col = B.csr(0, B.n, 0, B.n)
    x = [int(v) for v in x]
    hx = _hop(ptr, col, np.array(x, np.int64))
    hx = [int(a) + B.U * int(d) * v for a, d, v in zip(hx, B.D, x)]
    om = [int(v) for v in B.om]
    a = sum(w * v * v for w, v in zip(om, x))
    b = sum(w * v * y for w, v, y in zip(om, x, hx))
    c = sum(w * y * y for w, y in zip(om, hx))
    rho, var = Fr(b, a), Fr(c, a) - Fr(b, a) ** 2
    require(var >= 0 and rho < nu, "Rayleigh quotient below nu")
    return rho - var / (nu - rho), rho, var


@nb.njit(cache=True)
def _hop(ptr, col, x):
    y = np.zeros(len(ptr) - 1, np.int64)
    for i in range(len(y)):
        for k in range(ptr[i], ptr[i + 1]):
            y[i] += -x[col[k] >> 1] if col[k] & 1 else x[col[k] >> 1]
    return y


def dec(x, d, up):
    """decimal string rounded outward"""
    n = x * 10 ** d
    k = -((-n).__floor__()) if up else n.__floor__()
    s = f"{abs(k):0{d + 1}d}"
    return ("-" if k < 0 else "") + s[:-d] + "." + s[-d:]


def read_certificate(path):
    """every assumption on the input is tested here (table in proof.md)"""
    c = json.load(open(path))
    require(type(c) is dict and set(c) == {"n", "U", "z", "nu", "e1", "Kcut", "tau", "ground_block", "vector", "claim"}, "certificate fields")
    require(type(c["n"]) is int and 2 <= c["n"] <= 7, "2 to 7 electrons per spin")
    require(type(c["U"]) is int and 1 <= c["U"] <= 64, "U is an integer from 1 to 64")
    require(type(c["Kcut"]) is int and c["Kcut"] % 2 == 0 and -24 <= c["Kcut"] <= 0, "Kcut is an even integer from -24 to 0")
    for k in ("z", "nu", "e1"):
        require(type(c[k]) is str, "thresholds are strings")
        v = Fr(c[k])
        require(v.denominator & (v.denominator - 1) == 0 and v.denominator <= 1024 and abs(v) <= 64, "thresholds have denominator 2^k <= 1024")
    require(max(Fr(c["z"]), Fr(c["nu"])) < Fr(c["e1"]) < c["U"] + c["Kcut"] + 2, "z, nu < e1 < U + Kcut + 2")
    require(type(c["tau"]) is list and 1 <= len(c["tau"]) <= 10 and all(type(t) is float and math.isfinite(t) and 0 < t <= 1 for t in c["tau"]), "shifts tau in (0, 1]")
    require(c["ground_block"] in [x for x, _ in blocks()], "name of the ground block")
    require(type(c["vector"]) is str and c["vector"] == os.path.basename(c["vector"]), "vector file next to the certificate")
    require(type(c["claim"]) is list and len(c["claim"]) == 2 and all(type(v) is str for v in c["claim"]), "claimed interval")
    require(Fr(c["claim"][0]) <= Fr(c["claim"][1]), "claimed interval in order")
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate"), ap.add_argument("--log"), ap.add_argument("--only"), ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--batch", type=int, default=64)
    a = ap.parse_args()
    try:
        sys.exit(verify(a))
    except Rejected as err:
        say(f"NOT PROVED, refused: {err}")
        sys.exit(1)


def verify(a):
    vector_dir = os.path.dirname(os.path.abspath(a.certificate))
    c = read_certificate(a.certificate)
    vector = os.path.join(vector_dir, c["vector"])
    for f in (os.path.abspath(__file__), a.certificate, vector):
        say(hashlib.sha256(open(f, "rb").read()).hexdigest(), os.path.basename(f))
    n, U, ground = c["n"], c["U"], c["ground_block"]
    say(f"periodic 4x4 lattice, t = 1, U = {U}, no diagonal hopping, {n} up + {n} down electrons")
    check_lattice()
    sp = Species(n)
    par = dict(e1=Fr(c["e1"]), Kcut=c["Kcut"], tau=c["tau"])
    z, nu = Fr(c["z"]), Fr(c["nu"])
    dims, names = check_completeness(sp), [x for x, _ in blocks()]
    require(len(names) == len(set(names)) == 32, "32 blocks")
    say(f"{sp.C ** 2} states, dimensions of the symmetry blocks add up")

    # the result that follows if all blocks pass
    lo, up, var = temple(Block(sp, dict(blocks())[ground], U), np.load(vector), nu)
    lo = min(lo, z)
    say(f"ground block: Rayleigh quotient {float(up):.15f}, squared residual {float(var):.3e}")
    bounds, claim = f"{dec(lo, 16, False)} <= E0 <= {dec(up, 16, True)}", [Fr(v) for v in c["claim"]]
    require(claim[0] <= lo <= up <= claim[1], f"the claimed interval {c['claim']} does not follow, only {bounds}")

    low = low_slater(sp, par["Kcut"])
    say(f"{low[2].shape[1]} Slater determinants per spin are exact eigenvectors of the hopping")
    sigmas = {}
    for s in permutations(range(4)):
        for b in range(N):
            sigmas[bitperm(s, b)] = (s, b)
    check_momentum_rule(sp, sigmas, low)
    say("transformation rule of the Slater determinants verified for all 384 permutations")
    dev = Device(a.cpu)
    only = {i for i, x in enumerate(names) if "S4-" in x} if a.quick else set(map(int, a.only.split(","))) if a.only else set(range(32))
    key, passed, resumed = [n, U, c["e1"], c["Kcut"], c["z"], c["nu"], ground], {}, set()
    if a.log and os.path.exists(a.log):
        for r in map(json.loads, open(a.log)):
            if r["cert"] == key and r["block"] in names:
                passed[r["block"]] = r["pass"] is True
                resumed.add(r["block"])
    for i, (name, gens) in enumerate(blocks()):
        if i not in only or name in resumed:
            continue
        t, log = time.time(), dict(block=name, cert=key)
        say(f"[{i}] {name}")
        passed[name] = False
        for attempt in (1, 2):
            if not a.cpu:
                dev.xp.get_default_memory_pool().free_all_blocks()
            try:
                B = Block(sp, gens, U)
                require(B.n == dims[name], "number of orbits equals the character formula")
                passed[name] = run_block(B, dev, low, sigmas, par, nu if name == ground else z, int(name == ground), a.batch, log) is True
                break
            except Rejected as err:
                log["error"] = str(err)
                say("  FAIL", err)
                break
            except Exception as err:                 # e.g. GPU memory taken by another program: nothing is concluded, start the block again once
                log = dict(block=name, cert=key, error=f"{type(err).__name__}: {err}")
                say(f"  ERROR in attempt {attempt}:", log["error"])
            B = None
        log["pass"], log["seconds"] = passed[name], round(time.time() - t, 1)
        say(f"  {log['seconds']} s")
        if a.log:
            open(a.log, "a").write(json.dumps(log) + "\n")
    failed, missing = [x for x in names if passed.get(x) is False], [x for x in names if x not in passed]
    if failed:
        say("NOT PROVED, blocks failed:", *failed, "; not run:", *(missing or ["none"]))
        return 1
    if missing:
        say("INCOMPLETE RUN, nothing is proved; blocks not run:", *missing)
        say(f"IF they pass, {bounds}")
        return 2
    if resumed:
        say(f"RESUMED RUN: {len(resumed)} blocks taken from the log, not proved by this run")
        return 3
    say(f"all 32 blocks passed in this run; exact lower bound {lo.numerator}/{lo.denominator}")
    say(f"exact upper bound {up.numerator}/{up.denominator}")
    if (n, U) != (7, 8):
        say(f"TEST CASE, not the theorem: {n} up + {n} down electrons, U = {U}: {bounds}")
        return 0
    say(f"CLAIM HOLDS: {c['claim'][0]} <= E0 <= {c['claim'][1]}")
    say(f"PROVED for 7 up + 7 down electrons, U = 8: {bounds}")
    say(f"per site: {dec(lo / N, 17, False)} <= E0/16 <= {dec(up / N, 17, True)}, width {float((up - lo) / N):.2e}")
    return 0


if __name__ == "__main__":
    main()
