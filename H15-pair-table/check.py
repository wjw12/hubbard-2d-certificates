"""Independent check of the package: recomputes every table from data/ with explicit loops and closed formulas (nothing is imported from tables.py except the text layout), tests the raw data for consistency, and compares the README. It tests that the tables and the numbers in the text follow from the raw matrices.
It cannot tell whether the raw matrices are those of the runs, and it does not read the words.
    python check.py              exit code 0 and "ACCEPTED", or the list of failures and exit code 1
    python check.py --selftest   alters copies of the package in many ways; each must be rejected
    python check.py --numbers    prints the numbers of the text that are not computed here (the list REST below)
    python check.py --exact      also repeats the exact 4x4 torus with code/ed44.py (about an hour on one core, 8 GB)"""
import csv, io, json, math, os, re, shutil, subprocess, sys, tempfile, numpy as np
K = 1e5
def geometry(Lx, Ly, ring, length):                                                                  # neighbours of every site with sign, bond list and hopping matrix, from the words of README.md
    nb = {(x, y): [] for x in range(Lx) for y in range(Ly)}; T = np.zeros((Lx * Ly,) * 2); bonds = {}
    for (x, y) in nb:
        for dx, dy, t in ((1, 0, 1), (0, 1, 1), (1, 1, -.2), (1, -1, -.2)):
            X, Y = x + dx, y + dy; seam = -1 if ring == 'antiperiodic' and not 0 <= Y < Ly else 1
            if X >= Lx and length == 'open': continue
            a, b = (x, y), (X % Lx, Y % Ly); T[a[0] * Ly + a[1], b[0] * Ly + b[1]] = T[b[0] * Ly + b[1], a[0] * Ly + a[1]] = -t * seam
            if t == 1: s = 1 if dy == 0 else -seam; nb[a].append((b, s)); nb[b].append((a, s)); bonds[a[0] * Ly + a[1], b[0] * Ly + b[1]] = s
    return nb, bonds, T
def curves(r, rho, C, B):
    Lx, Ly = r['Lx'], r['Ly']; nb, _, _ = geometry(Lx, Ly, r['ring'], r['length']); at = lambda p: p[0] * Ly + p[1]; ix = {frozenset((int(i), int(j))): n for n, (i, j, _) in enumerate(B)}; x0 = Lx // 4; out = {}
    for d in range(3, Lx // 2 + 1):
        S = 0.; V = np.zeros((Ly, Ly))
        for y in range(Ly):
            for w in range(Ly):
                p, q = (x0, y), (x0 + d, w)
                for p1, s in nb[p]:
                    for q1, t in nb[q]: S += s * t / 16 * (C[ix[frozenset((at(p), at(p1)))], ix[frozenset((at(q), at(q1)))]] - rho[at(p), at(q)] * rho[at(p1), at(q1)] - rho[at(p), at(q1)] * rho[at(p1), at(q)])
                a, b = (x0, (y + 1) % Ly), (x0 + d, (w + 1) % Ly); s = next(s for z, s in nb[p] if z == a); t = next(t for z, t in nb[q] if z == b); V[y, w] = s * t * (C[ix[frozenset((at(p), at(a)))], ix[frozenset((at(q), at(b)))]] - rho[at(p), at(q)] * rho[at(a), at(b)] - rho[at(p), at(b)] * rho[at(a), at(q)])
        out[d] = [S / Ly**2, sum((-1)**(y + w) * V[y, w] for y in range(Ly) for w in range(Ly)) / Ly**2, sum(V[y, y] for y in range(Ly)) / Ly, sum(V[y, (y + 1) % Ly] for y in range(Ly)) / Ly]
    return out
def field(r, rho, C, B):                                                                             # C(x,y) for all pairs of sites, sum over the 4 x 4 pairs of neighbours
    Lx, Ly = r['Lx'], r['Ly']; N = Lx * Ly; nb, _, _ = geometry(Lx, Ly, r['ring'], r['length']); ix = {frozenset((int(i), int(j))): n for n, (i, j, _) in enumerate(B)}; at = lambda p: p[0] * Ly + p[1]; J, S, I = np.zeros((N, 4), int), np.zeros((N, 4)), np.zeros((N, 4), int); X = np.zeros((N, N))
    for p, v in nb.items():
        for k, (q, s) in enumerate(v): J[at(p), k], S[at(p), k], I[at(p), k] = at(q), s, ix[frozenset((at(p), at(q)))]
    for a in range(4):
        for b in range(4):
            j, k = J[:, a], J[:, b]; w = np.outer(S[:, a], S[:, b]) / 16; t = C[np.ix_(I[:, a], I[:, b])] - rho * rho[np.ix_(j, k)] - rho[:, k] * rho[j, :]; X += np.where(w != 0, w * t, 0.)
    return X
def lsq(x, y, deg):                                                                                  # least squares by the normal equations in shifted, scaled variables, value at x = 0
    x, y = np.array(x, float), np.array(y, float); m, h = x.mean(), np.ptp(x); u = (x - m) / h; A = np.array([[np.sum(u**(i + j)) for j in range(deg + 1)] for i in range(deg + 1)]); c = np.linalg.solve(A, [np.sum(y * u**i) for i in range(deg + 1)]); return float(sum(c[i] * (-m / h)**i for i in range(deg + 1)))
def eline(x, y): l = lsq(x, y, 1); o = max(abs(l - lsq(x, y, 2)), abs(l - (y[-1] - x[-1] * (y[-1] - y[-2]) / (x[-1] - x[-2]))), abs(l - y[-1]) / 5); return l, max(o, abs(l - y[-1])), o        # energy: value, error, narrow error
def straight(L, y, e, p):                                                                            # weighted straight line in 1/L^p by the textbook sums; p = None: weighted mean
    w = 1 / e**2; n = len(y); x = np.zeros(n) if p is None else L**-float(p); S, X, Y, XX, XY = w.sum(), (w * x).sum(), (w * y).sum(), (w * x * x).sum(), (w * x * y).sum()
    if p is None: a, b, v, f = Y / S, 0., 1 / S, n - 1
    else: D = S * XX - X * X; a, b, v, f = (XX * Y - X * XY) / D, (S * XY - X * Y) / D, XX / D, n - 2
    c = float((w * (y - a - b * x)**2).sum()) if f else 0.; return a, math.sqrt(v * max(1, c / f if f else 1)), c, f
def cylinder_text(xc, c4, v4):                                                                        # sentences on the windows inside the limit and on the two exact ground states
    new = []; ra, rb = np.array(xc['rho11']), np.array(xc['rho12']); up = [i // 4 * 4 + (i + 1) % 4 for i in range(16)]; sg = [-1 if i % 4 == 3 else 1 for i in range(16)]; rc = np.array([[ra[up[i], up[j]] * sg[i] * sg[j] for j in range(16)] for i in range(16)]); sweep = [around(math.cos(x)**2 * ra + math.sin(x)**2 * rc + math.sin(x) * math.cos(x) * (rb + rb.T), 4, -1) for x in np.linspace(0, math.pi, 181)]; inside = [n for n in dict.fromkeys(k[0] for k in c4) if c4[n, 'E'][1] <= 1.7e-4]; hit = {q0: [(n, c4[n, q0][8]) for n in inside if c4[n, q0][8] > 1] for q0 in ('S(3)', 'E')}
    if [n for n, _ in hit['S(3)']] != [n for n, _ in hit['E']]: new += ['the windows that miss differ between S(3) and the energy']
    new += [f"Of the {len(inside)} windows inside the limit {len(hit['E'])} miss, {' and '.join(n for n, _ in hit['E'])}: S(3) by {' and '.join(f'{x:.1f}' for _, x in hit['S(3)'])} errors, the energy by {' and '.join(f'{x:.1f}' for _, x in hit['E'])}", f"For real combinations of the two exact ground states this change lies between {min(sweep):.3f} and {max(sweep):.3f}", f"The states at 400 to 1000, which lie {v4['1000'][2] - xc['E']:.3f} to {v4['400'][2] - xc['E']:.3f} above the exact energy"]
    return new
def prose(tables, t):                                                                                # sentences of README.md with the numbers computed here
    f = {(r[0], r[2], r[3], r[5]): r for r in t['tori_fits']}; Q = {(r[0], r[3]): r for r in t['tori_Q'] if r[2] == 1}; A, W = 'all', 'without the smallest'; pm = lambda a, s, form: f'{f[a, 1, s, form][6]:.1f} ± {f[a, 1, s, form][7]:.1f}'; sig = lambda x, y: abs(x[0] - y[0]) / math.hypot(x[1], y[1]); q = lambda a, L: Q[a, L][4:6]; inf = lambda a, s, form: f[a, 1, s, form][6:8]
    low = [q(a, L)[0] / q('NN-fPEPS', L)[0] for a in ('Pfaffian', 'NN-GPEPS') for L in (16, 32)]; up = [q(a, 24)[0] / q(b, 24)[0] for a in ('BCS backflow', 'NN-GPEPS 6n') for b in ('Pfaffian', 'NN-GPEPS')]; od = lambda v: f'{math.sqrt(v[0] / K):.3f}({math.ceil(v[1] / K / 2 / math.sqrt(v[0] / K) * 1e3 - .5):d})'
    w = t['test_4x4_windows']; small = [r[7] for r in w if r[1] <= 1.7e-4 and r[3][0] != 'E']; miss = [r for r in w if r[7] > 1 and r[3][0] != 'E']; narrow = [r[7] for r in w if r[3] == 'E, narrow error']; F = {(r[0], r[5], r[6]): r for r in t['cylinder_fits']}; a = F['cyl_16x4_A_1', 'S', 8]; b = F['cyl_24x4_A_1', 'S', 8], F['cyl_24x4_A_1', 'S', 12]
    st = json.load(open(tables.H + '/data/runs.json'))['torus_4x4_2']['stages']; e, _, o = eline([s['discarded'] for s in st], [s['E'] for s in st]); ex = json.load(open(tables.H + '/data/torus_4x4_exact.json'))['E']; big = [abs(v) / a[13] for r in t['test_4x4_values'] if r[0] == 'exact' for v in r[3:]]
    top = max(r[17] for r in t['cylinder_fits'] if r[16] in ('resolved', 'withdrawn') and r[5] == 'S' and r[0][:4] != 'spin'); new = [f'{sum(x <= 1 for x in small)} of {len(small)} values lie within their errors, the worst at {max(small):.2f}', f'The rule below gives S(8) = {a[13]:.1f} ± {a[14]:.1f} for total spin 0', f'raw S(8) grows to {b[0][8]:.1f} at {b[0][7]}, S(12) to {b[1][8]:.1f}', f'one value fails: {miss[0][3]}, by {miss[0][7]:.2f} errors' if len(miss) == 1 else 'number of misses',
           f"passes too, the worst value at {max(r[7] for r in w if r[0] == '1000/1400/2000' and r[3][0] != 'E'):.2f}", f'With a first weight of {miss[0][1]:.1e}', f'misses in {sum(x > 1 for x in narrow)} of the {len(narrow)} windows of the table, by up to {max(narrow):.1f} errors. A second 4x4 run with other sizes ({st[0]["states"]}, {st[1]["states"]} and {st[2]["states"]} multiplets, not in the table) missed by {abs(e - ex) / o:.1f} errors.', f'{min(big):.0f} to {max(big):.0f} times larger than S(8)', f'start at {top:.1e} or less']
    o = {(r['state'], int(r['L'])): (float(r['Q']) * K, float(r['Q_err']) * K) for r in csv.DictReader(open(tables.H + '/data/tori_other.csv'))}; lc, sy = o['Loehr-Clark network', 32], o['Shang-Yang, best state', 32]
    new += [f"at L = 32 {lc[0]:.1f} ± {lc[1]:.1f} and {sy[0]:.1f} ± {sy[1]:.1f}, against {q('Pfaffian', 32)[0]:.1f} ± {q('Pfaffian', 32)[1]:.1f} for the Pfaffian state, {q('NN-GPEPS', 32)[0]:.1f} ± {q('NN-GPEPS', 32)[1]:.1f} for NN-GPEPS and {q('NN-fPEPS', 32)[0]:.1f} ± {q('NN-fPEPS', 32)[1]:.1f} for NN-fPEPS"]
    g = {(r[0], r[1], r[3]): (r[4], r[5]) for r in t['tori_other_fits']}; new += [f"to zero within {math.ceil(max(abs(v[0]) / v[1] for v in g.values()) * 10) / 10:.1f} errors in every fit", f"the Pfaffian and the Loehr-Clark state agree ({sig(inf('Pfaffian', A, '1/L'), g['Loehr-Clark network', A, '1/L']):.1f} combined errors), with 1/L² they do not ({sig(inf('Pfaffian', A, '1/L^2'), g['Loehr-Clark network', A, '1/L^2']):.1f})"]
    k = {r[0]: r for r in t['cylinder_Q']}; aq = k['cyl_16x4_A_1']; y = {r[0]: r for r in t['ring_symmetry']}; I = {(r[0], r[4]): r for r in t['cylinder_inner']}; R = json.load(open(tables.H + '/data/runs.json')); E = lambda n: R[n]['stages'][-1]['E'] / R[n]['Lx'] / R[n]['Ly']; p8 = F['cyl_16x4_P_2', 'S', 8]; far = [r for r in t['tori_S'] if r[2] == 8]; s8 = [v for r in far for v in (r[3], r[5])]
    new += [f'S(8) is zero within {p8[14]:.1f} on the periodic ring and {a[8]:.1f} at the largest size on the antiperiodic one (extrapolated {a[13]:.1f} ± {a[14]:.1f}, an estimated error)', f'The same rule gives {aq[9]:.1f} ± {aq[10]:.1f} for it on 16x4, which is only a bound: at most {aq[11]:.1f}.', 'r_c = ' + ', '.join(f"{k[n][4]:.1f}" for n in ('cyl_8x4_P_1', 'cyl_16x4_P_2', 'cyl_24x4_P_1')) + f" and {k['cyl_16x6_P_1'][4]:.1f} for 8x4, 16x4, 24x4 and 16x6",
            f"the change falls to {float(y['cyl_16x4_A_1'][5]):.0e} at {y['cyl_16x4_A_1'][4]}", f"stop at {y['cyl_16x4_A_2'][4]} and {y['cyl_16x4_A_3'][4]} and still change by {y['cyl_16x4_A_2'][5]} and {y['cyl_16x4_A_3'][5]}", f"by a factor of {I['cyl_24x4_A_1', 4][7] / I['cyl_24x4_A_1', 4][6]:.0f} at d = 4", f"the two rings differ by {E('cyl_16x4_A_1') - E('cyl_16x4_P_2'):.3f} per site at width 4 and by {E('cyl_16x6_P_1') - E('cyl_16x6_A_2'):.3f} at width 6",
            f"S(8) is at most {p8[15]:.1f}, against {min(s8):.0f} to {max(s8):.0f} for the three striped states", f"Q(r_c) is at most {aq[11]:.1f}, against {min(q(n, 32)[0] for n in ('Pfaffian', 'NN-GPEPS', 'NN-fPEPS')):.1f} to {max(q(n, 32)[0] for n in ('Pfaffian', 'NN-GPEPS', 'NN-fPEPS')):.1f} for the striped states at L = 32", f'the smallest S(8) of the striped states is {min(s8):.0f} (NN-fPEPS at L = 32)', f"go from {sy[0]:.1f} ± {sy[1]:.1f} to {q('NN-GPEPS', 32)[0]:.1f} ± {q('NN-GPEPS', 32)[1]:.1f}",
            f"At width 4 the periodic ring is lower by {R['cyl_16x4_A_1']['stages'][-1]['E'] - R['cyl_16x4_P_2']['stages'][-1]['E']:.1f} in energy ({R['cyl_16x4_P_2']['stages'][-1]['E']:.1f} against {R['cyl_16x4_A_1']['stages'][-1]['E']:.1f}, 64 sites)", f"has grown from {next(r[11] for r in t['cylinders'] if r[0] == 'torus_8x4_1' and r[5] == 1000 and r[10] == 4):.1f} to {next(r[11] for r in t['cylinders'] if r[0] == 'torus_8x4_1' and r[5] == 2000 and r[10] == 4):.1f}"]
    u, v = ({s['states']: s['E'] for s in R[n]['stages']} for n in ('cyl_24x4_A_1', 'cyl_24x4_A_2')); w = {(r[0], r[5], r[10]): r[11] for r in t['cylinders']}; dS = lambda m: {d: abs(w['cyl_24x4_A_1', m, d] - w['cyl_24x4_A_2', m, d]) for d in range(4, 13)}; h = max(dS(2000), key=dS(2000).get)
    new += [f"at 4000 the energies differ by {abs(u[4000] - v[4000]):.4f} and S(d) for d ≥ 4 by at most {max(dS(4000).values()):.1f}; at 2000 S({h}) still differs by {dS(2000)[h]:.1f}, more than"]
    x = F['cyl_8x4_A_1', 'S', 4]; new += [f'S(4) = {x[13]:.1f} ± {x[14]:.1f}, clearly not zero']
    def ends(n, m, d): z = np.load(f'{tables.H}/data/cylinders/{n}.npz'); A = field(R[n], z[f'rho_{m}'], z[f'C_{m}'], z['bonds']); L, y = R[n]['Lx'], R[n]['Ly']; return [A[p * y:(p + 1) * y, q * y:(q + 1) * y].mean() * K for p, q in ((L // 4, L // 4 + d), (3 * L // 4 - 1 - d, 3 * L // 4 - 1))]      # S(d) from rung Lx/4 and from its mirror image
    s1, s0 = ends('spin1_16x4_A', 4000, 8), ends('cyl_16x4_A_1', 4000, 8); E1, E0 = ({s['states']: s['E'] for s in R[n]['stages']} for n in ('spin1_16x4_A', 'cyl_16x4_A_1')); more = [{s['states']: s['E'] for s in R[n]['stages']} for n in ('spin1_16x4_A_review1', 'spin1_16x4_A_review2')]; d2 = sorted(e[2000] - E0[2000] for e in [E1] + more); sp = {(r[0], r[4]): r for r in t['total_spin']}; u, v = sp['spin1_16x4_A', 2000], sp['spin1_16x4_A', 4000]; g = {(r[0], r[5]): r[9] for r in t['cylinders']}
    new += [f"lies {d2[0]:.2f} higher at 2000 multiplets and {E1[4000] - E0[4000]:.2f} higher at 4000 (three starts at 2000: {d2[0]:.2f}, {d2[1]:.2f} and {d2[2]:.2f}; one at 4000;", f"(change of rho {float(y['spin1_16x4_A'][5]):.0e})", f"At 400 multiplets the first of them lies {E0[400] - more[0][400]:.3f} below our listed state with spin 0, at 2000 {d2[0]:.3f} above it", f"{s1[0]:.1f} and {s1[1]:.1f} from the two ends at 4000 multiplets, against {s0[0]:.1f} and {s0[1]:.1f} for spin 0", f"At 4000 multiplets S(8) is {s1[0]:.1f} and {s1[1]:.1f} from the two ends for spin 1, against {s0[0]:.1f} and {s0[1]:.1f} for spin 0",
            f"At 2000 multiplets spin 1 lies {u[5]:.3f} higher, but the extrapolated difference is {u[8]:.2f} ± {u[9]:.2f}. At 4000 it lies {v[5]:.3f} higher, extrapolated {v[8]:.2f} ± {v[9]:.2f}", f"from {g['spin1_16x4_A', 2000]} regions of holes at 2000 to {g['spin1_16x4_A', 4000]} at 4000", f"at most {E0[2000] - eline([s['discarded'] for s in R['cyl_16x4_A_1']['stages'][-3:]], [s['E'] for s in R['cyl_16x4_A_1']['stages'][-3:]])[0]:.4f}; it was {u[5]:.4f}", 'At d = 4 the result depends on the end: {:.1f} and {:.1f} for spin 1, {:.1f} and {:.1f} for spin 0.'.format(*ends('spin1_16x4_A', 4000, 4), *ends('cyl_16x4_A_1', 4000, 4))]
    e1, e0 = ends('spin1_8x4_A', 4000, 4), ends('cyl_8x4_A_1', 4000, 4); w = sp['spin1_8x4_A', 4000]; p, q2 = sp['spin2_16x4_A', 2000], sp['spin2_8x4_A', 2000]
    new += [f"Spin 1 lies {w[5]:.3f} higher at 4000.", f"S(4) is {e1[0]:.1f} and {e1[1]:.1f} from the two ends for spin 1, against {e0[0]:.1f} and {e0[1]:.1f} for spin 0", f"It lies {p[5]:.3f} higher on 16x4 (extrapolated {p[8]:.2f} ± {p[9]:.2f}: {p[12]}) and {q2[5]:.3f} higher on 8x4 (extrapolated {q2[8]:.2f} ± {q2[9]:.2f}: {q2[12]})"]
    part = lambda n, c: eline(*zip(*[(s['discarded'], s['E']) for s in R[n]['stages'] if s['states'] in c])); u2, v2 = part('spin2_16x4_A', (630, 1000, 2000)), part('cyl_16x4_A_1', (2000, 4000, 6000)); new += [f"the difference would be {u2[0] - v2[0]:.2f} ± {math.hypot(u2[1], v2[1]):.2f}"]
    c4 = {(r[0], r[3]): r for r in t['cylinder_4x4_windows']}; v4 = {str(r[0]): r for r in t['cylinder_4x4_values']}; bad = c4['400/630/1000', 'S(3)']; ms, me = ([r[8] for (_, k), r in c4.items() if k == q0] for q0 in ('S(3)', 'E')); wide = [float(v4[k][4]) for k in ('400', '630', '1000')]; miss = ' and '.join(f'{x:.1f}' for x in me if x > 1) + ' errors'
    new += [f"gives S(3) = {bad[4]:.1f} ± {bad[5]:.1f}, while the same run reaches {v4['3000'][5]:.1f} at 3000 and the exact value lies between {v4['exact, smallest'][5]:.1f} and {v4['exact, largest'][5]:.1f}: a miss of {bad[8]:.1f} errors", f"S(3) misses in {sum(x > 1 for x in ms)} of the {len(ms)} windows, the energy in {sum(x > 1 for x in me)}", f"Around the ring rho changes by {min(wide):.0e} to {max(wide):.0e} here, against {float(y['cyl_16x4_A_1'][5]):.0e} for the 16x4 state at 6000", f"On the antiperiodic 4x4 cylinder it misses in {sum(x > 1 for x in me)} of {len(me)} windows, by {miss}"]
    xc = json.load(open(tables.H + '/data/cylinder_4x4_A_exact.json')); new += [f"the exact ground state has total spin 0 (E = {xc['E']:.4f}; the lowest level with odd total spin is {xc['E_odd_spin']:.4f})", f"The exact ground state has ring momentum ±π/2 and is twofold degenerate (E = {xc['E']:.5f}; lowest levels with even total spin and momentum 0 and π: {xc['levels']['0']:.5f} and {xc['levels']['2']:.5f})", f"the state at 3000 still lies {v4['3000'][2] - xc['E']:.5f} above it"]
    new += cylinder_text(xc, c4, v4)
    gt, z4 = json.load(open(tables.H + '/data/torus_4x4_dmrg.json')), np.load(tables.H + '/data/cylinders/torus_4x4_1.npz'); nb4 = geometry(4, 4, 'periodic', 'periodic')[0]; r4 = z4['rho_2000']; at = lambda p: 4 * p[0] + p[1]; ix4 = {x: k for k, x in enumerate(gt['xs'])}
    def near4(dx, dy): q3 = [((x // 4, x % 4), ((x // 4 + dx) % 4, (x + dy) % 4)) for x in gt['xs']]; return sum(gt['states']['2000']['G'][ix4[at(p1)]][at(q1)] - sum(s * w3 / 16 * (r4[at(p1), at(q1)] * r4[at(i), at(j)] + r4[at(p1), at(j)] * r4[at(i), at(q1)]) for i, s in nb4[p1] for j, w3 in nb4[q1]) for p1, q1 in q3) / len(q3) * K
    new += [f"at 2000 multiplets it is {near4(1, 0):.1f} to one side along the length, {near4(3, 0):.1f} to the other and {near4(0, 1):.1f} around the ring; the mean, {next(r[3] for r in t['test_4x4_values'] if r[0] == 2000):.1f}, equals the exact {next(r[3] for r in t['test_4x4_values'] if r[0] == 'exact'):.1f}"]
    r1 = next(r for r in t['spin1_starts'] if r[:2] == ['spin1_16x4_A_review1', 2000]); new += [f"gives {r1[6]:.1f} there against {r1[5]:.1f}"]
    s2 = ends('spin2_16x4_A', 2000, 8); new += [f"from the other end the raw S(8) is {s1[1]:.1f} and {s2[1]:.1f}, larger than the {s1[0]:.1f} and {s2[0]:.1f} from this end"]
    U = lambda n: ' / '.join(f"{F[n, 'S', d][15]:.1f}" for d in (5, 6, 7, 8)); new += [f"gives {U('cyl_16x6_P_1')} at d = 5 to 8 on the periodic ring and {U('cyl_16x6_A_2')} on the antiperiodic one"]
    return new + [f"agree at L = 24 and 32 ({sig(q('Pfaffian', 24), q('NN-GPEPS', 24)):.1f} and {sig(q('Pfaffian', 32), q('NN-GPEPS', 32)):.1f} combined errors), but not at L = 16 ({sig(q('Pfaffian', 16), q('NN-GPEPS', 16)):.1f})", f'lower than both by a factor of {min(low):.1f} to {max(low):.1f}', f"agree at L = 24 ({sig(q('BCS backflow', 24), q('NN-GPEPS 6n', 24)):.1f}) and lie {min(up):.1f} to {max(up):.1f} times above",
            f"{pm('Pfaffian', A, '1/L')} (1/L), {pm('Pfaffian', A, '1/L^2')} (1/L²); without L = 16: {pm('Pfaffian', W, '1/L')} and {pm('Pfaffian', W, '1/L^2')}", f"NN-GPEPS gives {pm('NN-GPEPS', A, '1/L')} to {pm('NN-GPEPS', W, '1/L')}", f"by {inf('NN-GPEPS', A, '1/L')[0] / inf('NN-GPEPS', A, '1/L')[1]:.1f} errors only",
            f"{od(inf('NN-GPEPS', A, '1/L'))} (NN-GPEPS, striped) and {od(inf('BCS backflow', A, '1/L'))} (BCS backflow) agree within {sig(inf('NN-GPEPS', A, '1/L'), inf('BCS backflow', A, '1/L')):.1f} combined errors", f"{od(inf('NN-GPEPS 6n', A, '1/L'))} (NN-GPEPS, weakly modulated) do not agree ({sig(inf('NN-GPEPS', A, '1/L'), inf('NN-GPEPS 6n', A, '1/L')):.1f})", f"it is {sig(inf('Pfaffian', A, '1/L'), (28.9, 10.2)):.1f} combined errors above the 1/L fit of the Pfaffian state"]
def numbers(tables, t, text):                                                                        # numbers of the text outside the tables that are not in a sentence of prose(); sentences that are missing
    for a in re.findall(r'<!-- ([^>]*?) -->', text): text = re.sub(f'<!-- {a} -->.*?<!-- end {a} -->', '', text, flags=re.S) if not a.startswith('end') else text
    missing = []
    for m in sorted(prose(tables, t), key=len, reverse=True):
        if m not in text: missing.append(m)
        text = text.replace(m, ' ')
    return re.findall(r'-?\d[\d.,]*\d|-?\d', text), missing
REST = '15 8 -0.2 1 8 4 6 4 4 12 32 10 -5 4 0 16 4 8 8 0 1 1 8 1 3.4 4 4 8 1.1 8 1000 4000 6000 2000 24 4 1.5 1 0 0 1 1 4 2 4 6 1 6 3 4 10 1 8 4 4 14 0 1 2 8 1 8 4 16 4 16 4 8 0 16 4 1 2000 0 3 2 4000 2000 1 8 8 4 2 2000 1 16 4 4 0 3 2 0 0 2000 4000 6000 1 16 4 0.009 16 4 0.0045 8 4 1 2000 4000 1 16 4 2 0 8 1 630 1000 4 1 1 2 16 4 1 2 0 2000 0.0064 4 8 1.5 0 4 4 4 4 16 4 4 4 4 4 1 400 1.7 -04 1 2 0,1 1.8 -04 3.1 -05 16 4 1.6 -04 3.8 -05 1 1.8 -04 630 1 8 16 4 10.0 3.4 4 4 8 16 4 2.8 1,2 2,2 16 4 16 64 4 4 14 0 3 3 400 630 1000 1.7 -04 3 1000 1500 3 16 4 16 4 3.4 1 7 11 21 32 2 8 8 10.9 1.3 6.0 1.3 6 32 0.0003 -0.74543 4 -0.74569 1 8 8 0.004 3 1 1 4 0.022 1 1 1 0.019 4 0.011 3 0.017 3 1 5 4 1 2 5 16 4 24 4 0 16 4 5 8 1 8 6 6 4 8 0.1 8000 24 -0.74658 0.0007 0.0016 0.0026 1 4 2 1 -1 1 16 2610.30321 2 4 4 -1 -4 1 0 2 2.6 1 2.5 1 16 4 4 6.4 24 4 0 18 0.9989 4 12 1 6 8000 4000 8 4 4 12 4 12 23 16 4 8 4 500 12 8000 -6 4000 24 4 4 4 1.8 -04 1 16 4 2 1 -04 0.4 1.3 4 1 5 24 4 4 5 1 7 16 4 0.1 8 16 4 6 24 4 8 4 1 -04 4 3 -4 2020 -0.25 4 2024 4 2 4 4 8 4 2 -04 2000 4 2.4 5.2 6 2608.12465 32 21 8 8 5 0.1 16 2604.21978 8 8 1 2024 0.017 3 28.9 10.2 4 1.0 1.2 4 8 10.0 3.4 16 4 6 6 6 8 2024 2303.08376 4 2019 2020 2 033073 4 -0.25 2020 102 041106 4 -0.25 2024 109 085121 6 12 2026 2511.18644 8 -0.25 12 1.1 1.5 1 8 32 8 4 24 4 16 6 0 16 6 0.42 2000 16 4 2000 4 6 4000 4 4 4 4 1,2 2,2 38 1.02 4 4 44 3 24 4 84 165,250,400,530,630,1000,2000 2 44 4 4 8 4 4 4 4 44 44 4 4 4 4 16 6 2 10 2 1000 16 6 0.0044 0.11 0.40 1.26 0.0434 0.0425 5.6 4 4 4 4 2 1 16 4 1 2 4 4 4 4 2 -13 5 -10 2026 2026 2026 2026 2024 4 2020 2'.split()       # numbers of the text that are not computed here: printed values of papers, rules, sizes, references
def fours(x, X, r, H, rd, near, fail):                                                                # the DMRG states of the 4x4 torus against the exact one, with the rules for S and for the energy
    g = json.load(open(H + '/data/torus_4x4_dmrg.json')); z = np.load(H + '/data/cylinders/torus_4x4_1.npz'); nb, _, _ = geometry(4, 4, 'periodic', 'periodic'); at = lambda p: 4 * p[0] + p[1]; ix = {frozenset((int(i), int(j))): n for n, (i, j, _) in enumerate(z['bonds'])}
    names = {'C(0,1)': [(0, 1), (0, 3), (1, 0), (3, 0)], 'C(1,1)': [(1, 1), (1, 3), (3, 1), (3, 3)], 'C(0,2)': [(0, 2), (2, 0)], 'C(1,2)': [(1, 2), (3, 2), (2, 1), (2, 3)], 'C(2,2)': [(2, 2)], 'S(1)': [(1, j) for j in range(4)], 'S(2)': [(2, j) for j in range(4)]}
    ex = {k: sum(X[d] for d in v) / len(v) for k, v in names.items()}; st = [s for s in r['stages'] if s['converged'] and str(s['states']) in g['states']]; V = []; raw = {t['states']: t for t in rd('test_4x4_values')}; win = {(t['window'], t['quantity']): t for t in rd('test_4x4_windows')}
    if len(st) != sum(s['converged'] for s in r['stages']): fail('4x4 test: a converged size is missing')
    for s in st:
        q = g['states'][str(s['states'])]; rho, C = z[f"rho_{s['states']}"], z[f"C_{s['states']}"]; D = {}; far = 0.
        if abs(q['E'] - s['E_state']) > 1e-6 or abs(q['norm'] - 1) > 1e-6: fail(f"4x4 test {s['states']}: the full vector does not have the energy or norm of the state")
        for m, a in enumerate(g['xs']):
            p = divmod(a, 4)
            for d in X:
                b = ((p[0] + d[0]) % 4, (p[1] + d[1]) % 4); D[a, d] = q['G'][m][at(b)] - sum(u * v / 16 * (rho[a, at(b)] * rho[at(p1), at(q1)] + rho[a, at(q1)] * rho[at(p1), at(b)]) for p1, u in nb[p] for q1, v in nb[b])
                if min(d[0], 4 - d[0]) + min(d[1], 4 - d[1]) > 2: far = max(far, abs(q['G'][m][at(b)] - sum(u * v / 16 * C[ix[frozenset((a, at(p1)))], ix[frozenset((at(b), at(q1)))]] for p1, u in nb[p] for q1, v in nb[b])))
        if not far < 1e-7: fail(f"4x4 test {s['states']}: C(1,2) or C(2,2) of the full vector and of the pair matrix differ by {far:.1e}")
        V.append({k: sum(D[a, d] for a in g['xs'] for d in v) / len(v) / len(g['xs']) for k, v in names.items()}); t = raw.pop(str(s['states']))
        if not near(float(t['E_state']), s['E_state'], 1e-9) or not all(near(float(t[k.replace('(', '').replace(')', '').replace(',', '')]), v * K, 2e-4) for k, v in V[-1].items()): fail(f"4x4 test {s['states']}: values differ")
    t = raw.pop('exact')
    if raw or not all(near(float(t[k.replace('(', '').replace(')', '').replace(',', '')]), v * K, 2e-4) for k, v in ex.items()): fail('4x4 test: exact values differ')
    for i in range(len(st) - 2):
        w = [s['discarded'] for s in st[i:i + 3]]; n = '/'.join(str(s['states']) for s in st[i:i + 3]); e = eline(w, [s['E'] for s in st[i:i + 3]]); rows = {'E': (e[0], e[1], x['E'], 1.), 'E, narrow error': (e[0], e[2], x['E'], 1.)}
        for k in names: y = [v[k] for v in V[i:i + 3]]; l, c = lsq(w, y, 1), lsq(w, y, 2); rows[k] = (l if abs(l) >= abs(c) else c, 2.5 * (max(y[-1], l, c) - min(y[-1], l, c)) + 1e-5, ex[k], K)
        for k, (v, er, y, f) in rows.items():
            t = win.pop((n, k), None)
            if t is None or not (near(float(t['value']), v * f, 2e-3) and near(float(t['error']), er * f, 2e-3) and near(float(t['miss_over_error']), abs(v - y) / er, 2e-3)): fail(f'4x4 test, window {n}, {k}: differs')
    if win: fail('4x4 test: rows without data')
RUNS = {'cyl_8x4_P_1': [165, 250, 400, 630, 1000, 2000], 'cyl_8x4_A_1': [165, 250, 400, 630, 1000, 2000, 4000], 'cyl_16x4_P_1': [500, 1000, 2000], 'cyl_16x4_P_2': [165, 250, 400, 530, 630, 1000, 2000], 'cyl_24x4_P_1': [165, 250, 400, 530, 630, 1000, 2000], 'cyl_24x4_P_2': [165, 250, 400, 530, 630, 1000], 'cyl_16x4_A_1': [165, 250, 400, 630, 1000, 2000, 4000, 6000], 'cyl_16x4_A_2': [165, 250, 400, 630, 1000, 2000], 'cyl_16x4_A_3': [165, 250, 400, 630, 1000], 'cyl_24x4_A_1': [165, 250, 400, 630, 1000, 2000, 4000], 'cyl_24x4_A_2': [165, 250, 400, 630, 1000, 2000, 4000], 'cyl_16x6_P_1': [1000, 2000, 4000], 'cyl_16x6_P_2': [1000, 2000, 4000], 'cyl_16x6_P_block2': [500, 1000], 'cyl_16x6_A_1': [250, 500, 1000, 2000], 'cyl_16x6_A_2': [250, 500, 1000, 2000, 4000], 'spin1_16x4_A': [165, 250, 400, 630, 1000, 2000, 4000], 'spin1_16x4_A_review1': [165, 250, 400, 630, 1000, 2000], 'spin1_16x4_A_review2': [165, 250, 400, 630, 1000, 2000], 'spin1_16x4_P': [165, 250, 400, 630, 1000, 2000], 'spin1_8x4_A': [165, 250, 400, 630, 1000, 2000, 4000], 'spin1_8x4_P': [165, 250, 400, 630, 1000, 2000], 'spin2_16x4_A': [165, 250, 400, 630, 1000, 2000], 'spin2_8x4_A': [165, 250, 400, 630, 1000, 2000], 'swap_16x4_A': [2000], 'swap_16x4_P': [2000], 'cyl_4x4_A_1': [165, 250, 400, 630, 1000, 1500, 2000, 3000], 'torus_8x4_1': [250, 500, 1000, 2000], 'torus_8x4_2': [250, 500, 1000], 'torus_4x4_1': [165, 250, 400, 630, 1000, 1400, 2000, 3000, 4000], 'torus_4x4_2': [250, 500, 1000]}
def finite(x, where, fail):                                                                          # every number of a JSON file
    if isinstance(x, dict): [finite(v, f'{where}/{k}', fail) for k, v in x.items()]
    elif isinstance(x, list): [finite(v, where, fail) for v in x]
    elif isinstance(x, float) and not math.isfinite(x): fail(f'{where}: not a finite number')
def inputs(H, fail):                                                                                 # False if the data cannot be used at all
    bad = []; f = lambda m: (bad.append(m), fail(m)); runs = json.load(open(H + '/data/runs.json'))
    if {n: [s['states'] for s in r['stages']] for n, r in runs.items()} != RUNS: f('runs.json: runs or sizes are not those of the list in check.py')
    for n in ('runs', 'torus_4x4_exact', 'torus_4x4_dmrg', 'cylinder_4x4_A_exact'): finite(json.load(open(f'{H}/data/{n}.json')), n, f)
    for n in runs if not bad else []:
        z = np.load(f'{H}/data/cylinders/{n}.npz'); B = np.sort(z['bonds'][:, :2].astype(int), 1); apart = (B[:, 1][:, None] < B[:, 0][None]) | (B[:, 1][None] < B[:, 0][:, None])
        if set(z.files) != {'bonds'} | {f'{q}_{k}' for q in ('rho', 'C') for k in RUNS[n]}: f(f'{n}: matrices missing or not expected')
        elif not all(np.isfinite(z[f'rho_{k}']).all() and np.isfinite(z[f'C_{k}'][apart]).all() and np.isnan(z[f'C_{k}'][~apart]).all() for k in RUNS[n]): f(f'{n}: a matrix holds numbers that are not finite')
    m = np.load(H + '/data/tori_maps.npz')
    if set(m.files) != {q + a for q in ('Cp_', 'err_') for a in ('NN-GPEPS_16', 'NN-GPEPS_24', 'NN-GPEPS_32', 'NN-fPEPS_16', 'NN-fPEPS_32', 'Pfaffian_16', 'Pfaffian_24', 'Pfaffian_32')} or not all(np.isfinite(m[k]).all() for k in m.files): f('tori_maps.npz: maps missing or not finite')
    for n, k in (('tori_published', 'state L'), ('tori_other', 'state L')):
        rows = list(csv.DictReader(open(f'{H}/data/{n}.csv'))); keys = [tuple(r[c] for c in k.split()) for r in rows]
        if len(set(keys)) != len(keys) or not all(math.isfinite(float(r[c])) for r in rows for c in ('Q', 'Q_err')): f(f'{n}.csv: double rows or numbers that are not finite')
    return not bad
def bulk(name, r, z, st, rd, near, fail, groups, open_spin):                                                    # Q(r_c), averages over reference rungs, symmetry around the ring
    Lx, Ly, N = r['Lx'], r['Ly'], r['Lx'] * r['Ly']; X = [field(r, z[f"rho_{s['states']}"], z[f"C_{s['states']}"], z['bonds']) for s in st]; dist = lambda i, j: math.hypot(i // Ly - j // Ly, min((i - j) % Ly, (j - i) % Ly)); D = np.array([[dist(i, j) for j in range(N)] for i in range(N)]); rc = D.max() / 2; far = D > rc - 1e-9; w = [s['discarded'] for s in st]
    lab = lambda v, er, up: 'unresolved, pattern changes' if len({groups(z[f"rho_{s['states']}"], Ly) for s in st[-3:]}) > 1 else 'unresolved, weight rises' if not w[-3] > w[-2] > w[-1] else 'unresolved' if len(st) < 4 or Ly == 6 and st[-1]['states'] < 8000 else ('zero within the error' if abs(v) <= er else 'resolved') if er <= 4e-5 else 'bound' if up <= 1.2e-4 else 'unresolved'
    shown = lambda s: 'withdrawn' if s == 'resolved' and open_spin else s
    def same(t, y, what):
        l, q = lsq(w[-3:], y[-3:], 1), lsq(w[-3:], y[-3:], 2); h = max(y[-1], l, q) - min(y[-1], l, q); v = l if abs(l) >= abs(q) else q; er = 2.5 * h + 1e-5; up = max(abs(y[-1]), abs(l), abs(q)) + h + 1e-5
        if not all(near(float(t[k]), x * K, 2e-3 + 1e-6 * abs(x * K)) for k, x in zip(('raw', 'lin3', 'quad3', 'value', 'error', 'upper'), (y[-1], l, q, v, er, up))) or t['label'] != shown(lab(v, er, up)): fail(f'{name}: {what} differs')
    y = [x[far].sum() / far.sum() for x in X]; t = {int(a['states']): a for a in rd('cylinder_Q_sizes') if a['run'] == name}
    if set(t) != {s['states'] for s in st} or not all(near(float(t[s['states']]['Q']), v * K, 1e-3) and near(float(t[s['states']]['r_c']), rc, 1e-3) for s, v in zip(st, y)): fail(f'{name}: Q(r_c) differs')
    A = [np.array([[x[a * Ly:(a + 1) * Ly, b * Ly:(b + 1) * Ly].sum() / Ly**2 for b in range(Lx)] for a in range(Lx)]) for x in X]; rho = z[f"rho_{st[-1]['states']}"]; seam = -1 if r['ring'] == 'antiperiodic' else 1; up1 = lambda i: (i // Ly * Ly + (i + 1) % Ly, seam if i % Ly == Ly - 1 else 1)
    t = [a for a in rd('ring_symmetry') if a['run'] == name]; shift = max(abs(rho[up1(i)[0], up1(j)[0]] * up1(i)[1] * up1(j)[1] - rho[i, j]) for i in range(N) for j in range(N)); n = 2 * np.diag(rho); spread = max(max(n[a * Ly:(a + 1) * Ly]) - min(n[a * Ly:(a + 1) * Ly]) for a in range(Lx)); d = Lx // 2; c = [X[-1][Lx // 4 * Ly + i, (Lx // 4 + d) * Ly:(Lx // 4 + d + 1) * Ly].mean() * K for i in range(Ly)]
    if len(t) != 1 or not (abs(float(t[0]['rho_shift']) / shift - 1) < .06 and abs(float(t[0]['density_spread']) / spread - 1) < .06 and near(float(t[0]['C_smallest']), min(c), 1e-3) and near(float(t[0]['C_largest']), max(c), 1e-3)): fail(f'{name}: symmetry around the ring differs')
    if len(st) < 3 or 'block2' in name: return
    t = [a for a in rd('cylinder_Q') if a['run'] == name]; same(t[0], y, 'fit of Q(r_c)') if len(t) == 1 else fail(f'{name}: fit of Q(r_c) missing'); t = {int(a['d']): a for a in rd('cylinder_inner') if a['run'] == name}
    if set(t) != set(range(4, Lx // 2 + 1)): fail(f'{name}: distances of the inner rungs'); return
    for d, a in t.items():
        ref = [x for x in range(Lx) if x >= Lx // 4 - 1 and x + d <= Lx - Lx // 4]; e = [A[-1][x, x + d] * K for x in ref]; same(a, [sum(m[x, x + d] for x in ref) / len(ref) for m in A], f'mean over the reference rungs, d={d},')
        if not (near(float(a['smallest']), min(e), 1e-3) and near(float(a['largest']), max(e), 1e-3) and int(a['rungs']) == len(ref)): fail(f'{name} d={d}: range over the reference rungs')
def around(rho, Ly, seam):                                                                           # largest change of rho when all sites move by one around the ring
    N = len(rho); up = [(i // Ly * Ly + (i + 1) % Ly, seam if i % Ly == Ly - 1 else 1) for i in range(N)]; return max(abs(rho[up[i][0], up[j][0]] * up[i][1] * up[j][1] - rho[i, j]) for i in range(N) for j in range(N))
def short_cylinder(H, r, rd, near, fail, groups):                                                    # the antiperiodic 4x4 cylinder: DMRG states against the two exact ground states, rules for S and for the energy
    x = json.load(open(H + '/data/cylinder_4x4_A_exact.json')); z = np.load(H + '/data/cylinders/cyl_4x4_A_1.npz'); nb, _, T = geometry(4, 4, 'antiperiodic', 'open'); a, b, G = (np.array(x[k]) for k in ('rho11', 'rho12', 'G')); at = lambda p: 4 * p[0] + p[1]; say = lambda m: fail('4x4 cylinder: ' + m)
    up = [(i // 4 * 4 + (i + 1) % 4, -1 if i % 4 == 3 else 1) for i in range(16)]; c = np.array([[a[up[i][0], up[j][0]] * up[i][1] * up[j][1] for j in range(16)] for i in range(16)])
    def S3(rho): return sum(G[at(p), at(q)] - sum(s * t / 16 * (rho[at(p), at(q)] * rho[at(u), at(v)] + rho[at(p), at(v)] * rho[at(u), at(q)]) for u, s in nb[p] for v, t in nb[q]) for p in nb if p[0] == 0 for q in nb if q[0] == 3) / 16
    mix = lambda t: math.cos(t)**2 * a + math.sin(t)**2 * c + math.sin(t) * math.cos(t) * (b + b.T); y = [S3(mix(math.pi * k / 60)) for k in range(60)]; h = [2 / 60 * sum(v * f(4 * math.pi * k * m / 120) for k, v in enumerate(y)) for m in (1, 2) for f in (math.cos, math.sin)]; m0 = sum(y) / 60      # S(3) of cos t v + sin t u is a sum of the waves 1, 2t and 4t
    y = [m0 + h[0] * math.cos(2 * t) + h[1] * math.sin(2 * t) + h[2] * math.cos(4 * t) + h[3] * math.sin(4 * t) for t in np.linspace(0, math.pi, 2001)]; ends = min(y), max(y); docc = (x['E'] - 2 * float((T * a).sum())) / 128
    if (r['Lx'], r['Ly'], r['ring'], r['length'], r['spin']) != (4, 4, 'antiperiodic', 'open', 0): say('parameters')
    if x['residual'] > 1e-5 or abs(np.trace(a) - 7) > 1e-8 or abs(np.trace(b)) > 1e-7 or abs(a - a.T).max() > 1e-8 or abs(G - G.T).max() > 1e-6 or not .02 < docc < .08 or min(np.linalg.eigvalsh(mix(t)).min() for t in (0, .5, 1, 1.5)) < -1e-7: say('exact states: residual, particle number, symmetry or occupations')
    mir = [(3 - i // 4) * 4 + i % 4 for i in range(16)]; ring = [p for p, _ in up]; g = np.array([s for _, s in up]); move = lambda q, w: q[np.ix_(ring, ring)] * w
    if max(abs(q - q[np.ix_(mir, mir)]).max() for q in (a, b, G)) > 1e-6 or abs(move(c, np.outer(g, g)) - a).max() > 1e-6 or abs(move(b, np.outer(g, g)) + b.T).max() > 1e-6 or abs(move(move(G, 1), 1) - G).max() > 1e-6: say('exact states: symmetry along the length or around the ring')
    if abs(x['S2']) > 1e-6 or abs(x['levels']['1'] - x['E']) > 1e-7 or not x['E'] < min(x['levels']['0'], x['levels']['2'], x['E_odd_spin']) - 1e-4: say('exact states: total spin or order of the levels')
    st = [s for s in r['stages'] if s['converged']]; raw = {t['states']: t for t in rd('cylinder_4x4_values')}; win = {(t['window'], t['quantity']): t for t in rd('cylinder_4x4_windows')}; V = []
    if min(s['E_state'] for s in st) < x['E'] - 1e-7: say('a DMRG state lies below the exact energy')
    for s in st:
        q = z[f"rho_{s['states']}"]; v = field(r, q, z[f"C_{s['states']}"], z['bonds'])[:4, 12:].sum() / 16; V.append(v); t = raw.pop(str(s['states']), None)
        if t is None or not (near(float(t['S3']), v * K, 2e-4) and near(float(t['E']), s['E'], 1e-9) and int(t['regions']) == groups(q, 4) and abs(float(t['rho_shift']) / around(q, 4, -1) - 1) < .06): say(f"values of {s['states']} differ")
    for n, v in (('mean of both states', S3((a + c) / 2)), ('smallest', ends[0]), ('largest', ends[1])):
        t = raw.pop('exact, ' + n, None)
        if t is None or not (near(float(t['S3']), v * K, 1e-2) and near(float(t['E']), x['E'], 1e-9) and int(t['regions']) == groups((a + c) / 2, 4)): say(f'exact value, {n}, differs')
    for i in range(len(st) - 2):
        w = [s['discarded'] for s in st[i:i + 3]]; n = '/'.join(str(s['states']) for s in st[i:i + 3]); e = eline(w, [s['E'] for s in st[i:i + 3]]); y = V[i:i + 3]; l, q = lsq(w, y, 1), lsq(w, y, 2)
        for k, v, er, (u0, u1), f in (('E', e[0], e[1], (x['E'],) * 2, 1.), ('S(3)', l if abs(l) >= abs(q) else q, 2.5 * (max(y[-1], l, q) - min(y[-1], l, q)) + 1e-5, ends, K)):
            t = win.pop((n, k), None); miss = 0. if u0 <= v <= u1 else min(abs(v - u0), abs(v - u1)) / er
            if t is None or not (near(float(t['value']), v * f, 2e-3) and near(float(t['error']), er * f, 2e-3) and near(float(t['miss_over_error']), miss, 5e-3) and near(float(t['exact_low']), u0 * f, 1e-2) and near(float(t['exact_high']), u1 * f, 1e-2)): say(f'window {n}, {k}: differs')
    if raw or win: say('rows without data')
LEVELS = {}
def levels(Lx, Ly, ring):                                                                            # exact lowest energy for total spin 0, 1, 2 with 3 + 3 electrons on 8 sites, dense matrices of determinants
    if (Lx, Ly, ring) in LEVELS: return LEVELS[Lx, Ly, ring]
    T = geometry(Lx, Ly, ring, 'open')[2]; w = []
    for a, b in ((3, 3), (4, 2), (5, 1), (6, 0)):
        h, occ = [], []
        for n in (a, b):
            B = [s for s in range(256) if bin(s).count('1') == n]; ix = {s: k for k, s in enumerate(B)}; M = np.zeros((len(B),) * 2)
            for s in B:
                for j in range(8):
                    for i in range(8):
                        if T[i, j] and s >> j & 1 and not s >> i & 1: lo, hi = min(i, j), max(i, j); M[ix[s ^ 1 << j | 1 << i], ix[s]] += T[i, j] * (-1) ** sum(s >> k & 1 for k in range(lo + 1, hi))
            h.append(M); occ.append(np.array([[s >> k & 1 for k in range(8)] for s in B], float))
        w.append(np.linalg.eigvalsh(np.kron(h[0], np.eye(len(h[1]))) + np.kron(np.eye(len(h[0])), h[1]) + 8 * np.diag((occ[0] @ occ[1].T).ravel())))
    LEVELS[Lx, Ly, ring] = [next(e for e in w[S] if abs(w[S + 1] - e).min() > 1e-8) for S in (0, 1, 2)]; return LEVELS[Lx, Ly, ring]
def small(H, fail):                                                                                  # data/small_clusters.csv against levels(); 3x4 only for the size of the differences
    rows = {(int(r['Lx']), int(r['Ly']), r['ring'], int(r['spin'])): r for r in csv.DictReader(open(H + '/data/small_clusters.csv'))}; both = ('periodic', 'antiperiodic')
    if set(rows) != {(x, y, g, S) for x, y in ((4, 2), (2, 4)) for g in both for S in (0, 1, 2)} | {(3, 4, g, S) for g in both for S in (0, 1)}: fail('small clusters: rows missing or not expected'); return
    for (x, y, g, S), r in rows.items():
        e, d = float(r['E_exact']), float(r['E_DMRG'])
        if not -1e-7 < d - e < 1e-5 or any(not float(r[k] or 0) < 1e-5 for k in ('largest_pair_difference', 'largest_rho_difference')): fail(f'small clusters {x}x{y} {g} spin {S}: DMRG and exact value differ')
        if x * y == 8 and abs(levels(x, y, g)[S] - e) > 1e-7: fail(f'small clusters {x}x{y} {g} spin {S}: exact energy differs')
def compare(runs, H, rd, fail, groups):                                                              # total spin against spin 0, exchanged starts: energies, regions and outcomes from the raw data
    base = {('16', 'antiperiodic'): 'cyl_16x4_A_1', ('16', 'periodic'): 'cyl_16x4_P_2', ('8', 'antiperiodic'): 'cyl_8x4_A_1', ('8', 'periodic'): 'cyl_8x4_P_1'}; want = {'total_spin': {n for n in runs if n.startswith('spin')}, 'exchanged_starts': {n for n in runs if n.startswith('swap')}}; close = lambda a, b: abs(float(a) - b) <= 1.01e-4
    for k, names in want.items():
        key = [(r['run'], int(r['states'])) for r in rd(k)]; full = {(n, s['states']) for n in names for s in runs[n]['stages'] if s['converged'] and s['states'] >= 2000 and any(y['states'] == s['states'] and y['converged'] for y in runs[base[str(runs[n]['Lx']), runs[n]['ring']]]['stages'])}
        if set(key) != full or len(key) != len(full) or {n for n, _ in full} != names: fail(f'{k}: runs or sizes missing')
    last = {}
    for r in rd('total_spin'):
        a, b = runs[r['run']], runs[base[r['Lx'], r['ring']]]; lim = 1e-4 * a['Lx'] * a['Ly'] * 1.40625; A, B = ({s['states']: (s['discarded'], s['E']) for s in q['stages'] if s['converged']} for q in (a, b)); m = [k for k in sorted(A) if k in B and k <= int(r['states'])][-3:]; (u, eu, _), (v, ev, _) = (eline([q[k][0] for k in m], [q[k][1] for k in m]) for q in (A, B)); d, e, h = A[m[-1]][1] - B[m[-1]][1], u - v, math.sqrt(eu**2 + ev**2)
        ok = []
        for q, e_ in ((r['run'], A), (base[r['Lx'], r['ring']], B)): z = np.load(f"{H}/data/cylinders/{q}.npz"); ok.append(len({groups(z[f'rho_{k}'], 4) for k in m}) == 1 and e_[m[0]][0] > e_[m[1]][0] > e_[m[2]][0])      # one pattern and falling weights in both states
        word = 'undecided' if not all(ok) else 'lower' if d < -lim and e < -h else 'higher' if d > lim and e > h else 'undecided'
        if (a['ring'], str(a['Lx'])) != (r['ring'], r['Lx']) or a['spin'] != int(r['spin']) or a['spin'] < 1 or b['spin'] or int(r['states']) != m[-1] or r['sizes'] != '/'.join(map(str, m)) or not (close(r['dE'], d) and abs(float(r['err']) - lim) < 1e-9 and close(r['dE_extrapolated'], e) and close(r['err_extrapolated'], h)) or [r['valid'], r['valid_spin0']] != [('no', 'yes')[k] for k in ok] or r['outcome'] != word: fail(f"{r['run']}: comparison with spin 0 differs")
        if r['run'] not in last or int(r['states']) > last[r['run']][0]: last[r['run']] = int(r['states']), (r['Lx'], r['ring']), word
    for r in rd('exchanged_starts'):
        n, b = r['run'], base['16', r['ring']]; x = runs[n]['stages'][-1]; m = x['states']; y = next(s for s in runs[b]['stages'] if s['states'] == m); z, w = (np.load(f'{H}/data/cylinders/{q}.npz') for q in (n, b)); g = [groups(q[f'rho_{m}'], 4) for q in (z, w)]; cx, cy = (curves(runs[q], f[f'rho_{m}'], f[f'C_{m}'], f['bonds']) for q, f in ((n, z), (b, w))); far = max(abs(cx[d][0] - cy[d][0]) for d in range(4, 9)) * K; d = x['E'] - y['E']
        if not x['converged']: word = 'not converged'
        elif d < -.0064: word = 'lower'
        elif d > .0064: word = 'no reading' if g[0] == g[1] else 'higher, other pattern'
        else: word = 'undecided' if g[0] != g[1] else 'one state' if far <= 1.5 else 'no reading'
        if runs[n]['ring'] != r['ring'] or int(r['states']) != m or [int(r['regions']), int(r['regions_listed'])] != g or not (close(r['E'], x['E']) and close(r['E_listed'], y['E']) and close(r['dE'], d) and abs(float(r['largest_change_of_S']) - far) < 2e-3) or r['outcome'] != word: fail(f'{n}: comparison of the starts differs')
    names = [n for n in runs if n.startswith('spin1_16x4_A')]; rows = {(r['run'], int(r['states'])): r for r in rd('spin1_starts')}; zero = {s['states']: s['E'] for s in runs['cyl_16x4_A_1']['stages']}
    if set(rows) != {(n, k) for n in names for k in RUNS[n]} or len(rows) != len(rd('spin1_starts')): fail('spin1_starts: rows missing or not expected')
    for n in names:
        z = np.load(f'{H}/data/cylinders/{n}.npz'); q = runs[n]
        if (n[-7:-1] == 'review') != (q.get('by') == 'reviewing agent') or q['ring'] != 'antiperiodic' or q['spin'] != 1: fail(f'{n}: origin, ring or spin')
        for s in q['stages']:
            t = rows.get((n, s['states'])); X = field(q, z[f"rho_{s['states']}"], z[f"C_{s['states']}"], z['bonds'])
            if t is None or not (close(t['E'], s['E']) and close(t['dE'], s['E'] - zero[s['states']]) and int(t['regions']) == groups(z[f"rho_{s['states']}"], 4) and abs(float(t['S8']) - X[16:20, 48:52].mean() * K) < 1e-3 and abs(float(t['S8_other_end']) - X[12:16, 44:48].mean() * K) < 1e-3 and abs(float(t['rho_shift']) / around(z[f"rho_{s['states']}"], 4, -1) - 1) < .06): fail(f"{n} {s['states']}: row of spin1_starts differs")
    return {w[1] for w in last.values() if w[2] != 'higher'}
def check(H, say=print):
    bad, energies = [], []; fail = lambda m: bad.append(m); cache = {}; rd = lambda n: cache[n] if n in cache else cache.setdefault(n, list(csv.DictReader(open(f'{H}/tables/{n}.csv'))))
    if not inputs(H, fail): return bad
    runs = json.load(open(H + '/data/runs.json')); tab = {}; seen = 0
    for r in rd('cylinders'): tab[r['run'], int(r['states']), int(r['d'])] = r
    fits = {(r['run'], r['quantity'], int(r['d'])): r for r in rd('cylinder_fits')}; near = lambda a, b, tol: (math.isnan(a) and math.isnan(b)) or abs(a - b) <= tol
    def groups(rho, Ly):
        h = [1 - 2 * sum(rho[x * Ly + y, x * Ly + y] for y in range(Ly)) / Ly for x in range(len(rho) // Ly)]; m = sum(h) / len(h); return sum(h[x] > m and (x == 0 or h[x - 1] <= m) for x in range(len(h)))
    left = compare(runs, H, rd, fail, groups); small(H, fail); short_cylinder(H, runs['cyl_4x4_A_1'], rd, near, fail, groups)
    for name, r in runs.items():
        z = np.load(f'{H}/data/cylinders/{name}.npz'); Lx, Ly, N = r['Lx'], r['Ly'], r['Lx'] * r['Ly']; _, bonds, T = geometry(Lx, Ly, r['ring'], r['length']); st = r['stages']; cv = []
        if (r['U'], r['tp']) != (8., -.2) or r['electrons'] * 8 != 7 * N: fail(f'{name}: parameters')
        if {(int(i), int(j)): int(s) for i, j, s in z['bonds']} != bonds: fail(f'{name}: bond list')
        for a, b in zip(st, st[1:]):
            same = groups(z[f"rho_{a['states']}"], Ly) == groups(z[f"rho_{b['states']}"], Ly)              # the weight may rise only where the pattern of holes changes, and in one run of the reviewing agent
            if not (a['states'] < b['states'] and a['E'] > b['E'] and (a['discarded'] > b['discarded'] or not same or (name, b['states']) == ('spin1_16x4_A_review2', 1000))): fail(f"{name}: energy or discarded weight not falling at {b['states']}")
        for s in st:
            rho, C = z[f"rho_{s['states']}"], z[f"C_{s['states']}"]; w = np.linalg.eigvalsh(rho); docc = ((s['E_state'] or s['E']) - 2 * float((T * rho).sum())) / 8 / N
            if abs(rho - rho.T).max() > 1e-9 or abs(2 * np.trace(rho) - r['electrons']) > 1e-6: fail(f"{name} {s['states']}: particle number or symmetry of rho")
            if w.min() < -1e-7 or w.max() > 1 + 1e-7: fail(f"{name} {s['states']}: occupation outside 0 to 1")
            if not .02 < docc < .08: fail(f"{name} {s['states']}: energy and rho give {docc:.3f} doubly occupied sites per site")
            if np.nanmax(abs(C - C.T)) > 1e-9: fail(f"{name} {s['states']}: pair matrix not symmetric")
            c = curves(r, rho, C, z['bonds']); cv.append(c)
            for d, v in c.items():
                t = tab.pop((name, s['states'], d), None); seen += 1
                if t is None: fail(f"{name} {s['states']} d={d}: missing in the table"); continue
                if not all(near(float(t[k]), x * K, 6e-5) for k, x in zip(('S', 'pi', 'equal', 'shifted'), v)): fail(f"{name} {s['states']} d={d}: table and data differ")
                if (float(t['E']), float(t['discarded']), t['converged'], int(t['regions'])) != (s['E'], s['discarded'], str(s['converged']), groups(rho, Ly)): fail(f"{name} {s['states']}: energy row differs")
        for k, s in enumerate(st):                                                                   # "converged": the last full sweep changes E by at most 1e-4 per site and S(d) by at most a third of the spread of the fits before it
            L = s['last_sweep']; w = [q['discarded'] for q in st[:k]]; lim = 1.3e-5 if k < 3 else max([4e-6] + [(max(v[-1], a, b) - min(v[-1], a, b)) / 3 for d in cv[0] if d >= 4 for v in [[c[d][0] for c in cv[:k]]] for a, b in [(lsq(w[-3:], v[-3:], 1), lsq(w[-3:], v[-3:], 2))]])
            if s['converged'] and L and r['length'] == 'open' and 'block2' not in name and not (L['E'] <= 1e-4 * N and L['S0'] <= 1.001 * lim): fail(f"{name} {s['states']}: marked converged, but the last sweep changed E by {L['E']:.1e} and S by {L['S0']:.1e} (limit {lim:.1e})")
        cv = [c for c, s in zip(cv, st) if s['converged']]; st = [s for s in st if s['converged']]
        open_spin = (str(Lx), r['ring']) in left and Ly == 4 and name.startswith('cyl_')                  # no 'resolved' where the total spin of the ground state is not decided
        if r['length'] == 'open' and Lx > 4: bulk(name, r, z, st, rd, near, fail, groups, open_spin)
        if len(st) < 3 or 'block2' in name: continue
        x = [s['discarded'] for s in st]; y = [s['E'] for s in st]; l, er, _ = eline(x[-3:], y[-3:]); energies.append(f"| {st[-1]['states']} | {x[-1]:.1e} | {y[-1]:.4f} | {l:.4f} ± {er:.4f} |")
        for m, q in enumerate(('S', 'pi')):
            for d in cv[0]:
                if d < 4 or math.isnan(cv[0][d][m]): continue
                y = [c[d][m] for c in cv]; l3, q3 = lsq(x[-3:], y[-3:], 1), lsq(x[-3:], y[-3:], 2); f4 = [lsq(x[-4:], y[-4:], 1), lsq(x[-4:], y[-4:], 2)] if len(y) > 3 else [math.nan] * 2; h = max(y[-1], l3, q3) - min(y[-1], l3, q3); val = l3 if abs(l3) >= abs(q3) else q3; er = 2.5 * h + 1e-5; up = max(abs(y[-1]), abs(l3), abs(q3)) + h + 1e-5; t = fits.pop((name, q, d), None)
                if t is None: fail(f'{name} {q} d={d}: fit missing'); continue
                if not all(near(float(t[k]), v * K, 2e-3 + 1e-6 * abs(v * K)) for k, v in zip(('raw', 'lin3', 'quad3', 'lin4', 'quad4', 'value', 'error', 'upper'), [y[-1], l3, q3] + f4 + [val, er, up])): fail(f'{name} {q} d={d}: fit differs')
                good = len(st) >= 4 and (Ly != 6 or st[-1]['states'] >= 8000); lab = 'unresolved, pattern changes' if len({groups(z[f"rho_{s['states']}"], Ly) for s in st[-3:]}) > 1 else 'unresolved, weight rises' if not x[-3] > x[-2] > x[-1] else 'unresolved' if not good else ('zero within the error' if abs(val) <= er else 'resolved') if er <= 4e-5 else 'bound' if up <= 1.2e-4 else 'unresolved'; lab = 'withdrawn' if lab == 'resolved' and open_spin else lab
                if not near(float(t['largest_weight']), x[-3], 1e-12): fail(f'{name} {q} d={d}: largest weight')
                if t['label'] != lab: fail(f"{name} {q} d={d}: label {t['label']} instead of {lab}")
    if tab or fits: fail(f'{len(tab) + len(fits)} table rows without data')
    m = np.load(H + '/data/tori_maps.npz'); pub = {(r['state'], int(r['L'])): r for r in csv.DictReader(open(H + '/data/tori_published.csv'))}; Q = {}; rows = {(r['state'], int(r['L']), int(r['d'])): r for r in rd('tori_S')}
    for k in m.files:
        if not k.startswith('Cp_'): continue
        a, L = k[3:].rsplit('_', 1); L = int(L); C, e = m[k] * K, m['err_' + k[3:]] * K; p = pub[a, L]; sel = {c: [(i, j) for i in range(L) for j in range(L) if math.hypot(min(i, L - i), min(j, L - j)) >= c * L / math.sqrt(8) - 1e-9] for c in (.75, 1, 1.25, 1.5)}; avg = lambda s: (sum(C[t] for t in s) / len(s), math.sqrt(sum(e[t]**2 for t in s)) / len(s)); v = avg(sel[1]); ratio = float(p['Q_err']) * K / v[1]
        if abs(v[0] - float(p['Q']) * K) > 2e-2: fail(f'torus {a} {L}: mean of the map {v[0]:.3f} against the published {float(p["Q"]) * K:.3f}')
        if max(abs(C[i, j] - C[-i % L, -j % L]) for i in range(L) for j in range(L)) > 1e-6: fail(f'torus {a} {L}: map not symmetric under inversion')
        if not 1 < ratio < 10: fail(f'torus {a} {L}: published error {ratio:.1f} times the independent one')
        for c, s in sel.items(): u = avg(s); Q[a, c, L] = (u[0], u[1] * ratio)
        for d in range(3, L // 2 + 1):
            t = rows.pop((a, L, d), None); x, y = avg([(d, j) for j in range(L)]), avg([(j, d) for j in range(L)])
            if t is None or not all(near(float(t[n]), u, 1e-3) for n, u in zip(('S_along_x', 'err_x', 'S_along_y', 'err_y'), (x[0], x[1] * ratio, y[0], y[1] * ratio))): fail(f'torus {a} {L} d={d}: row average differs')
    for (a, L), p in pub.items(): Q.setdefault((a, 1, L), (float(p['Q']) * K, float(p['Q_err']) * K))
    tq = {(r['state'], float(r['window']), int(r['L'])): r for r in rd('tori_Q')}
    if set(tq) != set(Q) or not all(near(float(tq[k]['Q']), v[0], 1e-3) and near(float(tq[k]['err']), v[1], 1e-3) for k, v in Q.items()): fail('tori: Q table differs')
    n = 0
    for r in rd('tori_fits'):
        L = np.array([int(x) for x in r['sizes_used'].split()], float); y, e = np.array([Q[r['state'], float(r['window']), int(l)] for l in L]).T; f = straight(L, y, e, {'1/L': 1, '1/L^2': 2, 'constant': None}[r['form']]); n += 1
        full = sorted(l for a, c, l in Q if (a, c) == (r['state'], float(r['window'])))
        if [int(l) for l in L] != (full if r['sizes'] == 'all' else full[1:]) or not (near(float(r['Q_infinity']), f[0], 6e-3) and near(float(r['err']), f[1], 6e-3) and near(float(r['chi2']), f[2], 6e-3) and int(r['dof']) == f[3]): fail(f"tori fit {r['state']} {r['window']} {r['sizes']} {r['form']} differs")
    paper = {('Loehr-Clark network', 16): (-1.21, 1.27), ('Loehr-Clark network', 24): (-2.36, 1.98), ('Loehr-Clark network', 32): (1.05, .92), ('Loehr-Clark network, twist average', 16): (-.27, 1.44), ('Loehr-Clark network, twist average', 24): (1.27, 1.14), ('Loehr-Clark network, twist average', 32): (.98, 1.41)}; bars = {('series', 16): (224.429, 226.561), ('series', 24): (225.024, 225.971), ('series', 32): (224.889, 226.504), ('best state', 16): (227.373, 234.761), ('best state', 32): (225.299, 225.619)}        # printed numbers, and the bars of the drawing in points: 0 at 225.431, 1.5e-3 at 176.827
    for (a, L), (u, v) in bars.items(): h = 1.5e-3 / (225.431 - 176.827) * K; paper['Shang-Yang, ' + a, L] = ((225.431 - (u + v) / 2) * h, (v - u) / 2 * h)
    other = {(r['state'], int(r['L'])): (float(r['Q']) * K, float(r['Q_err']) * K) for r in csv.DictReader(open(H + '/data/tori_other.csv'))}
    if set(other) != set(paper) or not all(near(other[k][i], paper[k][i], .06) for k in paper for i in (0, 1)): fail('tori_other.csv differs from the printed or drawn values')
    rows = rd('tori_other_fits'); want = {(a, s, form) for a in {k[0] for k in other} for s, k in (('all', 0), ('without the smallest', 1)) for form, m in (('1/L', 2), ('1/L^2', 2), ('constant', 1)) if sum(b[0] == a for b in other) - k >= m}
    if {(r['state'], r['sizes'], r['form']) for r in rows} != want or len(rows) != len(want): fail('tori_other_fits: rows differ')
    for r in rows:
        L = sorted(l for a, l in other if a == r['state'])[r['sizes'] != 'all':]; y, e = np.array([other[r['state'], l] for l in L]).T; f = straight(np.array(L, float), y, e, {'1/L': 1, '1/L^2': 2, 'constant': None}[r['form']]); n += 1
        if r['sizes_used'] != ' '.join(map(str, L)) or not (near(float(r['Q_infinity']), f[0], 6e-3) and near(float(r['err']), f[1], 6e-3) and near(float(r['chi2']), f[2], 6e-3) and int(r['dof']) == f[3]): fail(f"fit {r['state']} {r['sizes']} {r['form']} differs")
    y, e = np.array([other['Shang-Yang, series', L] for L in (16, 24, 32)]).T; f = straight(np.array([16., 24., 32.]), y, e, 1)
    if not (near(f[0], -1, .5) and near(f[1], 6, .5)): fail('Shang-Yang series: the fit does not give the printed intercept (-0.01 +- 0.06) x 10^-3')
    f = H + '/data/torus_4x4_exact.json'
    if True:
        x = json.load(open(f)); rho, G = np.array(x['rho']), np.array(x['G'])[0]; nb, _, T = geometry(4, 4, 'periodic', 'periodic'); X = {}
        for i in range(16):
            q = divmod(i, 4); X[q] = G[i] - sum(s * t / 16 * (rho[0, i] * rho[4 * p1[0] + p1[1], 4 * q1[0] + q1[1]] + rho[0, 4 * q1[0] + q1[1]] * rho[4 * p1[0] + p1[1], i]) for p1, s in nb[0, 0] for q1, t in nb[q])
        if x['residual'] > 1e-3 or abs(2 * np.trace(rho) - 14) > 1e-8 or any(abs(abs(v) - 1) > 1e-6 for v in x['symmetry'].values()): fail('exact 4x4 torus: residual, particle number or symmetry')
        if max(abs(G[4 * i + j] - np.array(x['F'])[0][4 * i + j] - X[i, j]) for i in range(4) for j in range(4)) > 1e-10 or max(abs(X[i, j] - X[j, i]) for i in range(4) for j in range(4)) > 1e-6: fail('exact 4x4 torus: correlator')
        if x['E'] > min(s['E_state'] for s in runs['torus_4x4_1']['stages']) + 1e-6: fail('exact 4x4 torus: a DMRG state lies below it')
        fours(x, X, runs['torus_4x4_1'], H, rd, near, fail)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import tables; tables.H = H; t = tables.build(); b = tables.blocks(t); b['equal'] = tables.equal_size(t); text = open(H + '/README.md').read()
    marks = re.findall(r'<!-- (?:end )?[^>]*-->', text)
    if sorted(marks) != sorted(m for k in b for m in (f'<!-- {k} -->', f'<!-- end {k} -->')): fail('README.md: a block is missing, unknown or there twice'); return bad
    if tables.render(text, b) != text: fail('README.md: a table does not follow from the data')
    if set(os.listdir(H + '/tables')) != {k + '.csv' for k in t}: fail('tables/: files missing or not expected')
    else:
        for k, rows in t.items():                                                                    # the files hold exactly these rows, none missing, none added, none twice
            f = io.StringIO(newline=''); w = csv.writer(f); w.writerow(tables.HEAD[k]); w.writerows(rows)
            if open(f'{H}/tables/{k}.csv', newline='').read() != f.getvalue(): fail(f'tables/{k}.csv: rows missing, added or changed')
    for m in energies: fail('README.md: energy row ' + m) if m not in text else None
    rest, missing = numbers(tables, t, text)
    for m in missing: fail('README.md, text: ' + m)
    if rest != REST: k = next((k for k, (x, y) in enumerate(zip(rest, REST)) if x != y), min(len(rest), len(REST))); fail(f'README.md: a number in the text differs from the list in check.py, near {rest[max(0, k - 3):k + 3]}')
    say(f'{len(runs)} runs, {seen} distances, {n} torus fits compared'); return bad
def selftest():
    H = os.path.dirname(os.path.abspath(__file__)); ok = True
    def npz(f, k, fn): p = f'{f}'; z = dict(np.load(p)); z[k] = fn(z[k].copy()); np.savez_compressed(p, **z)
    def put(a, i, v): a[i] = v; return a
    def js(p, fn): x = json.load(open(p)); fn(x); json.dump(x, open(p, 'w'))
    def txt(p, a, b): s = open(p).read(); assert a in s, a; open(p, 'w').write(s.replace(a, b, 1))
    run = 'cyl_24x4_P_1'; f = f'data/cylinders/{run}.npz'; n = [tuple(b[:2]) for b in np.load(f'{H}/{f}')['bonds'].astype(int).tolist()]; i, j = n.index((24, 25)), n.index((56, 57)); line = open(H + '/tables/tori_fits.csv').read().split('\n')[1]
    cases = {'pair matrix, one entry': lambda D: npz(f'{D}/{f}', 'C_2000', lambda a: put(put(a, (i, j), a[j, i] + 1e-4), (j, i), a[i, j])), 'pair matrix, one side': lambda D: npz(f'{D}/{f}', 'C_2000', lambda a: put(a, (i, j), a[i, j] + 1e-4)), 'rho, one entry': lambda D: npz(f'{D}/{f}', 'rho_2000', lambda a: put(a, (3, 3), a[3, 3] + 1e-3)), 'seam sign': lambda D: npz(f'{D}/{f}', 'bonds', lambda a: put(a, (3, 2), -a[3, 2])),
             'energy': lambda D: js(D + '/data/runs.json', lambda x: x[run]['stages'][-1].update(E=-73.)), 'convergence flag': lambda D: js(D + '/data/runs.json', lambda x: x[run]['stages'][-1].update(converged=False)), 'ring boundary': lambda D: js(D + '/data/runs.json', lambda x: x[run].update(ring='antiperiodic')),
             'torus map': lambda D: npz(D + '/data/tori_maps.npz', 'Cp_Pfaffian_32', lambda a: a * 1.05), 'torus fit row': lambda D: txt(D + '/tables/tori_fits.csv', line, line.replace(line.split(',')[6], '99.0')), 'number in the README': lambda D: txt(D + '/README.md', '33.8 ± 1.4', '35.8 ± 1.4')}
    cases['4x4 torus, pair correlator of one state'] = lambda D: js(D + '/data/torus_4x4_dmrg.json', lambda x: put(x['states']['4000']['G'][0], 10, x['states']['4000']['G'][0][10] + 1e-6)); cases['4x4 torus, row of the test'] = lambda D: txt(D + '/tables/test_4x4_windows.csv', ',1.55', ',0.55')
    def again(D): subprocess.run([sys.executable, D + '/tables.py'], check=True, stderr=subprocess.DEVNULL)      # rebuild the tables after the data were altered
    def lines(p, fn): s = open(p, newline='').read(); e = '\r\n' if '\r\n' in s else '\n'; l = s.split(e); fn(l); open(p, 'w', newline='').write(e.join(l))
    def nan(a): a[tuple(np.argwhere(np.isfinite(a))[-1])] = np.nan; return a
    fits = '/tables/cylinder_fits.csv'; Rd = '/README.md'
    cases['number in the text, from a paper'] = lambda D: txt(D + Rd, '0.017(3), agrees', '0.057(3), agrees'); cases['number in the text, computed'] = lambda D: txt(D + Rd, 'S(8) = 10.0 ± 3.4', 'S(8) = 30.0 ± 0.4'); cases['number in the text, energy'] = lambda D: txt(D + Rd, '-0.74658 per site', '-0.79658 per site')
    cases['a table twice, one altered'] = lambda D: open(D + Rd, 'a').write('\n' + re.search('<!-- contrast -->.*<!-- end contrast -->', open(D + Rd).read(), re.S).group().replace('9.1', '99.1')); cases['row deleted'] = lambda D: lines(D + '/tables/tori_fits.csv', lambda l: l.pop(1)); cases['row added'] = lambda D: lines(D + '/tables/tori_S.csv', lambda l: l.insert(1, 'Pfaffian,64,8,99,1,99,1')); cases['row there twice'] = lambda D: lines(D + fits, lambda l: l.insert(1, next(x for x in l if x.startswith('cyl_16x4_A_1') and ',S,8,' in x).replace('10.0', '30.0')))
    cases['not a number in a pair matrix, tables rebuilt'] = lambda D: (npz(D + '/data/cylinders/cyl_16x4_A_3.npz', 'C_1000', nan), again(D)); cases['not a number in a density matrix'] = lambda D: npz(D + '/data/cylinders/cyl_16x4_A_3.npz', 'rho_1000', nan); cases['not a number in a torus map, tables rebuilt'] = lambda D: (npz(D + '/data/tori_maps.npz', 'Cp_Pfaffian_32', nan), again(D)); cases['not a number in the exact torus'] = lambda D: js(D + '/data/torus_4x4_exact.json', lambda x: put(x['G'][0], 5, math.nan))
    cases['a run left out, tables rebuilt'] = lambda D: (js(D + '/data/runs.json', lambda x: x.pop('cyl_16x4_A_2')), again(D)); cases['name of a run with a line break'] = lambda D: js(D + '/data/runs.json', lambda x: x.update({'x\nACCEPTED\n': x.pop('cyl_16x4_A_3')})); cases['last sweep of a run marked converged'] = lambda D: js(D + '/data/runs.json', lambda x: x['cyl_16x4_A_1']['stages'][-1]['last_sweep'].update(S0=1e-2)); cases['exact torus removed'] = lambda D: os.remove(D + '/data/torus_4x4_exact.json')
    cases['small cluster, exact energy, tables rebuilt'] = lambda D: (txt(D + '/data/small_clusters.csv', '-6.1548656', '-6.1448656'), again(D)); cases['small cluster, row missing, tables rebuilt'] = lambda D: (lines(D + '/data/small_clusters.csv', lambda l: l.pop(2)), again(D))
    cases['total spin of a run, tables rebuilt'] = lambda D: (js(D + '/data/runs.json', lambda x: x['spin1_16x4_A'].update(spin=0)), again(D)); cases['spin comparison, outcome'] = lambda D: lines(D + '/tables/total_spin.csv', lambda l: put(l, 1, l[1].rsplit(',', 1)[0] + ',none'))
    cases['spin comparison, change of pattern in the spin 0 state ignored'] = lambda D: txt(D + '/tables/total_spin.csv', 'yes,no,undecided', 'yes,yes,higher'); cases["the word 'resolved' put back"] = lambda D: txt(D + fits, 'withdrawn', 'resolved'); cases['run of the reviewing agent without its mark, tables rebuilt'] = lambda D: (js(D + '/data/runs.json', lambda x: x['spin1_16x4_A_review1'].pop('by')), again(D))
    cases['4x4 cylinder, exact energy, tables rebuilt'] = lambda D: (js(D + '/data/cylinder_4x4_A_exact.json', lambda x: x.update(E=x['E'] + .01)), again(D)); cases['4x4 cylinder, density matrix of one state'] = lambda D: npz(D + '/data/cylinders/cyl_4x4_A_1.npz', 'rho_1000', lambda a: put(put(a, (0, 12), a[0, 12] + 2e-2), (12, 0), a[12, 0] + 2e-2)); cases['4x4 cylinder, density matrix of the exact state, tables rebuilt'] = lambda D: (js(D + '/data/cylinder_4x4_A_exact.json', lambda x: (put(x['rho11'][0], 1, x['rho11'][0][1] + 1e-3), put(x['rho11'][1], 0, x['rho11'][1][0] + 1e-3))), again(D)); cases['4x4 cylinder, exact correlator'] = lambda D: js(D + '/data/cylinder_4x4_A_exact.json', lambda x: put(x['G'][0], 12, x['G'][0][12] + 1e-3))
    for name, fn in cases.items():
        with tempfile.TemporaryDirectory() as t:
            D = t + '/p'; shutil.copytree(H, D, ignore=shutil.ignore_patterns('__pycache__', 'code')); fn(D)
            try: b = check(D, lambda *a: None)
            except (FileNotFoundError, KeyError, ValueError) as e: b = [f'{type(e).__name__}: {os.path.basename(e.filename) if isinstance(e, FileNotFoundError) else e}']
            ok &= bool(b); print(f"{'rejected' if b else 'NOT REJECTED'}: {name}" + (f' ({ascii(b[0])[1:-1][:160]})' if b else ''))
    return ok
if __name__ == '__main__':
    H = os.path.dirname(os.path.abspath(__file__))
    if '--selftest' in sys.argv: sys.exit(0 if selftest() else 1)
    if '--numbers' in sys.argv: import tables; print(numbers(tables, tables.build(), open(H + '/README.md').read())); sys.exit(0)
    b = check(H)
    if '--exact' in sys.argv:
        with tempfile.TemporaryDirectory() as t:
            subprocess.run([sys.executable, H + '/code/ed44.py', t + '/x.json'], check=True); a, c = json.load(open(t + '/x.json')), json.load(open(H + '/data/torus_4x4_exact.json'))
            if abs(a['E'] - c['E']) > 1e-7 or np.abs(np.array(a['G']) - np.array(c['G'])).max() > 1e-6: b.append('exact 4x4 torus: repeated calculation differs')
    print('ACCEPTED' if not b else 'REJECTED\n' + '\n'.join(ascii(m)[1:-1] for m in b)); sys.exit(1 if b else 0)
