"""Production run of one state: sizes in order, each stopped by sweep convergence or by its time cap; everything needed to go on is written after every size, and within a size (part.pt) each time the centre is back at site 0, so that a stopped run loses at most two half sweeps.
    python prod.py OUT --lx 16 --ly 6 --nel 84 [--apy] [--spin 2 (4) for total spin 1 (2)] (--start uniform|stripesK|stripe8 | --init ck.pt) --chis 1000,2000,4000,8000,12000 --cap SECONDS (one value or one per size) --limit SECONDS_IN_TOTAL [--device cuda]
Size = growing half sweeps, then full sweeps (two half sweeps with expansion) until the last full sweep changes (1) the energy by less than 1e-4 per site and by less than a third of the energy extrapolation error of the sizes done before, and (2) S(d) of the pair operator (README.md) and the
ring-momentum-pi correlator, d = 4 ... Lx/2 from rung Lx/4, by less than a third of their extrapolation errors (at least 4e-6; 1.3e-5 while fewer than three sizes are done). Then a two-site half sweep (discarded weight), a closing half sweep, rho and the pair matrix. A size that ends by
its cap is marked converged = false."""
import argparse, json, os, sys, time, numpy as np, torch
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import dm, measure
def lattice(Lx, Ly, tp, apy, torus=False):
    N = Lx * Ly; T = np.zeros((N, N)); bonds = []; site = lambda x, y: x * Ly + y % Ly
    for x in range(Lx):
        for y in range(Ly):
            for dx, dy, h in ((1, 0, 1.), (0, 1, 1.), (1, 1, tp), (1, -1, tp)):
                if x + dx < Lx or torus:
                    i, j = site(x, y), site((x + dx) % Lx, y + dy); g = -1 if apy and not 0 <= y + dy < Ly else 1; T[i, j] = T[j, i] = -h * g
                    if h == 1.: bonds.append((i, j, 1 if dx else -g))
    return T, bonds
def start(kind, Lx, Ly, nel, dt=torch.float64, spin=0):                                                      # bond dimension 1: holes at given sites, every other site singly occupied, neighbouring spins along the path coupled to zero
    N = Lx * Ly; nh = N - nel
    mid = kind.endswith('_mid'); kind = kind.removesuffix('_mid')
    if kind == 'uniform': H = {int((k + .5) * N / nh) for k in range(nh)}
    else:
        ns = int(kind[7:]) if kind.startswith('stripes') else Lx // int(kind[6:]); per = nh // ns; assert per * ns == nh and per <= Ly; c = [(k + .5) * Lx / ns - .5 for k in range(ns)]; H = {int(np.floor(x) if x < (Lx - 1) / 2 else np.ceil(x)) * Ly + int((q + (k % 2) / 2) * Ly / per) % Ly for k, x in enumerate(c) for q in range(per)}
    assert len(H) == nh; q, out = (0, 0), []
    for i in range(N):                                                                                 # spin (doubled) above 0: the last electrons couple upwards; with _mid the electrons in the middle of the path
        o = (0, 0) if i in H else (1, 1); alt = q[1] - 1 if q[1] else 1; up = alt if spin - alt <= nel - q[0] - 1 else q[1] + 1
        if mid: up = 1 - q[1] if q[0] < 2 * (nel // 4) else q[1] + 1 if q[1] < spin else 2 * spin + 1 - q[1]
        r = (q[0] + o[0], q[1] if i in H else up); out.append({(q, o, r): torch.ones(1, 1, dtype=dt)}); q = r
    assert q == (nel, spin); return out
def curves(rho, C, bonds, Lx, Ly, x0):                                                               # S0: mean of G - F over the pairs between rungs x0 and x0 + d (the pair operator); Vpi: connected correlator of the vertical bonds at ring momentum pi
    N = Lx * Ly; W = np.zeros((N, len(bonds))); eta = np.zeros((N, N)); rho = np.nan_to_num(rho); v = {}; o = dict(S0={}, Vpi={})
    for n, (i, j, s) in enumerate(bonds):
        W[i, n] += s; W[j, n] += s; eta[i, j] += s; eta[j, i] += s
        if i // Ly == j // Ly: v[int(i) // Ly, int(i) % Ly] = (n, int(i), int(j), -s)
    far = (abs(W) > 0) @ np.isnan(C).astype(float) @ (abs(W) > 0).T > 0; G = W @ np.nan_to_num(C) @ W.T / 16; F = (rho * (eta @ rho @ eta.T) + (rho @ eta.T) * (eta @ rho)) / 16; X = np.where(far, np.nan, G - F).reshape(Lx, Ly, Lx, Ly).mean((1, 3))
    for d in range(3, Lx // 2 + 1):
        t = 0.
        for y in range(Ly):
            for w in range(Ly): (n, i, j, a), (m, k, l, b) = v[x0, y], v[x0 + d, w]; t += (-1) ** (y - w) * a * b * (C[n, m] - rho[i, k] * rho[j, l] - rho[i, l] * rho[j, k])
        o['S0'][str(d)], o['Vpi'][str(d)] = float(X[x0, x0 + d]), float(t / Ly**2)
    return o
def fits(dw, v): return float(np.polyfit(dw[-3:], v[-3:], 1)[1]), float(np.polyfit(dw[-3:], v[-3:], 2)[2])      # linear and quadratic in the discarded weight through the last three sizes
def error(dw, v): l, q = fits(dw, v); return max(abs(l - v[-1]), abs(q - v[-1]), abs(l - q))
def eerror(dw, e): l, q = fits(dw, e); return max(abs(l - q), abs(l - float(np.polyfit(dw[-2:], e[-2:], 1)[1])), abs(l - e[-1]) / 5)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('out')
    for k, v in dict(lx=16, ly=6, nel=84, U=8., tp=-.2, start='uniform', init='', chis='250', delta=.1, nmax=4, tol=1e-6, device='cpu', cap='1e9', spin=0, limit=1e9, gb=24., most=30, full=1).items(): p.add_argument('--' + k, type=type(v), default=v)
    p.add_argument('--apy', action='store_true'); p.add_argument('--torus', action='store_true'); p.add_argument('--keep', action='store_true'); a = p.parse_args(); t00 = time.time(); os.makedirs(a.out, exist_ok=True); T, bonds = lattice(a.lx, a.ly, a.tp, a.apy, a.torus); N = len(T); cuda = a.device == 'cuda'; torch.set_num_threads(int(os.environ.get('OMP_NUM_THREADS', 1)))
    f, ck = f'{a.out}/log.json', f'{a.out}/ck.pt'; log = json.load(open(f)) if os.path.exists(f) else dict(args=vars(a), stages=[]); done = [s['chi'] for s in log['stages']];
    pt = f'{a.out}/part.pt'; part = torch.load(pt, weights_only=False) if os.path.exists(pt) else None
    if part and (part['chi'] in done or part['chi'] != next((int(x) for x in a.chis.split(',') if int(x) not in done), 0)): part = None
    A = part.pop('A') if part else torch.load(ck, weights_only=False) if done else torch.load(a.init, weights_only=False) if a.init else start(a.start, a.lx, a.ly, a.nel, spin=a.spin); t = time.time(); s = dm.DMRG(T, a.U, A, a.device, pin=cuda); del A; print('environments', round(time.time() - t, 1), 's', flush=True)
    size = lambda: max(sum(y.dl.values()) for y, _ in s.A); x0 = a.lx // 4; near = [n for n, b in enumerate(bonds) if x0 in (b[0] // a.ly, b[1] // a.ly)]; rows = sorted({z for n in near for z in bonds[n][:2]})
    def chain(): return measure.Chain.of(measure.Sites(s.blocks, N, a.ly + 3), a.nel, measure.Arr(torch, torch.float64, a.device))
    def batch(k): b = 8 * max(sum(d * y.dl.get((l[0] + 2, l[1]), 0) for l, d in y.dl.items()) for y, _ in s.A); return max(1, int(a.gb * 1e9 / (4 * b * k)))      # start sites per pass so that about four copies of the stacked environments fit in gb
    def quick():
        if cuda: torch.cuda.empty_cache()
        C, _ = measure.pairs(chain(), [b[:2] for b in bonds], batch(3), near); return curves(measure.one(chain(), batch(2), rows), C, bonds, a.lx, a.ly, x0)
    def save(x): torch.save([{k: v.clone() for k, v in y.items()} for y in s.tensors()], ck + '.tmp'); os.replace(ck + '.tmp', ck); json.dump(x, open(f + '.tmp', 'w'), indent=1); os.replace(f + '.tmp', f)
    def keep(**x):                                                                                     # within a size, centre at site 0
        if s.centre == 0: torch.save(dict(x, A=[{k: v.clone() for k, v in y.items()} for y in s.tensors()]), pt + '.tmp'); os.replace(pt + '.tmp', pt)
    left = lambda: a.limit - (time.time() - t00)
    caps = [float(x) for x in a.cap.split(',')]; sizes = [int(x) for x in a.chis.split(',')]; caps = dict(zip(sizes, caps * len(sizes) if len(caps) == 1 else caps)); assert len(caps) == len(sizes)
    for chi in sizes:
        if chi in done: continue
        t0 = time.time(); es, tm = [], []; st = log['stages']; dwp = [z['discarded'] for z in st]; ds = [str(d) for d in range(4, a.lx // 2 + 1)]
        S = None; E = 0.
        if part and part['chi'] == chi: es, tm, E, S = part['es'], part['tm'], part['E'], part['S']; t0 -= sum(tm); print(f'  {chi} goes on after {len(es)} half sweeps', flush=True)
        part = None
        thr = {q: 1.3e-5 if len(st) < 3 else max([4e-6] + [error(dwp, [z['S'][q][d] for z in st]) / 3 for d in ds]) for q in ('S0', 'Vpi')}; thE = 1e-4 * N if len(st) < 3 else min(1e-4 * N, eerror(dwp, [z['E'] for z in st]) / 3); drift = None
        def half(kind, fn): t = time.time(); r = fn(); es.append((kind, r[0][-1] if kind == 'close' else min(r[0]), r[1], r[2])); tm.append(time.time() - t); print(f'  {chi} {kind} E {es[-1][1]:.7f} dw {r[1]:.2e} m {r[2]} {tm[-1]:.1f}s', flush=True); s.reset()
        while size() < chi / 1.05 and len(es) < 40: m = size(); c = min(chi, max(2 * m, 16)); half('grow', lambda: s.half1(c, max(c - m, int(a.delta * c) + 1), a.tol, a.nmax)); keep(chi=chi, es=es, tm=tm, E=0., S=None)
        if s.centre: half('grow', lambda: s.half1(chi, int(a.delta * chi), a.tol, a.nmax)); keep(chi=chi, es=es, tm=tm, E=0., S=None)
        if S is None: S = quick(); E = es[-1][1] if es else 0.
        ok = False; last = lambda: tm[-1] if tm else 0.; tail = lambda: 6 * last()                                                             # time kept for the end of the size: two-site and closing half sweep, measurement
        while sum(e[0] == 'expand' for e in es) < a.most and time.time() - t0 + 2 * last() + tail() < caps[chi] and left() > 2 * last() + tail():
            for _ in range(2): half('expand', lambda: s.half1(chi, int(a.delta * chi), a.tol, a.nmax))
            S1 = quick(); dE = abs(es[-1][1] - E); dS = {q: max([abs(S1[q][d] - S[q][d]) for d in ds], default=0.) for q in S}; E, S = es[-1][1], S1; drift = dict(E=dE, **dS); keep(chi=chi, es=es, tm=tm, E=E, S=S); print(f'  {chi} full sweep: energy change {dE:.1e} (limit {thE:.1e}), S0 {dS["S0"]:.1e} ({thr["S0"]:.1e}), Vpi {dS["Vpi"]:.1e} ({thr["Vpi"]:.1e})', flush=True)
            if dE < thE and all(dS[q] < thr[q] for q in dS): ok = True; break
        half('two-site', lambda: s.half2(chi, a.tol, a.nmax)); half('close', lambda: s.half1(chi, 0, a.tol, a.nmax)); t = time.time(); td = t - t0
        if cuda: torch.cuda.empty_cache()
        B = [b[:2] for b in bonds]; rho = measure.one(chain(), batch(2), None if a.full else rows); C, norm = measure.pairs(chain(), B, batch(3), None if a.full else near); np.savez(f'{a.out}/m{chi}.npz', rho=rho, C=C, bonds=np.array(bonds)); S = curves(rho, C, bonds, a.lx, a.ly, x0); n = 2 * np.diag(rho).reshape(a.lx, a.ly).mean(1)
        two = es[-2]; log['stages'].append(dict(chi=chi, E=two[1], E_state=es[-1][1], discarded=two[2], converged=ok, drift=drift, S=S, density=n.tolist(), sweeps=es, times=tm, norm=float(norm), seconds=td, seconds_measure=time.time() - t)); t = time.time(); save(log); os.path.exists(pt) and os.remove(pt)
        if a.keep: torch.save(torch.load(ck, weights_only=False), f'{a.out}/ck{chi}.pt')
        print(chi, f'E {two[1]:.7f} E_state {es[-1][1]:.7f} dw {two[2]:.2e} converged {ok} sweeps {td:.0f}s measure {log["stages"][-1]["seconds_measure"]:.0f}s save {time.time() - t:.0f}s n(x)', ' '.join(f'{x:.3f}' for x in n), flush=True)
        if left() < 0: print('stopped by the limit'); break
