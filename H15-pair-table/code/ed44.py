"""Exact ground state of the 4x4 torus (or cylinder) of the Hubbard model, U = 8, t' = -0.2, 7 up and 7 down electrons, and the pair correlator G - F of the d-wave site operator for every displacement.
    python ed44.py OUT.json [--open] [--apy] [--steps 90]
The state is a matrix psi[up configuration, down configuration] (11440 x 11440). The Hamiltonian commutes with the exchange of the two spins, so psi^T = s psi; both signs are run and the lower energy is kept
(s = (-1)^S for total spin S; the state with s = +1 is computed, for s = -1 only the energy). Lanczos without stored vectors: first pass for the tridiagonal matrix, second pass for the vector."""
import argparse, itertools, json, time, numpy as np, scipy.sparse as sp
def lattice(Lx, Ly, tp, apy=False, torus=True):
    N = Lx * Ly; T = np.zeros((N, N)); eta = np.zeros((N, N)); at = lambda x, y: (x % Lx) * Ly + y % Ly
    for x in range(Lx):
        for y in range(Ly):
            for dx, dy, h in ((1, 0, 1.), (0, 1, 1.), (1, 1, tp), (1, -1, tp)):
                if x + dx < Lx or torus:
                    i, j = at(x, y), at(x + dx, y + dy); g = -1 if apy and not 0 <= y + dy < Ly else 1; T[i, j] = T[j, i] = -h * g
                    if h == 1.: eta[i, j] = eta[j, i] = 1 if dx else -g
    return T, eta
def strings(N, n): return np.array(sorted(sum(1 << i for i in c) for c in itertools.combinations(range(N), n)))
def sign(s, i): return 1 - 2 * (np.array([bin(x & ((1 << i) - 1)).count('1') for x in s]) % 2)
def annihilators(N, n):                                                                              # A_i: strings with n electrons -> n-1 electrons
    a, b = strings(N, n), strings(N, n - 1); out = []
    for i in range(N): k = np.nonzero(a >> i & 1)[0]; out.append(sp.csr_matrix((sign(a[k], i).astype(float), (np.searchsorted(b, a[k] ^ (1 << i)), k)), (len(b), len(a))))
    return out
class Hub:
    def __init__(s, T, U, n):
        s.N = len(T); s.A = annihilators(s.N, n); s.K = sum(T[i, j] * (s.A[i].T @ s.A[j]) for i in range(s.N) for j in range(s.N) if T[i, j]).tocsr(); a = strings(s.N, n); occ = (a[:, None] >> np.arange(s.N) & 1).astype(float); s.D = U * (occ @ occ.T); s.dim = len(a)
    def apply(s, v, sg, B=572):                                                                        # K v + v K^T + D v; the second term is sg (K v)^T
        w = s.K @ v
        for i in range(0, s.dim, B):
            for j in range(i, s.dim, B): x, y = w[i:i + B, j:j + B].copy(), w[j:j + B, i:i + B].copy(); w[i:i + B, j:j + B] = x + sg * y.T; w[j:j + B, i:i + B] = y + sg * x.T if j > i else w[j:j + B, i:i + B]
        for i in range(0, s.dim, B): w[i:i + B] += s.D[i:i + B] * v[i:i + B]
        return w
    def ground(s, sg, steps, seed=1, tol=1e-11, show=print, vector=True):
        def first(): r = np.random.default_rng(seed).standard_normal((s.dim, s.dim)); r += sg * r.T.copy(); return r / np.linalg.norm(r)
        def step(q, p, b, a=None):
            w = s.apply(q, sg)
            if p is not None: w -= b * p
            a = float(np.vdot(q, w)) if a is None else a; w -= a * q; return w, a
        a, b, q, p, e = [], [], first(), None, None
        for k in range(steps):
            w, x = step(q, p, b[-1] if b else 0.); a.append(x); b.append(float(np.linalg.norm(w))); E, C = np.linalg.eigh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1)); res = abs(b[-1] * C[-1, 0])
            if k % 10 == 9: show(f'  {sg:+d} step {k + 1} E {E[0]:.10f} residual {res:.1e} {time.strftime("%X")}', flush=True)
            w /= b[-1]; p, q = q, w
            if res < tol**.5: break
        if not vector: return E[0], res
        c = C[:, 0]; q, p = first(), None; v = c[0] * q
        for k in range(len(c) - 1): w, _ = step(q, p, b[k - 1] if k else 0., a[k]); w /= b[k]; p, q = q, w; v += c[k + 1] * q
        return E[0], v / np.linalg.norm(v)
def correlators(h, v, eta, xs):                                                                       # rho_ij = <c+_i c_j> per spin (all i, j) and G(x, y) = <D+_x D_y> for x in xs, all y; D_x = 1/4 sum_e s_e S(x, e), S the normalised singlet
    N = h.N; rho = np.zeros((N, N))
    for i in range(N):
        for j in range(i, N): m = (h.A[i].T @ h.A[j]).tocoo(); rho[i, j] = rho[j, i] = sum(float(m.data[k:k + 500] @ np.einsum('ab,ab->a', v[m.row[k:k + 500]], v[m.col[k:k + 500]])) for k in range(0, m.nnz, 500))
    def D(x): B = sum(eta[x, j] * h.A[j] for j in range(N) if eta[x, j]).tocsr(); f = lambda P, Q: (Q @ (P @ v).T).T; return (f(h.A[x], B) + f(B, h.A[x])) / (4 * 2**.5)
    L = {x: D(x) for x in xs}; G = np.zeros((len(xs), N))
    for y in range(N):
        R = L[y] if y in L else D(y)
        for k, x in enumerate(xs): G[k, y] = float(np.vdot(L[x], R))
    F = (rho * (eta @ rho @ eta.T) + (rho @ eta.T) * (eta @ rho)) / 16; return rho, G, F[list(xs)]
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--open', action='store_true'); p.add_argument('--apy', action='store_true'); p.add_argument('--steps', type=int, default=320); a = p.parse_args(); t0 = time.time()
    T, eta = lattice(4, 4, -.2, a.apy, not a.open); h = Hub(T, 8., 7); r = {}
    r['E_odd_spin'], r['E_odd_spin_residual'] = h.ground(-1, 100, vector=False); _, v = h.ground(1, a.steps, tol=1e-13); np.save(a.out[:-5] + '_v.npy', v); hv = h.apply(v, 1); e = float(np.vdot(v, hv)); r['E'] = e; r['residual'] = float(np.linalg.norm(hv - e * v)); del hv
    st = strings(16, 7); ov = {}
    for nm, g in (('T_x', lambda x, y: ((x + 1) % 4, y)), ('T_y', lambda x, y: (x, (y + 1) % 4)), ('rotation', lambda x, y: (y, (-x) % 4)), ('mirror', lambda x, y: (x, (-y) % 4))):
        if a.open and nm in ('T_x', 'rotation') or a.apy: continue
        P = [4 * g(*divmod(i, 4))[0] + g(*divmod(i, 4))[1] for i in range(16)]; new = np.zeros(len(st), int); sgn = np.ones(len(st))
        for n, s in enumerate(st): q = [P[i] for i in range(16) if s >> i & 1]; new[n] = sum(1 << i for i in q); sgn[n] = (-1) ** sum(q[i] > q[j] for i in range(7) for j in range(i + 1, 7))
        ix = np.searchsorted(st, new); ov[nm] = float(sum((sgn[n] * sgn) @ (v[n] * v[ix[n]][ix]) for n in range(len(st))))
    xs = range(4, 8) if a.open else [0]; rho, G, F = correlators(h, v, eta, list(xs)); r.update(symmetry=ov, rho=rho.tolist(), G=G.tolist(), F=F.tolist(), xs=list(xs), seconds=time.time() - t0); json.dump(r, open(a.out, 'w')); X = G - F
    print(a.out, {k: r[k] for k in ('E', 'E_odd_spin', 'E_odd_spin_residual', 'residual', 'symmetry', 'seconds')}); print('G-F x1e4\n', np.round(X * 1e4, 3).reshape(len(xs), 4, 4))
