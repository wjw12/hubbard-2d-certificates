"""Builds every table of README.md from data/.   python tables.py   (writes tables/*.csv and the blocks between the markers in README.md)
Operator: D_x = 1/4 sum_e s_e S(x, x+e), S(x,y) = (c_x,up c_y,dn - c_x,dn c_y,up)/sqrt 2, s = +1 along the length and -1 around the ring (times the sign of the seam for the antiperiodic ring).
C(x,y) = <D+_x D_y> - 1/16 sum s s' [rho(x,y) rho(x',y') + rho(x,y') rho(x',y)], rho per spin.  S(d) = mean of C over both heights, x on rung Lx/4, y on rung Lx/4 + d.  Q(r_c) = mean of C over |x-y| >= r_c."""
import csv, json, os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); K = 1e5
def field(rho, C, bonds, Lx, Ly):                                                                     # C(x,y) for all pairs of sites; nan where the bonds of the two operators interleave
    N = Lx * Ly; W = np.zeros((N, len(bonds))); eta = np.zeros((N, N))
    for n, (i, j, s) in enumerate(bonds): W[i, n] += s; W[j, n] += s; eta[i, j] += s; eta[j, i] += s
    far = (abs(W) > 0) @ np.isnan(C).astype(float) @ (abs(W) > 0).T > 0; G = W @ np.nan_to_num(C) @ W.T / 16; F = (rho * (eta @ rho @ eta.T) + (rho @ eta.T) * (eta @ rho)) / 16; return np.where(far, np.nan, G - F)
def curve(rho, C, bonds, Lx, Ly, x0):                                                                 # {quantity: {d: value}}: S, ring momentum pi of the vertical bonds, equal height, height shifted by one
    v = {}; X = field(rho, C, bonds, Lx, Ly).reshape(Lx, Ly, Lx, Ly).mean((1, 3)); out = {k: {} for k in ('S', 'pi', 'equal', 'shifted')}
    for n, (i, j, s) in enumerate(bonds):
        if i // Ly == j // Ly: v[i // Ly, i % Ly] = (n, i, j, -s)
    for d in range(3, Lx // 2 + 1):
        V = np.array([[(lambda a, b: a[3] * b[3] * (C[a[0], b[0]] - rho[a[1], b[1]] * rho[a[2], b[2]] - rho[a[1], b[2]] * rho[a[2], b[1]]))(v[x0, y], v[x0 + d, w]) for w in range(Ly)] for y in range(Ly)]); out['S'][d] = X[x0, x0 + d]; out['pi'][d] = np.mean(V * (-1.) ** np.add.outer(range(Ly), range(Ly))); out['equal'][d] = np.trace(V) / Ly; out['shifted'][d] = np.mean([V[y, (y + 1) % Ly] for y in range(Ly)])
    return out
def fit(x, y, k, p): return float(np.polyfit(np.array(x[-k:]), np.array(y[-k:]), p)[p])               # polynomial of degree p in the discarded weight through the last k sizes, value at zero
def rule(w, v):                                                                                      # value, error, upper limit; linear and quadratic fit through the last three sizes
    f = [fit(w, v, 3, 1), fit(w, v, 3, 2)]; h = max([v[-1]] + f) - min([v[-1]] + f); return max(f, key=abs), 2.5 * h + 1 / K, max(map(abs, [v[-1]] + f)) + h + 1 / K
def regions(rho, Ly): h = 1 - 2 * np.diag(rho).reshape(-1, Ly).mean(1); a = h > h.mean(); return int(a[0]) + int(np.sum(a[1:] & ~a[:-1]))      # connected groups of rungs with more holes than the mean
def label(st, Ly, er, up, x, reg):
    if len(set(reg[-3:])) > 1: return 'unresolved, pattern changes'
    if any(a['discarded'] <= b['discarded'] for a, b in zip(st[-3:], st[-2:])): return 'unresolved, weight rises'
    if len(st) < 4 or Ly == 6 and st[-1]['states'] < 8000: return 'unresolved'
    return ('zero within the error' if abs(x) <= er else 'resolved') if er <= 4e-5 else 'bound' if up <= 1.2e-4 else 'unresolved'
def wfit(L, y, e, p):                                                                                # weighted fit a + b/L^p (p None: constant); error widened by sqrt(chi^2/n) when that is above 1
    A = np.stack([np.ones(len(L))] + ([] if p is None else [1. / L**p]), 1) / e[:, None]; C = np.linalg.inv(A.T @ A); a = C @ A.T @ (y / e); n = len(y) - len(a); c2 = float(np.sum((A @ a - y / e)**2)) if n else 0.; return a[0], C[0, 0]**.5 * max(1, c2 / n if n else 1)**.5, c2, n
def dist(L): m = np.minimum(np.arange(L), L - np.arange(L)); return np.sqrt(m[:, None]**2 + m[None]**2)
def cylinders():
    rows, fits = [], []
    for name, r in json.load(open(H + '/data/runs.json')).items():
        z = np.load(f'{H}/data/cylinders/{name}.npz'); st = r['stages']; B = [tuple(map(int, b)) for b in z['bonds']]; cv = [curve(z[f"rho_{s['states']}"], z[f"C_{s['states']}"], B, r['Lx'], r['Ly'], r['Lx'] // 4) for s in st]; w = [s['discarded'] for s in st]; reg = [regions(z[f"rho_{s['states']}"], r['Ly']) for s in st]
        geo = [name, r['Lx'], r['Ly'], r['ring'], r['length']]
        for s, c, n in zip(st, cv, reg):
            for d in c['S']: rows.append(geo + [s['states'], s['E'], s['discarded'], s['converged'], n, d] + [round(c[q][d] * K, 4) for q in ('S', 'pi', 'equal', 'shifted')])
        ok = [k for k, s in enumerate(st) if s['converged']]; st, cv, w, reg = [[a[k] for k in ok] for a in (st, cv, w, reg)]                 # fits use the converged sizes only
        if len(st) < 3 or 'block2' in name: continue
        for q in ('S', 'pi'):
            for d in cv[0][q]:
                if d < 4 or np.isnan(cv[0][q][d]): continue
                v = [c[q][d] for c in cv]; x, er, up = rule(w, v); f4 = [fit(w, v, 4, 1), fit(w, v, 4, 2)] if len(st) > 3 else [np.nan] * 2; fits.append(geo + [q, d, st[-1]['states']] + [round(t * K, 3) for t in [v[-1], fit(w, v, 3, 1), fit(w, v, 3, 2)] + f4 + [x, er, up]] + [label(st, r['Ly'], er, up, x, reg), w[-3]])
    return rows, fits
def moved(rho, Lx, Ly, ring):                                                                         # rho with all sites moved by one around the ring (with the sign of the seam)
    g = np.ones(Lx * Ly); shift = np.arange(Lx * Ly).reshape(Lx, Ly); p = np.roll(shift, -1, 1).ravel()
    if ring == 'antiperiodic': g[shift[:, -1]] = -1
    return rho[np.ix_(p, p)] * np.outer(g, g)
def turn(rho, Lx, Ly, ring): return f'{abs(moved(rho, Lx, Ly, ring) - rho).max():.1e}'                # largest change of an entry
def bulk():                                                                                          # open cylinders: Q(r_c), S(d) averaged over the reference rungs away from the ends, symmetry around the ring
    qs, qf, inner, sym = [], [], [], []
    for name, r in json.load(open(H + '/data/runs.json')).items():
        if r['length'] != 'open' or r['Lx'] == 4: continue                                           # 4x4: test case only
        z = np.load(f'{H}/data/cylinders/{name}.npz'); Lx, Ly = r['Lx'], r['Ly']; st = [s for s in r['stages'] if s['converged']]; B = [tuple(map(int, b)) for b in z['bonds']]; w = [s['discarded'] for s in st]; reg = [regions(z[f"rho_{s['states']}"], Ly) for s in st]
        x, y = np.divmod(np.arange(Lx * Ly), Ly); dy = abs(y[:, None] - y); D = np.hypot(x[:, None] - x, np.minimum(dy, Ly - dy)); rc = D.max() / 2; far = D >= rc - 1e-9; X = [field(z[f"rho_{s['states']}"], z[f"C_{s['states']}"], B, Lx, Ly) for s in st]; q = [float(a[far].mean()) for a in X]; geo = [name, Lx, Ly, r['ring']]
        qs += [geo + [s['states'], round(rc, 3), round(v * K, 4)] for s, v in zip(st, q)]; R = [a.reshape(Lx, Ly, Lx, Ly).mean((1, 3)) for a in X]; Y = X[-1].reshape(Lx, Ly, Lx, Ly).mean(3); rho = z[f"rho_{st[-1]['states']}"]; n = 2 * np.diag(rho).reshape(Lx, Ly); d = Lx // 2; c = Y[Lx // 4, :, Lx // 4 + d] * K; sym.append(geo + [st[-1]['states'], turn(rho, Lx, Ly, r['ring']), f'{np.ptp(n, axis=1).max():.1e}', d, round(float(c.min()), 3), round(float(c.max()), 3)])
        if len(st) < 3 or 'block2' in name: continue
        def row(v): a, er, up = rule(w, v); return [st[-1]['states']] + [round(t * K, 3) for t in (v[-1], fit(w, v, 3, 1), fit(w, v, 3, 2), a, er, up)] + [label(st, Ly, er, up, a, reg), w[-3]]
        qf.append(geo + [round(rc, 3)] + row(q))
        for d in range(4, Lx // 2 + 1): ref = range(Lx // 4 - 1, 3 * Lx // 4 - d + 1); v = [float(np.mean([a[k, k + d] for k in ref])) for a in R]; e = [R[-1][k, k + d] * K for k in ref]; inner.append(geo + [d, len(ref), round(min(e), 3), round(max(e), 3)] + row(v))
    return dict(cylinder_Q_sizes=qs, cylinder_Q=qf, cylinder_inner=inner, ring_symmetry=sym)
def tori():
    m = np.load(H + '/data/tori_maps.npz'); pub = {(r['state'], int(r['L'])): (float(r['Q']) * K, float(r['Q_err']) * K, r['pattern']) for r in csv.DictReader(open(H + '/data/tori_published.csv'))}; T, S, F = {}, [], []
    for k in m.files:
        if k.startswith('Cp_'): a, L = k[3:].rsplit('_', 1); T.setdefault(a, {})[int(L)] = (m[k] * K, m['err_' + k[3:]] * K)
    q = lambda C, e, s: (C[s].mean(), np.sqrt((e[s]**2).sum()) / s.sum()); Q = {}
    for a in sorted(T):
        for L in sorted(T[a]):
            C, e = T[a][L]; r = dist(L); base = q(C, e, r >= r.max() / 2 - 1e-9); k = pub[a, L][1] / base[1]
            for c in (.75, 1, 1.25, 1.5): v = q(C, e, r >= c * r.max() / 2 - 1e-9); Q[a, c, L] = (v[0], v[1] * k)
            for d in range(3, L // 2 + 1): S.append([a, L, d] + [round(t, 3) for t in (C[d].mean(), k * np.sqrt((e[d]**2).sum()) / L, C[:, d].mean(), k * np.sqrt((e[:, d]**2).sum()) / L)])
    for (a, L), v in pub.items():
        if a not in T: Q[a, 1, L] = v[:2]
    for a, c in sorted({k[:2] for k in Q}):
        Ls = np.array(sorted(k[2] for k in Q if k[:2] == (a, c)), float); y, e = np.array([Q[a, c, int(L)] for L in Ls]).T; pat = next(v[2] for k, v in pub.items() if k[0] == a)
        for lab, k in (('all', 0), ('without the smallest', 1)):
            for form, p in (('1/L', 1), ('1/L^2', 2), ('constant', None)):
                if len(Ls) - k >= (1 if p is None else 2): f = wfit(Ls[k:], y[k:], e[k:], p); F.append([a, pat, c, lab, ' '.join(str(int(l)) for l in Ls[k:]), form] + [round(t, 2) for t in f[:3]] + [f[3]])
    return S, [[a, pub[a, L][2], c, L, round(v[0], 3), round(v[1], 3)] for (a, c, L), v in sorted(Q.items())], F, pub
def other_fits():                                                                                    # the same fits for the two papers without public maps, published window only
    o, F = {}, []
    for r in csv.DictReader(open(H + '/data/tori_other.csv')): o.setdefault(r['state'], []).append((int(r['L']), float(r['Q']) * K, float(r['Q_err']) * K))
    for a, v in o.items():
        L, y, e = np.array(sorted(v)).T
        for lab, k in (('all', 0), ('without the smallest', 1)):
            for form, p in (('1/L', 1), ('1/L^2', 2), ('constant', None)):
                if len(L) - k >= (1 if p is None else 2): f = wfit(L[k:], y[k:], e[k:], p); F.append([a, lab, ' '.join(str(int(l)) for l in L[k:]), form] + [round(t, 2) for t in f[:3]] + [f[3]])
    return F
def test44():                                                                                        # the rule for S and the energy rule in every window of three sizes, against the exact 4x4 torus
    e = json.load(open(H + '/data/torus_4x4_exact.json')); g = json.load(open(H + '/data/torus_4x4_dmrg.json')); z = np.load(H + '/data/cylinders/torus_4x4_1.npz'); eta = np.zeros((16, 16)); st = [s for s in json.load(open(H + '/data/runs.json'))['torus_4x4_1']['stages'] if s['converged'] and str(s['states']) in g['states']]
    for i, j, s in z['bonds']: eta[i, j] += s; eta[j, i] += s
    def values(G, rho, xs):
        F = (rho * (eta @ rho @ eta.T) + (rho @ eta.T) * (eta @ rho)) / 16; o = {}
        for x, row in zip(xs, np.array(G) - F[xs]):
            for y in range(16):
                d = (y // 4 - x // 4) % 4, (y - x) % 4; k = sorted(min(t, 4 - t) for t in d); o.setdefault(f'C({k[0]},{k[1]})', []).append(row[y]); o.setdefault(f'S({d[0]})', []).append(row[y])
        return {k: float(np.mean(o[k])) for k in ('C(0,1)', 'C(1,1)', 'C(0,2)', 'C(1,2)', 'C(2,2)', 'S(1)', 'S(2)')}
    ex = values(e['G'], np.array(e['rho']), e['xs']); V = [values(g['states'][str(s['states'])]['G'], z[f"rho_{s['states']}"], g['xs']) for s in st]; raw = [[s['states'], s['discarded'], s['E_state']] + [round(v[k] * K, 4) for k in ex] for s, v in zip(st, V)] + [['exact', 0., e['E']] + [round(v * K, 4) for v in ex.values()]]; win = []
    for a in range(len(st) - 2):
        q = st[a:a + 3]; w = [s['discarded'] for s in q]; n = '/'.join(str(s['states']) for s in q)
        for k in ex: x, er, _ = rule(w, [v[k] for v in V[a:a + 3]]); win.append([n, w[0], w[2], k, round(x * K, 3), round(er * K, 3), round(ex[k] * K, 3), round(abs(x - ex[k]) / er, 3)])
        x, er, old = energy(w, [s['E'] for s in q]); win.append([n, w[0], w[2], 'E', round(x, 5), round(er, 5), round(e['E'], 5), round(abs(x - e['E']) / er, 3)]); win.append([n, w[0], w[2], 'E, narrow error', round(x, 5), round(old, 5), round(e['E'], 5), round(abs(x - e['E']) / old, 3)])
    return raw, win
def test44c():                                                                                       # the same two rules on the antiperiodic 4x4 cylinder; S(3) between the two end rungs is the only distance without common sites
    r = json.load(open(H + '/data/runs.json'))['cyl_4x4_A_1']; z = np.load(H + '/data/cylinders/cyl_4x4_A_1.npz'); e = json.load(open(H + '/data/cylinder_4x4_A_exact.json')); B = [tuple(map(int, b)) for b in z['bonds']]; st = [s for s in r['stages'] if s['converged']]; win = []; eta = np.zeros((16, 16))
    for i, j, s in B: eta[i, j] += s; eta[j, i] += s
    a, b, G = (np.array(e[k]) for k in ('rho11', 'rho12', 'G')); c = moved(a, 4, 4, r['ring']); mean, dif, off = (a + c) / 2, (a - c) / 2, (b + b.T) / 2      # two ground states v and u = v moved by one around the ring; rho of cos(t) v + sin(t) u
    S3 = lambda rho: float((G - (rho * (eta @ rho @ eta.T) + (rho @ eta.T) * (eta @ rho)) / 16)[:4, 12:].mean()); x = [S3(mean + np.cos(2 * t) * dif + np.sin(2 * t) * off) for t in np.radians(range(180))]; lo, hi = min(x), max(x)
    v = [float(field(z[f"rho_{s['states']}"], z[f"C_{s['states']}"], B, 4, 4)[:4, 12:].mean()) for s in st]
    raw = [[s['states'], s['discarded'], s['E'], regions(z[f"rho_{s['states']}"], 4), turn(z[f"rho_{s['states']}"], 4, 4, r['ring']), round(y * K, 4)] for s, y in zip(st, v)] + [[n, 0., e['E'], regions(mean, 4), '', round(y * K, 4)] for n, y in (('exact, mean of both states', S3(mean)), ('exact, smallest', lo), ('exact, largest', hi))]
    for a in range(len(st) - 2):
        w = [s['discarded'] for s in st[a:a + 3]]; n = '/'.join(str(s['states']) for s in st[a:a + 3]); y, er, _ = rule(w, v[a:a + 3]); win.append([n, w[0], w[2], 'S(3)', round(y * K, 3), round(er * K, 3), round(lo * K, 3), round(hi * K, 3), round(max(lo - y, y - hi, 0.) / er, 3)]); y, er, _ = energy(w, [s['E'] for s in st[a:a + 3]]); win.append([n, w[0], w[2], 'E', round(y, 5), round(er, 5), round(e['E'], 5), round(e['E'], 5), round(abs(y - e['E']) / er, 3)])
    return raw, win
def energy(w, e): l = fit(w, e, 3, 1); old = max(abs(l - fit(w, e, 3, 2)), abs(l - fit(w, e, 2, 1)), abs(l - e[-1]) / 5); return l, max(old, abs(l - e[-1])), old        # linear extrapolation, error, the narrower error that fails on the 4x4 torus
ROW = 'largest_size raw lin3 quad3 value error upper label largest_weight'.split()
HEAD = {'spin1_starts': 'run states E dE regions S8 S8_other_end rho_shift'.split(), 'cylinder_4x4_values': 'states discarded E regions rho_shift S3'.split(), 'cylinder_4x4_windows': 'window largest_weight smallest_weight quantity value error exact_low exact_high miss_over_error'.split(), 'total_spin': 'run Lx ring spin states dE err sizes dE_extrapolated err_extrapolated valid valid_spin0 outcome'.split(), 'exchanged_starts': 'run ring states E E_listed dE regions regions_listed largest_change_of_S outcome'.split(), 'cylinder_Q_sizes': 'run Lx Ly ring states r_c Q'.split(), 'cylinder_Q': 'run Lx Ly ring r_c'.split() + ROW, 'cylinder_inner': 'run Lx Ly ring d rungs smallest largest'.split() + ROW, 'ring_symmetry': 'run Lx Ly ring states rho_shift density_spread d C_smallest C_largest'.split(), 'tori_other_fits': 'state sizes sizes_used form Q_infinity err chi2 dof'.split(), 'test_4x4_values': 'states discarded E_state C01 C11 C02 C12 C22 S1 S2'.split(), 'test_4x4_windows': 'window largest_weight smallest_weight quantity value error exact miss_over_error'.split(), 'cylinders': 'run Lx Ly ring length states E discarded converged regions d S pi equal shifted'.split(), 'cylinder_fits': 'run Lx Ly ring length quantity d largest raw lin3 quad3 lin4 quad4 value error upper label largest_weight'.split(), 'tori_S': 'state L d S_along_x err_x S_along_y err_y'.split(), 'tori_Q': 'state pattern window L Q err'.split(), 'tori_fits': 'state pattern window sizes sizes_used form Q_infinity err chi2 dof'.split()}
def build():
    rows, fits = cylinders(); S, Q, F, pub = tori(); raw, win = test44(); raw2, win2 = test44c(); u, s = bulk(), tests(rows); left = undecided(s['total_spin'])
    for r in fits + u['cylinder_Q'] + u['cylinder_inner']:                                               # no 'resolved' on rings where the total spin of the ground state is not decided
        if (r[1], r[3]) in left and r[2] == 4 and r[0].startswith('cyl_') and r[-2] == 'resolved': r[-2] = 'withdrawn'
    return dict(**u, tori_other_fits=other_fits(), test_4x4_values=raw, test_4x4_windows=win, cylinder_4x4_values=raw2, cylinder_4x4_windows=win2, **s, cylinders=rows, cylinder_fits=fits, tori_S=S, tori_Q=Q, tori_fits=F)
PAIR = {(16, 'periodic'): 'cyl_16x4_P_2', (16, 'antiperiodic'): 'cyl_16x4_A_1', (8, 'periodic'): 'cyl_8x4_P_1', (8, 'antiperiodic'): 'cyl_8x4_A_1'}      # the listed states with total spin 0
def undecided(t): return {(r[1], r[2]) for r in {r[0]: r for r in t}.values() if r[-1] != 'higher'}     # (length, ring) by the last row of every run
def outcome(d): return 'lower' if all(x < -e for x, e in d) else 'higher' if all(x > e for x, e in d) else 'undecided'
def tests(rows):                                                                                     # total spin above 0 against spin 0; final states exchanged between the rings
    runs = json.load(open(H + '/data/runs.json')); spin, swap = [], []; S = {(r[0], r[5], r[10]): r[11] for r in rows}; reg = {(r[0], r[5]): r[9] for r in rows}
    for n, r in runs.items():
        b = PAIR.get((r['Lx'], r['ring'])); at = lambda q: {s['states']: s for s in runs[q]['stages'] if s['converged']}
        if n.startswith('spin'):
            x, y = at(n), at(b)
            for m in [k for k in sorted(set(x) & set(y)) if k >= 2000]:                                  # one row per size from 2000 on
                c = [k for k in sorted(set(x) & set(y)) if k <= m][-3:]; e = [energy([q[k]['discarded'] for k in c], [q[k]['E'] for k in c]) for q in (x, y)]; d = [(x[m]['E'] - y[m]['E'], .009 * r['Lx'] / 16), (e[0][0] - e[1][0], float(np.hypot(e[0][1], e[1][1])))]
                one, zero = (len({reg[q, k] for k in c}) == 1 and all(s[a]['discarded'] > s[k]['discarded'] for a, k in zip(c, c[1:])) for q, s in ((n, x), (b, y)))      # one pattern of holes and falling weights, in the state with spin and in the one without
                spin.append([n, r['Lx'], r['ring'], r['spin'], m, round(d[0][0], 4), d[0][1], '/'.join(map(str, c)), round(d[1][0], 4), round(d[1][1], 4), 'yes' if one else 'no', 'yes' if zero else 'no', outcome(d) if one and zero else 'undecided'])
        if n.startswith('swap'):
            m = r['stages'][-1]['states']; x, y = r['stages'][-1], at(b)[m]; dE = x['E'] - y['E']; far = max(abs(S[n, m, d] - S[b, m, d]) for d in range(4, r['Lx'] // 2 + 1)); same = reg[n, m] == reg[b, m]
            word = 'not converged' if not x['converged'] else 'lower' if dE < -.0064 else ('one state' if same and far <= 1.5 else 'no reading' if same else 'undecided') if dE <= .0064 else 'no reading' if same else 'higher, other pattern'; swap.append([n, r['ring'], m, round(x['E'], 4), round(y['E'], 4), round(dE, 4), reg[n, m], reg[b, m], round(far, 3), word])
    first = []; listed = {s['states']: s['E'] for s in runs['cyl_16x4_A_1']['stages']}
    for n, r in runs.items():                                                                            # every start with total spin 1 on the antiperiodic 16x4 ring, size by size; S(8) from rung 4 and from rung 11
        if not n.startswith('spin1_16x4_A'): continue
        z = np.load(f'{H}/data/cylinders/{n}.npz'); B = [tuple(map(int, b)) for b in z['bonds']]
        for s in r['stages']: rho = z[f"rho_{s['states']}"]; X = field(rho, z[f"C_{s['states']}"], B, 16, 4).reshape(16, 4, 16, 4).mean((1, 3)) * K; first.append([n, s['states'], round(s['E'], 4), round(s['E'] - listed[s['states']], 4), reg[n, s['states']], round(X[4, 12], 3), round(X[3, 11], 3), turn(rho, 16, 4, r['ring'])])
    return dict(total_spin=spin, exchanged_starts=swap, spin1_starts=first)
def tag(n): return {'spin': f'spin {n[4]}' + (f', review {n[-1]}' if '_review' in n else ''), 'swap': 'exchanged start'}.get(n[:4], n.split('_')[-1])
def pm(v, e, n=1): return f'{round(v, n) + 0.:.{n}f} ± {e:.{n}f}'
def md(head, rows): return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows])
def blocks(t):
    b = {}; F = t['cylinder_fits']; g = {}
    for r in F: g.setdefault((r[0], r[5]), {})[r[6]] = r
    ring = {'periodic': 'P', 'antiperiodic': 'A'}; final = {r[0]: r for r in t['total_spin']}; openspin = undecided(t['total_spin'])      # largest common size; rings where the total spin of the ground state is not decided
    def short(r):                                                                                    # displayed label: † and ‡ as in the text, § and no 'resolved' where the spin is not decided
        w = {'zero within the error': 'zero', 'unresolved, pattern changes': 'unresolved †'}.get(r[-2], r[-2])
        if not w.startswith('unres'): w = (w + ' §' if (r[1], r[3]) in openspin and r[2] == 4 and r[0].startswith('cyl_') else w) + (' ‡' if r[-1] > 1.8e-4 else '')
        return w
    b['cyl'] = md(['geometry', 'ring', 'run', 'largest size', 'S(4)', 'S(6)', 'S(8)', 'S(12)', 'label at d = 4 / 6 / 8 / 12'], [[f'{x[4][1]}x{x[4][2]}' + (' torus' if x[4][4] == 'periodic' else ''), ring[x[4][3]], tag(n), x[4][7]] + [f'{round(x[d][8], 1) + 0.:.1f}; {pm(x[d][13] + 0., x[d][14])}' if d in x else '-' for d in (4, 6, 8, 12)] + [' / '.join(short(x[d]).replace('unresolved', 'unres.') for d in (4, 6, 8, 12) if d in x)] for (n, q), x in g.items() if n[:4] != 'spin' and q == 'S' and x[4][4] == 'open'])
    T = t['cylinders']; best = lambda ring, m: next(([f'{round(r[11], 1) + 0.:.1f}' + ('' if r[8] else ' (not converged)'), f'{round(r[12], 1) + 0.:.1f}', f'{r[7]:.1e}'] for n in (f'cyl_16x4_{ring}_1', f'cyl_16x4_{ring}_2') for r in T if (r[0], r[5], r[10]) == (n, m, 8)), ['-'] * 3)
    b['cylQ'] = md(['geometry', 'ring', 'run', 'largest size', 'Q(r_c), raw', 'Q(r_c), value', 'upper limit', 'label'], [[f'{r[1]}x{r[2]}', ring[r[3]], tag(r[0]), r[5], f'{round(r[6], 1) + 0.:.1f}', pm(round(r[9], 1) + 0., r[10]), f'{r[11]:.1f}', short(r)] for r in t['cylinder_Q'] if r[0][:4] != 'spin'])
    b['inner'] = md(['geometry', 'ring', 'run', 'd', 'rungs', 'raw, smallest to largest', 'mean, raw', 'mean, value', 'label'], [[f'{r[1]}x{r[2]}', ring[r[3]], tag(r[0]), r[4], r[5], f'{round(r[6], 1) + 0.:.1f} to {round(r[7], 1) + 0.:.1f}', f'{round(r[9], 1) + 0.:.1f}', pm(round(r[12], 1) + 0., r[13]), short(r)] for r in t['cylinder_inner'] if r[0] in ('cyl_16x4_P_2', 'cyl_16x4_A_1', 'cyl_24x4_A_1', 'cyl_16x6_P_1', 'cyl_16x6_A_2') and r[4] in (4, 5, 6, 7, 8, 12)])
    b['ringsym'] = md(['geometry', 'ring', 'run', 'multiplets', 'change of rho', 'spread of the density on a rung', 'd', 'C averaged over y, smallest to largest over x'], [[f'{r[1]}x{r[2]}', ring[r[3]], tag(r[0]), r[4], r[5], r[6], r[7], f'{round(r[8], 1) + 0.:.1f} to {round(r[9], 1) + 0.:.1f}'] for r in t['ring_symmetry']])
    b['contrast'] = md(['multiplets', 'periodic: S(8)', 'other channel, pi(8)', 'discarded weight', 'antiperiodic: S(8)', 'other channel, pi(8)', 'discarded weight'], [[m] + best('P', m) + best('A', m) for m in (165, 250, 400, 630, 1000, 2000, 4000, 6000) if best('A', m)[0] != '-'])
    R = {(r[1], r[2], r[3], r[5], r[10]): r for r in reversed(T) if r[4] == 'open' and r[8] and r[0].startswith('cyl_') and 'block2' not in r[0]}; pairs = []
    for x, y, d in ((8, 4, 4), (16, 4, 8), (24, 4, 8), (24, 4, 12), (16, 6, 4), (16, 6, 8)):
        m = max(k[3] for k in R if k[:3] == (x, y, 'periodic') and (x, y, 'antiperiodic', k[3], d) in R and k[4] == d); p, a = R[x, y, 'periodic', m, d], R[x, y, 'antiperiodic', m, d]; pairs.append([f'{x}x{y}', d, m, f'{round(p[11], 1) + 0.:.1f}', f'{p[7]:.1e}', f'{round(a[11], 1) + 0.:.1f}', f'{a[7]:.1e}'])
    b['rings'] = md(['geometry', 'd', 'multiplets', 'periodic: S(d)', 'discarded weight', 'antiperiodic: S(d)', 'discarded weight'], pairs)
    b['cylfit'] = md(['run', 'd', 'raw', 'linear, last 3', 'quadratic, last 3', 'linear, last 4', 'quadratic, last 4'], [[n[4:] if n.startswith('cyl_') else n, d] + [('-' if v != v else f'{round(v, 2) + 0.:.2f}') for v in x[d][8:13]] for (n, q), x in g.items() if n[:4] != 'spin' and q == 'S' for d in (4, 8) if d in x])
    en = []
    for n, v in json.load(open(H + '/data/runs.json')).items():
        st = [q for q in v['stages'] if q['converged']]; w, e = [q['discarded'] for q in st], [q['E'] for q in st]; k = v['Lx'] * v['Ly']
        if 'block2' in n or len(st) < 3: continue
        l, err, _ = energy(w, e); z = np.load(f'{H}/data/cylinders/{n}.npz'); en.append([f"{v['Lx']}x{v['Ly']}" + (' torus' if v['length'] == 'periodic' else ''), ring[v['ring']], tag(n), st[-1]['states'], f'{w[-1]:.1e}', f'{e[-1]:.4f}', f'{l:.4f} ± {err:.4f}', f'{l / k:.4f}', regions(z[f"rho_{st[-1]['states']}"], v['Ly'])])
    val = lambda n, d: next(r for r in t['cylinder_fits'] if (r[0], r[5], r[6]) == (n, 'S', d)); qv = {r[0]: r for r in t['cylinder_Q']}; last = {r[0]: r[5] for r in T if r[8]}; regs = {(r[0], r[5]): r[9] for r in T}
    small = list(csv.DictReader(open(H + '/data/small_clusters.csv')))
    runs = json.load(open(H + '/data/runs.json')); origin = lambda n: runs[n]['start'] + (', by the reviewing agent' if runs[n].get('by') else '')
    b['spin'] = md(['geometry', 'ring', 'total spin', 'start', 'multiplets', 'S(4)', 'S(6)', 'S(8)', 'label at the largest d', 'Q(r_c)', 'label of Q', 'regions of holes'], [[f'{x}x4', ring[g], sp, origin(n), last[n]] + [pm(round(val(n, d)[13], 1) + 0., val(n, d)[14]) if d <= x // 2 else '-' for d in (4, 6, 8)] + [short(val(n, x // 2)), pm(round(qv[n][9], 1) + 0., qv[n][10]), short(qv[n]), regs[n, last[n]]] for x, g in PAIR for n, sp in [(PAIR[x, g], 0)] + [(r[0], r[3]) for r in final.values() if (r[1], r[2]) == (x, g)]])
    b['small_spin'] = md(['cluster', 'electrons', 'ring', 'total spin', 'exact energy', 'DMRG', 'lowest', 'pair elements compared', 'largest difference', 'largest difference in rho'], [[f"{r['Lx']}x{r['Ly']}", r['electrons'], ring[r['ring']], r['spin'], f"{float(r['E_exact']):.6f}", f"{float(r['E_DMRG']):.6f}", 'yes' if float(r['E_exact']) == min(float(q['E_exact']) for q in small if (q['Lx'], q['Ly'], q['ring']) == (r['Lx'], r['Ly'], r['ring'])) else '', r['pairs_compared'] or '-', r['largest_pair_difference'] or '-', r['largest_rho_difference'] or '-'] for r in small])
    b['spin_energy'] = md(['geometry', 'ring', 'total spin', 'start', 'multiplets', 'energy above spin 0', 'sizes of the fit', 'energy above spin 0, extrapolated', 'one pattern, falling weights: this state / spin 0', 'outcome'], [[f'{r[1]}x4', ring[r[2]], r[3], origin(r[0]), r[4], f'{r[5]:.4f} ± {r[6]:.4f}', r[7], f'{r[8]:.3f} ± {r[9]:.3f}', f'{r[10]} / {r[11]}', r[12]] for r in t['total_spin']])
    y = {(r[0], r[1]): r for r in t['spin1_starts']}; names = list(dict.fromkeys(k[0] for k in y)); b['starts'] = md(['multiplets'] + [origin(n) for n in names], [[m] + [f'{v[3]:+.3f}; {v[4]}; {round(v[5], 1) + 0.:.1f} and {round(v[6], 1) + 0.:.1f}; {v[7]}' if (v := y.get((n, m))) else '-' for n in names] for m in sorted({k[1] for k in y})])
    b['cyl44'] = md(['multiplets', 'discarded weight', 'energy', 'regions of holes', 'change of rho around the ring', 'S(3)'], [[r[0], f'{r[1]:.1e}' if r[1] else '-', f'{r[2]:.5f}', r[3], r[4] or '-', f'{r[5]:.1f}'] for r in t['cylinder_4x4_values']])
    y = {}; [y.setdefault(r[0], {}).__setitem__(r[3], r) for r in t['cylinder_4x4_windows']]; b['cyl44win'] = md(['window', 'discarded weights', 'S(3), value', 'miss in errors', 'energy, value', 'miss in errors'], [[n, f"{x['E'][1]:.1e} to {x['E'][2]:.1e}", f"{x['S(3)'][4]:.1f} ± {x['S(3)'][5]:.1f}", f"{x['S(3)'][8]:.2f}" if x['S(3)'][8] <= 1 else f"**{x['S(3)'][8]:.2f}**", f"{x['E'][4]:.5f} ± {x['E'][5]:.5f}", f"{x['E'][8]:.2f}" if x['E'][8] <= 1 else f"**{x['E'][8]:.2f}**"] for n, x in y.items()])
    b['exchanged'] = md(['ring', 'multiplets', 'energy', 'energy of the listed state', 'difference', 'regions of holes', 'regions, listed state', 'S(4)', 'S(6)', 'S(8)', 'S(8), listed state', 'outcome'], [[ring[r[1]], r[2], f'{r[3]:.4f}', f'{r[4]:.4f}', f'{r[5]:.4f}', r[6], r[7]] + [f'{round(x[11], 1) + 0.:.1f}' for m, ds in ((r[0], (4, 6, 8)), (PAIR[16, r[1]], (8,))) for d in ds for x in T if (x[0], x[5], x[10]) == (m, r[2], d)] + [r[9]] for r in t['exchanged_starts']])
    b['energy'] = md(['geometry', 'ring', 'run', 'largest size', 'discarded weight', 'energy', 'extrapolated', 'per site', 'regions of holes'], en)
    b['test_raw'] = md(['multiplets', 'discarded weight', 'energy'] + 'C(0,1) C(1,1) C(0,2) C(1,2) C(2,2) S(1) S(2)'.split(), [[r[0], f'{r[1]:.1e}' if r[1] else '-', f'{r[2]:.4f}'] + [f'{v:.1f}' for v in r[3:]] for r in t['test_4x4_values']])
    w4 = {}; [w4.setdefault(r[0], {}).__setitem__(r[3], r) for r in t['test_4x4_windows']]; cell = lambda r: f'{r[7]:.2f}' if r[7] <= 1 else f'**{r[7]:.2f}**'
    b['test'] = md(['window', 'discarded weights'] + 'C(0,1) C(1,1) C(0,2) C(1,2) C(2,2) S(1) S(2)'.split() + ['energy', 'energy, narrow error'], [[n, f"{x['E'][1]:.1e} to {x['E'][2]:.1e}"] + [cell(x[k]) for k in x] for n, x in w4.items()])
    b['cylpi'] = md(['geometry', 'ring', 'run', 'pi(4)', 'pi(6)', 'pi(8)', 'pi(12)'], [[f'{x[4][1]}x{x[4][2]}', ring[x[4][3]], tag(n)] + [f'{x[d][8]:.1f}, {pm(x[d][13], x[d][14])}' if d in x else '-' for d in (4, 6, 8, 12)] for (n, q), x in g.items() if n[:4] != 'spin' and q == 'pi' and x[4][4] == 'open'])
    e = json.load(open(H + '/data/torus_4x4_exact.json')); X = ((np.array(e['G']) - np.array(e['F']))[0] * K).reshape(4, 4); lab = {d: [r for r in t['cylinders'] if r[0].startswith('torus_8x4') and r[10] == d] for d in (3, 4)}; last = lambda n, d: [r for r in lab[d] if r[0] == n][-1]
    b['small'] = md(['torus', 'method', 'energy per site', 'S'], [['4x4', 'exact', f"{e['E'] / 16:.5f}", f'S(2) = {X[2].mean():.0f}; corner C(2,2) = {X[2, 2]:.0f}']] + [['8x4', f'DMRG, run {n[-1]}, {last(n, 4)[5]} multiplets', f'{last(n, 4)[6] / 32:.4f}', f'S(3) = {last(n, 3)[11]:.1f}, S(4) = {last(n, 4)[11]:.1f} (raw, {last(n, 4)[7]:.1e} discarded)'] for n in sorted({r[0] for r in lab[4]})])
    S = {}; [S.setdefault((r[0], r[1]), {}).__setitem__(r[2], r) for r in t['tori_S']]
    b['tori'] = md(['state', 'L', 'S(4), x / y', 'S(8), x / y', 'S(12), x / y', 'S(16), x / y'], [[a, L] + [f'{x[d][3]:.0f}({x[d][4]:.0f}) / {x[d][5]:.0f}({x[d][6]:.0f})' if d in x else '-' for d in (4, 8, 12, 16)] for (a, L), x in S.items()])
    Q = {(r[0], r[2], r[3]): r for r in t['tori_Q']}; names = sorted({(r[1], r[0]) for r in t['tori_Q']})
    b['Q'] = md(['pattern', 'state'] + [f'L = {L}' for L in (12, 16, 20, 24, 32)], [[p, a] + [f'{Q[a, 1, L][4]:.1f} ± {Q[a, 1, L][5]:.1f}' if (a, 1, L) in Q else '-' for L in (12, 16, 20, 24, 32)] for p, a in names])
    f = {(r[0], r[2], r[3], r[5]): r for r in t['tori_fits']}
    b['fits'] = md(['state', 'window', '1/L, all', '1/L, without the smallest', '1/L², all', '1/L², without the smallest'], [[a, f'{c} r_c'] + [(pm(f[k][6], f[k][7]) + ('' if f[k][9] else ' *')) if (k := (a, c, s, form)) in f else '-' for form in ('1/L', '1/L^2') for s in ('all', 'without the smallest')] for p, a in names for c in (.75, 1, 1.25, 1.5) if (a, c, 'all', '1/L') in f])
    o = list(csv.DictReader(open(H + '/data/tori_other.csv'))); far = lambda r, a: f"{(Q[a, 1, int(r['L'])][4] - float(r['Q']) * K) / np.hypot(Q[a, 1, int(r['L'])][5], float(r['Q_err']) * K):.1f}" if (a, 1, int(r['L'])) in Q else '-'
    b['other'] = md(['state', 'L', 'Q', 'energy per site', 'operator', 'Pfaffian is higher by', 'NN-GPEPS (striped) is higher by'], [[r['state'], r['L'], pm(float(r['Q']) * K, float(r['Q_err']) * K), r['energy_per_site'] or '-', r['operator'], far(r, 'Pfaffian'), far(r, 'NN-GPEPS')] for r in o])
    g = {(r[0], r[1], r[3]): r for r in t['tori_other_fits']}; b['otherfits'] = md(['state', '1/L, all', '1/L, without the smallest', '1/L², all', '1/L², without the smallest'], [[a] + [(pm(g[a, s, form][4], g[a, s, form][5]) + ('' if g[a, s, form][7] else ' *')) if (a, s, form) in g else '-' for form in ('1/L', '1/L^2') for s in ('all', 'without the smallest')] for a in dict.fromkeys(k[0] for k in g)])
    ex = [(a, 1, s, form) for p, a in names for s, form in (('all', '1/L'), ('all', '1/L^2'), ('without the smallest', '1/L'), ('without the smallest', '1/L^2')) if (a, 1, s, form) in f]; af = (28.9, 10.2)
    b['afqmc'] = md(['state', 'fit', 'Q at infinite size', 'distance from CP-AFQMC, in combined errors'], [[a, f'{form}, {s}', pm(f[a, 1, s, form][6], f[a, 1, s, form][7]), f'{abs(f[a, 1, s, form][6] - af[0]) / np.hypot(f[a, 1, s, form][7], af[1]):.1f}'] for a, _, s, form in ex])
    return b
def equal_size(t):
    Q = {(r[0], r[3]): r for r in t['tori_Q'] if r[2] == 1}; o = []
    for L in (12, 16, 24, 32):
        n = [a for a, l in Q if l == L]
        for i, a in enumerate(n):
            for c in n[i + 1:]: x, y = Q[a, L], Q[c, L]; o.append([L, a, c, 'same' if x[1] == y[1] else 'different', f'{x[4] / y[4]:.2f}', f'{abs(x[4] - y[4]) / np.hypot(x[5], y[5]):.1f}'])
    return md(['L', 'state 1', 'state 2', 'pattern', 'ratio', 'difference in combined errors'], o)
def render(text, b):
    for k, v in b.items(): a, z = f'<!-- {k} -->', f'<!-- end {k} -->'; i, j = text.index(a) + len(a), text.index(z); text = text[:i] + '\n' + v + '\n' + text[j:]
    return text
if __name__ == '__main__':
    t = build(); os.makedirs(H + '/tables', exist_ok=True); b = blocks(t); b['equal'] = equal_size(t)
    for k, rows in t.items():
        with open(f'{H}/tables/{k}.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(HEAD[k]); w.writerows(rows)
    if '--show' in sys.argv: [print(f'\n[{k}]\n{v}') for k, v in b.items()]
    else: s = open(H + '/README.md').read(); open(H + '/README.md', 'w').write(render(s, b))
