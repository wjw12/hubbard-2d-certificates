"""Exact levels of the antiperiodic 4x4 cylinder (open along the length, 7 up and 7 down electrons, U = 8, t' = -0.2) by ring momentum, and both states of the degenerate ground level.
    python ring_states.py K SIGN [OUT.json]      K = 0, 1 (both +pi/2 and -pi/2), 2 (pi); SIGN = 1: even total spin, -1: odd total spin
With OUT.json also: rho of one state v and of the pair (v, u), u = v moved by one around the ring, <D+_x D_y> of v for all sites, and S(S+1). Our run with OUT.json took 30 minutes on 5 threads, with a threaded sparse product and a memory limit of 24 GB; this file uses the plain product and is slower."""
import json, sys, numpy as np, ed44
def main(kk, sg, out=None, steps=320, tol=3e-7):
    T, eta = ed44.lattice(4, 4, -.2, True, False); h = ed44.Hub(T, 8., 7); st = ed44.strings(16, 7); P = [i // 4 * 4 + (i + 1) % 4 for i in range(16)]; g = [-1 if i % 4 == 3 else 1 for i in range(16)]; M = np.zeros((16, 16))
    for i in range(16): M[P[i], i] = g[i]
    assert abs(M @ T @ M.T - T).max() < 1e-12; new = np.zeros(len(st), int); s = np.ones(len(st))                     # the move by one site is a symmetry; its action on the determinants
    for n, x in enumerate(st): q = [P[i] for i in range(16) if x >> i & 1]; new[n] = sum(1 << i for i in q); s[n] = (-1) ** sum(q[i] > q[j] for i in range(7) for j in range(i + 1, 7)) * np.prod([g[i] for i in range(16) if x >> i & 1])
    ix = np.searchsorted(st, new)
    def turn(v): o = np.empty_like(v); o[np.ix_(ix, ix)] = s[:, None] * v * s[None]; return o
    r = np.random.default_rng(3).standard_normal((h.dim, h.dim)); r += sg * r.T.copy(); a = turn(r); b = turn(a); c = turn(b); v = r + a + b + c if kk == 0 else r - a + b - c if kk == 2 else r - b; del r, a, b, c; v /= np.linalg.norm(v)
    first, p, A, B = v.copy(), None, [], []                                                                          # Lanczos inside the sector; second pass for the vector
    for k in range(steps):
        w = h.apply(v, sg)
        if p is not None: w -= B[-1] * p
        x = float(np.vdot(v, w)); w -= x * v; A.append(x); B.append(float(np.linalg.norm(w))); e, c = np.linalg.eigh(np.diag(A) + np.diag(B[:-1], 1) + np.diag(B[:-1], -1)); res = abs(B[-1] * c[-1, 0]); p, v = v, w / B[-1]
        if k % 10 == 9: print(k + 1, f'{e[0]:.10f} {res:.1e}', flush=True)
        if res < (tol if out else 1e-5): break
    print('level', kk, sg, repr(float(e[0])), res)
    if not out: return
    c = c[:, 0]; q, p = first, None; v = c[0] * q
    for k in range(len(c) - 1):
        w = h.apply(q, sg)
        if p is not None: w -= B[k - 1] * p
        w -= A[k] * q; w /= B[k]; p, q = q, w; v += c[k + 1] * q
    v /= np.linalg.norm(v); w = h.apply(v, sg); E = float(np.vdot(v, w)); res = float(np.linalg.norm(w - E * v)); u = turn(v); up = ed44.annihilators(16, 8); w = sum((h.A[j] @ (up[j].T @ v).T).T for j in range(16)); S2 = float(np.vdot(w, w))
    def dens(v, w):
        o = np.zeros((16, 16))
        for i in range(16):
            for j in range(16): m = (h.A[i].T @ h.A[j]).tocoo(); o[i, j] = sum(float(m.data[k:k + 500] @ np.einsum('ab,ab->a', v[m.row[k:k + 500]], w[m.col[k:k + 500]])) for k in range(0, m.nnz, 500))
        return o
    r12 = dens(v, u); r11, G, F = ed44.correlators(h, v, eta, list(range(16))); json.dump(dict(E=E, S2=S2, residual=res, rho11=r11.tolist(), rho12=r12.tolist(), G=G.tolist()), open(out, 'w')); print('E', E, 'S(S+1)', S2, 'S(3)', (G - F)[:4, 12:].mean() * 1e5)
if __name__ == '__main__': main(int(sys.argv[1]), int(sys.argv[2]), *sys.argv[3:4])
