"""ed44.py on the 2x4 open cluster with 3 + 3 electrons against operators built as Kronecker products (all 4^8 states), and the exchange sign."""
import sys, os, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as la
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ed44
T, eta = ed44.lattice(3, 3, -.2, torus=True); keep = [0, 1, 2, 3, 4, 5, 6]; T = T[np.ix_(keep, keep)]; eta = eta[np.ix_(keep, keep)]; N, n = 7, 3
h = ed44.Hub(T, 8., n); e = {sg: h.ground(sg, 120, tol=1e-20, show=lambda *a, **k: None) for sg in (1, -1)}; print({k: x[0] for k, x in e.items()}); sg = min(e, key=lambda k: e[k][0]); E, v = e[sg]
Z, m, I = sp.diags([1., -1.]), sp.csr_matrix([[0., 1.], [0., 0.]]), sp.identity(2)
def c(k):
    o = sp.identity(1)
    for q in range(2 * N): o = sp.kron(o, Z if q < k else m if q == k else I, 'csr')
    return o.tocsr()
up, dn = [c(2 * i) for i in range(N)], [c(2 * i + 1) for i in range(N)]; H = sum(T[i, j] * (o[i].T @ o[j]) for o in (up, dn) for i in range(N) for j in range(N) if T[i, j]) + 8. * sum(up[i].T @ up[i] @ dn[i].T @ dn[i] for i in range(N))
ok = np.nonzero(np.isclose(sum(o.T @ o for o in up).diagonal(), n) & np.isclose(sum(o.T @ o for o in dn).diagonal(), n))[0]; w, x = la.eigsh(H[ok][:, ok], 3, which='SA', tol=1e-13); k = w.argmin(); y = np.zeros(4**N); y[ok] = x[:, k]; print('full space', np.sort(w), 'dimension', len(ok))
S = lambda i, j: (up[i] @ dn[j] + up[j] @ dn[i]) / 2**.5; D = [sum(eta[a, j] * S(a, j) for j in range(N) if eta[a, j]) @ y / 4 for a in range(N)]; G0 = np.array([[p @ q for q in D] for p in D]); r0 = np.array([[(up[i] @ y) @ (up[j] @ y) for j in range(N)] for i in range(N)])
rho, G, F = ed44.correlators(h, v, eta, list(range(N))); F0 = (r0 * (eta @ r0 @ eta.T) + (r0 @ eta.T) * (eta @ r0)) / 16; print('energy', E - w[k], 'rho', abs(rho - r0).max(), 'G', abs(G - G0).max(), 'of', abs(G0).max(), 'F', abs(F - F0).max())
