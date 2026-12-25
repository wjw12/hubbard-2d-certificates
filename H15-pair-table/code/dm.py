"""SU(2) x U(1) DMRG for H = sum_ij T_ij c+_i c_j + U sum n_up n_dn (total spin 0) in PyTorch, on the CPU or one GPU; conventions of dmrg/su2.py.
Differences: all operator channels of one kind are stacked, so that one matrix product serves all of them; only the c+ environments are computed and stored, those of the spinor d follow by
transposition; the environment of the moving side stays on the device; one-site updates with a randomised bond expansion (a sketch of H psi outside the kept space) beside two-site updates.
Device environments: L['c'|'d'][l1,l] (channel, l1, l), R['c'|'d'][r1,r] (r1, channel, r), L['H'][l,l], R['I'][r,r]. A tensor is a layout and its column form {l: matrix (l) x (all p.. r)}."""
import math, os, time, torch
SPILL = os.environ.get('DMRG_SPILL')                                                                  # CPU runs: folder for buffers mapped from files, for a small memory cap
from measure import rec, elements
P = [(0, 0), (1, 1), (2, 0)]; EL = {**elements(1.), 'U': {((2, 0), (2, 0)): 1.}, None: {(p, p): 1. for p in P}}; RK = {'c': 1, 'd': 1, None: 0, 'U': 0}; Q = {'I': (0, 0), 'H': (0, 0), 'c': (1, 1), 'd': (1, -1)}; bar = {'c': 'd', 'd': 'c'}; S2 = math.sqrt(2)
couple = lambda l, p: [(l[0] + p[0], s) for s in range(abs(l[1] - p[1]), l[1] + p[1] + 1, 2)]
moved = lambda l, g: [(l[0] + Q[g][1], s) for s in range(abs(l[1] - Q[g][0]), l[1] + Q[g][0] + 1, 2)]
adj = lambda n, m: EL['d'][(0, 0), (1, 1)] * rec(n[1], 0, n[1], n[1], 1, m[1], 0, 1, 1) / (EL['c'][(1, 1), (0, 0)] * rec(n[1], 1, m[1], n[1], 0, n[1], 0, 1, 1))      # L_d[n,m] = adj(n,m) L_c[m,n]^T, R_d = L-type factor inverted
class Lay:                                                                                           # block layout of a tensor with keys (l, ..., r)
    def __init__(s, keys, dl, dr):
        s.keys, s.dl, s.dr = keys, dl, dr; s.col, s.wid, s.row, s.hei, s.off, o = {}, {}, {}, {}, {}, 0
        for k in keys: l, r = k[0], k[-1]; s.col[k] = s.wid.get(l, 0); s.wid[l] = s.col[k] + dr[r]; s.row[k] = s.hei.get(r, 0); s.hei[r] = s.row[k] + dl[l]
        for l, w in s.wid.items(): s.off[l] = o; o += dl[l] * w
        s.size = o
    def cols(s, v): return {l: v[o:o + s.dl[l] * s.wid[l]].view(s.dl[l], s.wid[l]) for l, o in s.off.items()}
    def block(s, C, k): return C[k[0]][:, s.col[k]:s.col[k] + s.dr[k[-1]]]
    def rows(s, C):
        out = {}
        for k in s.keys: out.setdefault(k[-1], []).append(s.block(C, k))
        return {r: torch.cat(x) if len(x) > 1 else x[0] for r, x in out.items()}
    def flat(s, Z, like):                                                                            # row form {r: matrix} to the flat column form
        v = like.new_zeros(s.size); C = s.cols(v)
        for k in s.keys:
            if k[-1] in Z: s.block(C, k).copy_(Z[k[-1]][s.row[k]:s.row[k] + s.dl[k[0]]])
        return v
keys1 = lambda dl, dr: [(l, p, r) for l in dl for p in P for r in couple(l, p) if r in dr]
class DMRG:
    def __init__(s, T, U, tensors, device='cpu', dtype=torch.float64, pin=False, sync=False, hostrand=False):        # tensors: right-canonical, centre at site 0, blocks (l,p,r)
        s.T, s.U, s.N, s.dev, s.dt, s.pin, s.syn = T, U, len(T), torch.device(device), dtype, pin, sync and device == 'cuda'; s.last = [max([j for j in range(s.N) if T[a, j]], default=-1) for a in range(s.N)]; s.cache = {}; s.eps = torch.finfo(dtype).eps; s.wt = {}; s.rn = {}; s.A = [None] * s.N; s.slot = {}; s.buf = {}; s.abuf = {}; s.trace = None; s.reg = set(); s.reset()
        s.ch = [sorted([a for a in range(i) if s.last[a] >= i], key=lambda a: (-s.last[a], a)) for i in range(s.N)] + [[]]; nel = next(iter(tensors[-1]))[2]; s.end = {nel: 1}; s.gen = torch.Generator(device='cpu' if hostrand else s.dev).manual_seed(1)
        for i, t in enumerate(tensors):
            dl = {k[0]: x.shape[0] for k, x in t.items()}; dr = {k[2]: x.shape[1] for k, x in t.items()}; y = Lay(keys1(dl, dr), dl, dr); v = torch.zeros(y.size, dtype=dtype); C = y.cols(v)
            for k, x in t.items(): y.block(C, k).copy_(torch.as_tensor(x, dtype=dtype))
            s.A[i] = (y, v)
        s.centre = 0; E = s.edge(True)
        for i in range(s.N - 1, 0, -1): y, C = s.site(i); E = s.envr(i, y, C, y, C, E); s.save(i, E)
        s.E0 = None
    def reset(s): s.stat = dict(mv=0, t_mv=0., t_exp=0., t_env=0., t_svd=0., t_io=0., t_plan=0.)
    def tick(s, name, t0):
        if s.syn: torch.cuda.synchronize()
        t = time.time(); s.stat[name] += t - t0; return t
    def edge(s, right): z = torch.zeros(1, 1, dtype=s.dt, device=s.dev); return {'I': {k: z for k in s.end}, 'c': {}, 'd': {}} if right else {'H': {((0, 0), (0, 0)): z}, 'c': {}, 'd': {}}
    # --- storage: one flat host buffer per bond, reused when the centre has passed
    def save(s, i, E):
        g = 'H' if 'H' in E else 'I'; ix = [(o, k, x.shape) for o in ('c', g) for k, x in E[o].items()]; f = torch.cat([E[o][k].reshape(-1) for o, k, _ in ix]); n = f.numel(); b = s.buf.get(i)
        if b is None or b.numel() < n: b = s.room(s.buf, i, n)
        b[:n].copy_(f, non_blocking=s.pin); s.slot[i] = (g, ix, n)
    def room(s, d, i, n):                                                                            # host buffer; for a card registered at its exact size (the pinned allocator of PyTorch rounds up to a power of two)
        if SPILL and not s.pin:
            d.pop(i, None); f = f"{SPILL}/{'a' if d is s.abuf else 'e'}{i}.bin"
            if os.path.exists(f): os.remove(f)
            d[i] = torch.from_file(f, shared=True, size=int(n * 1.1), dtype=s.dt); return d[i]
        old = d.pop(i, None); b = torch.empty(int(n * (1.05 if s.pin else 1)), dtype=s.dt); lib = torch.cuda.cudart() if s.pin else None
        if old is not None and s.pin:
            torch.cuda.synchronize()
            if old.data_ptr() in s.reg: s.reg.discard(old.data_ptr()); lib.cudaHostUnregister(old.data_ptr())
            else: torch._C._host_emptyCache()
        if s.pin:
            if int(lib.cudaHostRegister(b.data_ptr(), b.numel() * b.element_size(), 0)) == 0: s.reg.add(b.data_ptr())
            else: b = torch.empty(b.numel(), dtype=s.dt, pin_memory=True)
        d[i] = b; return b
    def load(s, i):
        if i in (0, s.N): return s.edge(i == s.N)
        g, ix, n = s.slot[i]; f = s.buf[i][:n].to(s.dev, non_blocking=s.pin); E = {'c': {}, g: {}}; o = 0
        for t, k, sh in ix: m = math.prod(sh); E[t][k] = f[o:o + m].view(sh); o += m
        return s.both(E, g == 'I')
    def both(s, E, right):                                                                           # add the d channels
        E['d'] = {(n, m): (x.permute(2, 1, 0) if right else x.permute(0, 2, 1)).contiguous().mul(1 / adj(n, m) if right else adj(n, m)) for (m, n), x in E['c'].items()}; return E
    def site(s, i): y, v = s.A[i]; return y, y.cols(v.to(s.dev, non_blocking=s.pin))
    def put(s, i, y, v):
        if not s.pin and not SPILL: s.A[i] = (y, v.to('cpu')); return
        b = s.abuf.get(i); n = v.numel()
        if b is None or b.numel() < n: b = s.room(s.abuf, i, n)
        b[:n].copy_(v, non_blocking=True); s.A[i] = (y, b[:n])
    # --- contraction lists
    def steps(s, i):                                                                                 # (group in, weight site, operator, group out or 'new', coefficient)
        r = [('I', None, None, 'I', 1.), ('I', None, 'U', 'H', s.U), ('H', None, None, 'H', 1.)]
        for o in 'cd': r += [('I', None, o, 'N' + o, 1.), (o, None, None, 'P' + o, 1.), (o, i, bar[o], 'H', -S2)]
        return r
    def terms(s, i, n, kk, kb):                                                                      # all contributions <kb| H |kk> on n sites from i: {(g, tag, l1, l, kk, kb, out): coefficient}
        key = (i, n, tuple(kk), tuple(kb))
        if key in s.cache: return s.cache[key]
        t0 = time.time(); B = set(kb); lb = {k[0] for k in kb}; out = {}
        def one(j, g, op, c, k, l1, l, p, r):
            k1 = Q[g][0]; o = k[-1] if k[0] in 'NP' else k
            for p1 in P:
                if (p1, p) in EL[op]:
                    for r1 in couple(l1, p1):
                        if r1[0] - r[0] == Q[o][1] and abs(r1[1] - r[1]) <= Q[o][0]:
                            x = c * EL[op][p1, p] * (-1) ** (l[0] * RK[op]) * rec(l1[1], p1[1], r1[1], l[1], p[1], r[1], k1, RK[op], Q[o][0])
                            if abs(x) > 1e-14: yield p1, r1, x
        def add(g, tag, l1, l, k, b, c2, x):
            if b in B: z = (g, tag, l1, l, k, b, c2); out[z] = out.get(z, 0.) + x
        if n == 1:
            for k in kk:
                l, p, r = k
                for g, tag, op, c2, c in s.steps(i):
                    for l1 in moved(l, g):
                        if l1 in lb:
                            for p1, r1, x in one(i, g, op, c, c2, l1, l, p, r): add(g, tag, l1, l, k, (l1, p1, r1), (c2, i) if c2[0] == 'N' else c2, x)
        else:
            for k in kk:
                l, p, m, p2, r = k
                for g, tag, op, c2, c in s.steps(i):
                    for l1 in moved(l, g):
                        if l1 in lb:
                            for a1, m1, x1 in one(i, g, op, c, c2, l1, l, p, m):
                                h = c2[-1] if c2[0] in 'NP' else c2
                                for g2, tag2, op2, c3, d in s.steps(i + 1):
                                    if g2 != h: continue
                                    if c2[0] == 'N' and tag2 is not None: d, tag2 = d * s.T[i, i + 1], None
                                    if d:
                                        for a2, r1, x2 in one(i + 1, g2, op2, d, c3, m1, m, p2, r): add(g, tag if tag is not None else tag2, l1, l, k, (l1, a1, m1, a2, r1), (c3, i + 1) if c3[0] == 'N' else (('N' + h, i) if c3[0] == 'P' and c2[0] == 'N' else c3), x1 * x2)
        G = dict(H={}, I=[], P={}, N={}, X={})
        for (g, tag, l1, l, k, b, c2), x in out.items():
            r, r1 = k[-1], b[-1]
            if g != 'I': G['X'].setdefault(g, {})[l1, l] = 1
            if c2 == 'H': G['H'].setdefault((g, tag, l1, l), []).append((k, b, x))
            elif c2 == 'I': G['I'].append((l, k, b, x))
            elif c2[0] == 'P': G['P'].setdefault((c2[-1], r1, r), []).append((l1, l, k, b, x))
            else: G['N'].setdefault((c2[0][-1], r1, r), []).append((c2[1], l, k, b, x))
        s.cache[key] = G; s.stat['t_plan'] += time.time() - t0; return G
    def runs(s, i, j):                                                                               # contiguous pieces (from, to, length) of the channels that pass from bond i to bond j
        if (i, j) in s.rn: return s.rn[i, j]
        a, b = s.ch[i], s.ch[j]; out = []
        for x, c in enumerate(a):
            if c in b:
                y = b.index(c)
                if out and out[-1][0] + out[-1][2] == x and out[-1][1] + out[-1][2] == y: out[-1][2] += 1
                else: out.append([x, y, 1])
        s.rn[i, j] = out; return out
    def w(s, i, j):                                                                                  # hopping from the channels at bond i to site j, None if there is none
        if (i, j) not in s.wt: x = [s.T[a, j] for a in s.ch[i]]; s.wt[i, j] = torch.tensor(x, dtype=s.dt, device=s.dev) if any(x) else None
        return s.wt[i, j]
    # --- kernels
    def left(s, i, G, ky, C, L, gs='Hcd'):                                                                     # L times the tensor, per group: {(g, l1, l): (channel, l1, columns) or (l1, columns)}
        X = {}
        for g, ps in G['X'].items():
            if g in L and g in gs:
                for l1, l in ps:
                    if (l1, l) in L[g]: x = L[g][l1, l]; y = x.reshape(-1, x.shape[-1]) @ C[l]; X[g, l1, l] = y if g == 'H' else y.view(x.shape[0], x.shape[1], -1)
        return X
    def fold(s, i, n, G, ky, by, C, X, L, o, r1, r):                                                 # sum of the left results in the shape (rows, channel, r) for one block of the right environment
        cr = s.ch[i + n]; Y = None; d = ky.dr[r]
        for l1, l, k, b, x in G['P'].get((o, r1, r), ()):
            if (o, l1, l) in X:
                if Y is None: Y = C[l].new_zeros(by.hei[r1], len(cr), d)
                a = X[o, l1, l]; c, q = ky.col[k], by.row[b]
                for f, t, m in s.runs(i, i + n): Y[q:q + a.shape[1], t:t + m].add_(a[f:f + m, :, c:c + d].transpose(0, 1), alpha=x)
        if L.get('unit'):
            for j, l, k, b, x in G['N'].get((o, r1, r), ()):
                if j in cr:
                    if Y is None: Y = C[l].new_zeros(by.hei[r1], len(cr), d)
                    c, q = ky.col[k], by.row[b]; Y[q:q + ky.dl[l], cr.index(j)].add_(C[l][:, c:c + d], alpha=x)
        return Y
    def toH(s, i, G, ky, by, C, X, Z, gs, scale=1.):                                                 # complete terms, added to row blocks Z[r]
        for (g, tag, l1, l), ts in G['H'].items():
            if g not in gs or g != 'I' and (g, l1, l) not in X: continue
            a = C[l] if g == 'I' else X[g, l1, l]
            if tag is not None:
                w = s.w(i, tag)
                if w is None: continue
                a = (w @ a.reshape(len(w), -1)).view(a.shape[1], -1)
            for k, b, x in ts: c, q, r = ky.col[k], by.row[b], k[-1]; Z[r][q:q + a.shape[0]].add_(a[:, c:c + ky.dr[r]], alpha=x)
    def act(s, i, n, ky, by, C, L, R):                                                               # H times a tensor, left environment first; returns the row form
        G = s.terms(i, n, ky.keys, by.keys); like = next(iter(C.values())); Z = {r: like.new_zeros(h, by.dr[r]) for r, h in by.hei.items()}; unit = L.get('unit', False)
        if unit:
            s.toH(i, G, ky, by, C, s.left(i, G, ky, C, L, 'H'), Z, ('I', 'H')); Y = {}
            for l, k, b, x in G['I']:
                r = k[-1]
                if r not in Y: Y[r] = like.new_zeros(by.hei[r], ky.dr[r])
                q, c = by.row[b], ky.col[k]; Y[r][q:q + ky.dl[l]].add_(C[l][:, c:c + ky.dr[r]], alpha=x)
            for r, y in Y.items(): Z[r].addmm_(y, R['I'][r].T)
        for g in 'cd':                                                                               # one operator kind at a time: half the work space
            X = s.left(i, G, ky, C, L, g); s.toH(i, G, ky, by, C, X, Z, (g,))
            for o, r1, r in {**G['P'], **G['N']}:
                if o == g and (r1, r) in R[o]:
                    Y = s.fold(i, n, G, ky, by, C, X, L, o, r1, r)
                    if Y is not None: Z[r1].addmm_(Y.view(Y.shape[0], -1), R[o][r1, r].reshape(by.dr[r1], -1).T)
            del X
        return Z
    def envl(s, i, ky, C, by, Br, L, same=True):                                                     # environment right of site i from ket columns C and bra rows Br; same: bra = ket, c channels and H, else c and d only
        G = s.terms(i, 1, ky.keys, by.keys); X = s.left(i, {**G, 'X': {g: x for g, x in G['X'].items() if g != ('d' if same else 'H')}}, ky, C, L); out = {'c': {}, 'd': {}}; like = next(iter(C.values()))
        for o in 'c' if same else 'cd':
            for r in ky.dr:
                for r1 in moved(r, o):
                    if r1 in by.dr and r1 in Br and s.ch[i + 1]:
                        Y = s.fold(i, 1, G, ky, by, C, X, L, o, r1, r); y = like.new_zeros(by.dr[r1], len(s.ch[i + 1]) * ky.dr[r]) if Y is None else Br[r1].T @ Y.view(Y.shape[0], -1); out[o][r1, r] = y.view(by.dr[r1], len(s.ch[i + 1]), ky.dr[r])
        if not same: return out
        a = {r: like.new_zeros(h, ky.dr[r]) for r, h in ky.hei.items()}; b = {r: torch.zeros_like(x) for r, x in a.items()}; s.toH(i, G, ky, by, C, X, a, ('I', 'H')); s.toH(i, G, ky, by, C, X, b, ('c',)); H = {}
        for r in a: k = Br[r].T @ b[r]; h = Br[r].T @ a[r]; H[r] = (h + h.T) / 2 + k + k.T
        x = out['c']; d = {(n, m): y.permute(1, 2, 0).contiguous().mul(adj(n, m)) for (m, n), y in x.items()}; return {'c': {k: y.transpose(0, 1).contiguous() for k, y in x.items()}, 'd': d, 'H': {(r, r): h for r, h in H.items()}, 'unit': True}
    def envr(s, i, ky, C, by, Bc, R, same=True):                                                     # environment left of site i from ket and bra columns
        G = s.terms(i, 1, ky.keys, by.keys); like = next(iter(C.values())); K = ky.rows(C); nl, cr = len(s.ch[i]), s.ch[i + 1]; X = {}; Y = {}; M = {}
        for o, r1, r in {**G['P'], **G['N']}:
            if (r1, r) in R[o] and (not same or o == 'c'): x = R[o][r1, r]; X[o, r1, r] = (K[r] @ x.reshape(-1, x.shape[2]).T).view(-1, x.shape[0], x.shape[1])
        for (o, r1, r), ts in G['P'].items():
            if (o, r1, r) in X and nl:
                for l1, l, k, b, x in ts:
                    if (o, l1, l) not in Y: Y[o, l1, l] = like.new_zeros(by.wid[l1], nl, ky.dl[l])
                    c, q = by.col[b], ky.row[k]; a = X[o, r1, r][q:q + ky.dl[l]].permute(1, 2, 0)
                    for f, t, m in s.runs(i, i + 1): Y[o, l1, l][c:c + by.dr[r1], f:f + m].add_(a[:, t:t + m], alpha=x)
        for (g, tag, l1, l), ts in G['H'].items():
            if tag is not None and nl and (not same or g == 'c') and s.w(i, tag) is not None:
                if (g, l1, l) not in Y: Y[g, l1, l] = like.new_zeros(by.wid[l1], nl, ky.dl[l])
                a = like.new_zeros(by.wid[l1], ky.dl[l])
                for k, b, x in ts:
                    if k[-1] in by.dr: c, q = by.col[b], ky.col[k]; a[c:c + by.dr[k[-1]]].add_(C[l][:, q:q + ky.dr[k[-1]]].T, alpha=x)
                for z, wz in enumerate(s.T[j, tag] for j in s.ch[i]):
                    if wz: Y[g, l1, l][:, z].add_(a, alpha=wz)
        out = {'c': {}, 'd': {}}
        for o in 'c' if same else 'cd':
            for l in ky.dl:
                for l1 in moved(l, o):
                    if l1 in by.dl and l1 in Bc and nl: y = Y.get((o, l1, l)); out[o][l1, l] = (Bc[l1] @ y.view(y.shape[0], -1)).view(by.dl[l1], nl, ky.dl[l]) if y is not None else like.new_zeros(by.dl[l1], nl, ky.dl[l])
        if not same: return out
        a = {l: like.new_zeros(by.wid[l], ky.dl[l]) for l in ky.dl}; b = {l: torch.zeros_like(x) for l, x in a.items()}; XI = {r: K[r] @ R['I'][r].T for r in K}
        for l, k, z, x in G['I']: c, q = by.col[z], ky.row[k]; a[l][c:c + by.dr[k[-1]]].add_(XI[k[-1]][q:q + ky.dl[l]].T, alpha=x)
        for (g, tag, l1, l), ts in G['H'].items():
            if g == 'I':
                for k, z, x in ts: c, q = by.col[z], ky.col[k]; a[l][c:c + by.dr[k[-1]]].add_(C[l][:, q:q + ky.dr[k[-1]]].T, alpha=x)
        for (o, r1, r), ts in G['N'].items():
            if (o, r1, r) in X and i in cr:
                for j, l, k, z, x in ts: c, q = by.col[z], ky.row[k]; b[l][c:c + by.dr[r1]].add_(X[o, r1, r][q:q + ky.dl[l], :, cr.index(i)].T, alpha=x)
        out['I'] = {}
        for l in a: k = Bc[l] @ b[l]; h = Bc[l] @ a[l]; out['I'][l] = (h + h.T) / 2 + k + k.T
        return s.both(out, True)
    def act_r(s, i, ky, by, C, L, R):                                                                # operator terms that cross the bond right of site i, right environment (narrow) first; returns columns of the bra layout
        G = s.terms(i, 1, ky.keys, by.keys); like = next(iter(C.values())); K = ky.rows(C); nl = len(s.ch[i]); Z = {l: like.new_zeros(by.dl[l], w) for l, w in by.wid.items()}; X = {}; Y = {}
        for o, r1, r in {**G['P'], **G['N']}:
            if (r1, r) in R[o]: x = R[o][r1, r]; X[o, r1, r] = (K[r] @ x.reshape(-1, x.shape[2]).T).view(-1, x.shape[0], x.shape[1])
        for (o, r1, r), ts in G['P'].items():
            if (o, r1, r) in X:
                for l1, l, k, b, x in ts:
                    if (l, l1) in L[bar[o]]:
                        if (o, l1, l) not in Y: Y[o, l1, l] = like.new_zeros(nl, ky.dl[l], by.wid[l1])
                        c, q = by.col[b], ky.row[k]; a = X[o, r1, r][q:q + ky.dl[l]].permute(2, 0, 1)
                        for f, t, m in s.runs(i, i + 1): Y[o, l1, l][f:f + m, :, c:c + by.dr[r1]].add_(a[t:t + m], alpha=x)
        for (o, l1, l), y in Y.items(): e = L[bar[o]][l, l1]; Z[l1].addmm_(e.reshape(-1, e.shape[2]).T, y.view(-1, y.shape[2]), alpha=adj(l1, l) if o == 'd' else 1 / adj(l, l1))
        for (o, r1, r), ts in G['N'].items():
            if (o, r1, r) in X and i in s.ch[i + 1]:
                for j, l, k, b, x in ts: c, q = by.col[b], ky.row[k]; Z[l][:, c:c + by.dr[r1]].add_(X[o, r1, r][q:q + ky.dl[l], :, s.ch[i + 1].index(i)], alpha=x)
        return Z
    # --- solver, expansion, truncation
    def ground(s, f, v, tol, nmax):                                                                  # Lanczos with full reorthogonalisation
        V = v.new_empty(nmax, v.numel()); V[0] = v / v.norm(); al, be = [], []
        for j in range(nmax):
            w = f(V[j]); s.stat['mv'] += 1; U = V[:j + 1]; h = U @ w; al.append(h[j]); w -= h @ U; w -= (U @ w) @ U; be.append(w.norm()); a, b = torch.stack(al).double().tolist(), torch.stack(be).double().tolist(); n = j + 1; H = torch.zeros(n, n, dtype=torch.float64)
            for k in range(n): H[k, k] = a[k]
            for k in range(n - 1): H[k, k + 1] = H[k + 1, k] = b[k]
            ev, y = torch.linalg.eigh(H); res = b[-1] * abs(float(y[-1, 0]))
            if res < tol or b[-1] < 1e-10 or n == nmax: break
            V[n] = w / b[-1]
        v = y[:, 0].to(v) @ V[:n]; return float(ev[0]), v / v.norm(), res
    def orth(s, M):                                                                                  # orthonormal columns with the span of the columns of M
        M = M / M.norm(dim=0).clamp(min=torch.finfo(M.dtype).tiny)
        for _ in range(2): C, info = torch.linalg.cholesky_ex(M.T @ M); M = torch.linalg.solve_triangular(C, M.T, upper=False).T if int(info) == 0 else torch.linalg.qr(M)[0]
        return M
    def extend(s, right, i, y, C, yn, Cn, E, En, delta):                                             # new states for the bond between the centre tensor (y, C at site i) and its neighbour; returns the enlarged neighbour
        dm = y.dr if right else y.dl; far = yn.dr if right else yn.dl; near = y.dl if right else y.dr; j = i + 1 if right else i - 1; tot = sum(dm.values()); n = {}
        full = (lambda d: Lay(keys1(d, far), d, far)) if right else (lambda d: Lay(keys1(far, d), far, d)); own = (lambda d: Lay(keys1(near, d), near, d)) if right else (lambda d: Lay(keys1(d, near), d, near)); one = {m: 1 for l in near for p in P for m in (couple(l, p) if right else [(l[0] - p[0], z) for z in range(abs(l[1] - p[1]), l[1] + p[1] + 1, 2)])}; fa, ow = full(one), own(one)
        for m in one:
            a = (fa.wid if right else fa.hei).get(m, 0); b = (ow.hei if right else ow.wid).get(m, 0); k = min(int(1.5 * delta * dm.get(m, 0) / tot) + 4, min(a, b) - dm.get(m, 0))
            if k > 0: n[m] = k
        if not n: return yn, Cn
        yo = own(n); K = y.rows(C) if right else {l: x.T for l, x in C.items()}; O = {}                # K[m]: (other indices) x m
        for m, k in n.items():
            o = torch.randn((yo.hei if right else yo.wid)[m], k, generator=s.gen, device=s.gen.device, dtype=torch.float64 if s.gen.device.type == 'cpu' else s.dt).to(s.dev, s.dt)
            if m in dm and m in K:
                M = K[m]; g = M.T @ M; g.diagonal().add_(10 * s.eps * g.diagonal().sum() + torch.finfo(s.dt).tiny); c = torch.linalg.cholesky(g)
                for _ in range(2): o -= M @ torch.cholesky_solve(M.T @ o, c)
            O[m] = o
        if right:
            Oc = yo.cols(yo.flat(O, next(iter(C.values())))); S = s.envl(i, yo, Oc, y, K, E, same=False); S = {g: {(b, a): x.permute(1, 2, 0).contiguous().mul(adj(b, a) if g == 'd' else 1 / adj(a, b)) for (a, b), x in S[bar[g]].items()} for g in 'cd'}
            yw = full(n); Wc = yw.cols(yw.flat(s.act(j, 1, yn, yw, Cn, S, En), next(iter(C.values())))); W = {m: x.T for m, x in Wc.items()}
        else:
            S = s.envr(i, yo, {m: x.T for m, x in O.items()}, y, C, E, same=False); S = {g: {(b, a): x.permute(2, 1, 0).contiguous().mul(1 / adj(b, a) if g == 'd' else adj(a, b)) for (a, b), x in S[bar[g]].items()} for g in 'cd'}
            yw = full(n); W = yw.rows(s.act_r(j, yn, yw, Cn, En, S))
        yb = full(dm); Bv = next(iter(C.values())).new_zeros(yb.size); Bc = yb.cols(Bv)
        for k in yn.keys: yb.block(Bc, k).copy_(yn.block(Cn, k))
        B = {m: x.T for m, x in Bc.items()} if right else yb.rows(Bc); cand = []; F = {}
        for m, x in W.items():
            for _ in range(2):
                if m in B: x = x - B[m] @ (B[m].T @ x)
            e, u = torch.linalg.eigh(x.T @ x); F[m] = (x, e, u); cand += [(z, m) for z in e.tolist()]
        cand.sort(reverse=True); top = cand[0][0] if cand else 0.; k = {}
        for z, m in cand[:delta]:
            if z > 100 * s.eps * top and z > 1e-26: k[m] = k.get(m, 0) + 1
        new = {m: dm.get(m, 0) + k.get(m, 0) for m in [*dm, *[z for z in k if z not in dm]]}; yz = full(new); v = Bv.new_zeros(yz.size); Zc = yz.cols(v); R = {}
        for m, q in k.items():
            x, e, u = F[m]; x = s.orth(x @ u[:, -q:])
            if m in B: x = s.orth(x - B[m] @ (B[m].T @ x))
            R[m] = x
        for m in new:
            x = torch.cat([z for z in (B.get(m), R.get(m)) if z is not None], 1)
            if right: Zc[m].copy_(x.T)
            else: R[m] = x
        return (yz, Zc) if right else (yz, yz.cols(yz.flat(R, Bv)))
    def cut(s, M, chi):                                                                              # M[m]: (kept side) x (bond); isometry U, remainder U^T M, discarded weight
        F = {}; sv = []; tot = 0.
        for m, x in M.items(): x = x.double(); side = x.shape[1] <= x.shape[0]; e, u = torch.linalg.eigh(x.T @ x if side else x @ x.T); F[m] = (side, u); e = e.clamp(min=0).tolist(); tot += sum(e); sv += [(z, m) for z in e]
        sv.sort(key=lambda z: -z[0]); keep = {}; kept = 0.
        for z, m in sv[:chi]:
            if z > 1e-14 * tot: keep[m] = keep.get(m, 0) + 1; kept += z
        U, C = {}, {}
        for m, n in keep.items(): side, u = F[m]; u = u[:, -n:].flip(1); x = M[m].double(); a = s.orth(x @ u if side else u); C[m] = (a.T @ x).to(s.dt); U[m] = a.to(s.dt)
        return U, C, max(1 - kept / tot, 0.), {m: n for m, n in keep.items()}
    def half1(s, chi, delta, tol=1e-6, nmax=6, sites=None):                                          # one-site half sweep from the end where the centre is (sites: only these, left to right, for timing); delta: new states per bond (0: no change of the bond spaces)
        right = s.centre == 0 or sites is not None; E = s.load(sites[0]) if sites else s.edge(not right); E['unit'] = True; y, C = s.site(sites[0] if sites else s.centre); dw, bd, es = 0., 0, []
        for i in sites or (range(s.N - 1) if right else range(s.N - 1, 0, -1)):
            t = time.time(); j = i + 1 if right else i - 1; yn, Cn = s.site(j); F = s.load(i + 2 if right else i - 1); F['unit'] = True; t = s.tick('t_io', t)
            if delta: yn, Cn = s.extend(right, i, y, C, yn, Cn, E, F, delta); t = s.tick('t_exp', t)
            dm = yn.dl if right else yn.dr; G = s.envr(j, yn, Cn, yn, Cn, F) if right else s.envl(j, yn, Cn, yn, yn.rows(Cn), F); G['unit'] = True; t = s.tick('t_env', t)
            yc = Lay(keys1(y.dl, dm), y.dl, dm) if right else Lay(keys1(dm, y.dr), dm, y.dr); v = next(iter(C.values())).new_zeros(yc.size); D = yc.cols(v)
            for k in y.keys: a = y.block(C, k); yc.block(D, k)[:a.shape[0], :a.shape[1]].copy_(a)
            L, R = (E, G) if right else (G, E); e, v, res = s.ground(lambda x: yc.flat(s.act(i, 1, yc, yc, yc.cols(x), L, R), x), v, tol, nmax); es.append(e); t = s.tick('t_mv', t); D = yc.cols(v)
            U, W, d, new = s.cut(yc.rows(D) if right else {l: x.T for l, x in D.items()}, chi); dw, bd = max(dw, d), max(bd, sum(new.values())); like = v
            if right:
                yu = Lay(keys1(yc.dl, new), yc.dl, new); u = yu.flat(U, like); s.put(i, yu, u); uc = yu.cols(u); y = Lay(keys1(new, yn.dr), new, yn.dr); cv = like.new_zeros(y.size); C = y.cols(cv); M = {m: W[m] @ Cn[m] for m in new}
                for k in y.keys: y.block(C, k).copy_(yn.block(M, k))
                t = s.tick('t_svd', t); E = s.envl(i, yu, uc, yu, U, E); E['unit'] = True
            else:
                yu = Lay(keys1(new, yc.dr), new, yc.dr); u = like.new_zeros(yu.size); uc = yu.cols(u); T = {m: x.T for m, x in U.items()}
                for k in yu.keys: yu.block(uc, k).copy_(yc.block(T, k))
                s.put(i, yu, u); K = yn.rows(Cn); y = Lay(keys1(yn.dl, new), yn.dl, new); cv = like.new_zeros(y.size); C = y.cols(cv)
                for k in y.keys: q = yn.row[k]; y.block(C, k).copy_(K[k[-1]][q:q + yn.dl[k[0]]] @ W[k[-1]].T)
                t = s.tick('t_svd', t); E = s.envr(i, yu, uc, yu, uc, E); E['unit'] = True
            t = s.tick('t_env', t); s.save(i + 1 if right else i, E); s.put(j, y, cv); s.centre = j; s.tick('t_io', t)
            if s.trace: s.trace(i)
        return es, dw, bd
    def half2(s, chi, tol=1e-6, nmax=6, sites=None):                                                             # two-site half sweep without noise; the discarded weight is the usual one
        right = s.centre == 0 or sites is not None; E = s.load(sites[0]) if sites else s.edge(not right); E['unit'] = True; dw, bd, es = 0., 0, []
        for i in sites or (range(s.N - 1) if right else range(s.N - 2, -1, -1)):
            t = time.time(); (ya, A), (yb, B) = s.site(i), s.site(i + 1); F = s.load(i + 2 if right else i); F['unit'] = True; L, R = (E, F) if right else (F, E); t = s.tick('t_io', t); keys = [(l, p, m, p2, r) for l in ya.dl for p in P for m in couple(l, p) for p2 in P for r in couple(m, p2) if r in yb.dr]
            y = Lay(keys, ya.dl, yb.dr); v = next(iter(A.values())).new_zeros(y.size); C = y.cols(v)
            for k in keys:
                if (k[:3]) in ya.col and k[2:] in yb.col: y.block(C, k).copy_(ya.block(A, k[:3]) @ yb.block(B, k[2:]))
            e, v, res = s.ground(lambda x: y.flat(s.act(i, 2, y, y, y.cols(x), L, R), x), v, tol, nmax); es.append(e); t = s.tick('t_mv', t); C = y.cols(v); one = {k[2]: 1 for k in keys}; ro, co = Lay(keys1(y.dl, one), y.dl, one), Lay(keys1(one, y.dr), one, y.dr); M = {m: v.new_zeros(ro.hei[m], co.wid[m]) for m in one}
            for k in keys: q, c = ro.row[k[:3]], co.col[k[2:]]; M[k[2]][q:q + y.dl[k[0]], c:c + y.dr[k[-1]]].copy_(y.block(C, k))
            U, W, d, new = s.cut(M if right else {m: x.T for m, x in M.items()}, chi); dw, bd = max(dw, d), max(bd, sum(new.values())); X, Z = (U, W) if right else ({m: x.T for m, x in W.items()}, {m: x.T for m, x in U.items()}); ya = Lay(keys1(y.dl, new), y.dl, new); a = ya.flat(X, v); yb = Lay(keys1(new, y.dr), new, y.dr); b = v.new_zeros(yb.size); B = yb.cols(b)
            for k in yb.keys: yb.block(B, k).copy_(co.block(Z, k))
            s.put(i, ya, a); s.put(i + 1, yb, b); t = s.tick('t_svd', t)
            if right and i + 2 < s.N: E = s.envl(i, ya, ya.cols(a), ya, X, E); E['unit'] = True; s.save(i + 1, E)
            if not right and i: E = s.envr(i + 1, yb, B, yb, B, E); E['unit'] = True; s.save(i + 1, E)
            s.tick('t_env', t)
        s.centre = s.N - 1 if right else 0; return es, dw, bd
    def blocks(s, i): y, C = s.site(i); return {k: y.block(C, k) for k in y.keys}                      # one site on the device, for measure.Sites
    def tensors(s):                                                                                  # blocks (l,p,r), e.g. for measure.Chain
        if s.dev.type == 'cuda': torch.cuda.synchronize()
        out = []
        for y, v in s.A: C = y.cols(v); out.append({k: y.block(C, k) for k in y.keys})
        return out
