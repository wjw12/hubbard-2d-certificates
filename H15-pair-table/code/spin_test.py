"""Total spin 0, 1, 2 on small cylinders: exact levels against prod.py (energies on 8 and 12 sites, all pair elements and rho on 8 sites).   python spin_test.py > ../data/small_clusters.csv   (some ten minutes)
A level of total spin S appears in every sector Sz <= S, so the lowest level of spin S is the lowest one of the sector Sz = S that is missing in the sector Sz = S + 1."""
import itertools, numpy as np, torch, scipy.sparse as sp, scipy.sparse.linalg as sl
import dm, measure, prod
torch.set_num_threads(1)
def basis(N, n): return sorted(sum(1 << i for i in c) for c in itertools.combinations(range(N), n))
def lower(A, B, i):                                                                                  # c_i from the determinants A to the determinants B
    ix = {b: k for k, b in enumerate(B)}; k = [k for k, a in enumerate(A) if a >> i & 1]; return sp.csr_matrix(([(-1.) ** bin(A[j] & ((1 << i) - 1)).count('1') for j in k], ([ix[A[j] ^ (1 << i)] for j in k], k)), shape=(len(B), len(A)))
def hop(T, n):
    if n == 0: return sp.csr_matrix((1, 1))
    N = len(T); A, B = basis(N, n), basis(N, n - 1); c = [lower(A, B, i) for i in range(N)]; return sum(T[i, j] * (c[i].T @ c[j]) for i in range(N) for j in range(N) if T[i, j]).tocsr()
def sector(T, a, b, k=6):                                                                            # lowest levels and the lowest vector with a up and b down electrons
    N = len(T); occ = lambda n: np.array([[s >> i & 1 for i in range(N)] for s in basis(N, n)], float); u, d = hop(T, a), hop(T, b); D = 8. * occ(a) @ occ(b).T; shape = D.shape
    def mv(x): x = x.reshape(shape); return (u @ x + (d @ x.T).T + D * x).ravel()
    w, x = sl.eigsh(sl.LinearOperator((D.size,) * 2, matvec=mv, dtype=float), k=k, which='SA', tol=1e-11, ncv=min(40, D.size)); o = np.argsort(w); return w[o], x[:, o[0]].reshape(shape)
def exact(T, x, a, b, bonds):                                                                        # <S+_ab S_cd> and rho per spin; up operators act first, one common sign drops out
    N = len(T); U = [lower(basis(N, a), basis(N, a - 1), i) @ x for i in range(N)]; ud = [[lower(basis(N, b), basis(N, b - 1), j) @ v.T for j in range(N)] for v in U]; V = np.stack([(ud[i][j] + ud[j][i]).ravel() for i, j in bonds]) / 2 ** .5; R = [np.stack([v.ravel() for v in U]), np.stack([(lower(basis(N, b), basis(N, b - 1), i) @ x.T).ravel() for i in range(N)])]
    return V @ V.T, sum(r @ r.T for r in R) / 2
if __name__ == '__main__':
    print('Lx,Ly,electrons,ring,spin,E_exact,E_DMRG,pairs_compared,largest_pair_difference,largest_rho_difference')
    for Lx, Ly, nel, m in ((4, 2, 6, 400), (2, 4, 6, 400), (3, 4, 10, 700)):
        for apy in (False, True):
            T, bonds = prod.lattice(Lx, Ly, -.2, apy); B = [(b[0], b[1]) for b in bonds]; sec = [sector(T, nel // 2 + t, nel // 2 - t) for t in range(4 if nel < 7 else 3)]
            for S in (0, 1, 2) if len(sec) > 3 else (0, 1):
                E = next(e for e in sec[S][0] if abs(sec[S + 1][0] - e).min() > 1e-7); s = dm.DMRG(T, 8., prod.start('uniform', Lx, Ly, nel, spin=2 * S)); e = [min(s.half2(c, 1e-11, 12)[0]) for c in (16, 64) + (m,) * 16][-1]; o = ['', '', '']
                if s.centre: s.half1(m, 0, 1e-11, 12)
                if Lx * Ly == 8 and E == sec[S][0][0]:
                    ch = measure.Chain.of(measure.Sites(s.blocks, Lx * Ly, Ly + 3), nel, measure.Arr(torch, torch.float64, 'cpu')); rho = measure.one(ch); P, _ = measure.pairs(ch, B); G, R = exact(T, sec[S][1], nel // 2 + S, nel // 2 - S, B); ok = ~np.isnan(P); o = [int(ok.sum()), f'{abs(P - G)[ok].max():.1e}', f'{abs(rho - R).max():.1e}']
                print(','.join(map(str, [Lx, Ly, nel, 'antiperiodic' if apy else 'periodic', S, f'{E:.8f}', f'{e:.8f}'] + o)), flush=True)
