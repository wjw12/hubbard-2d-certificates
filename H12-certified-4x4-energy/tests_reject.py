#!/usr/bin/env python3
"""The checker must refuse wrong input, for the right reason, with a nonzero exit status and without printing PROVED.

    python tests_reject.py small cert_3up3down/certificate.json [--cpu]     3+3 electrons, complete runs
    python tests_reject.py large cert/certificate.json [--cpu]              7+7 electrons, tests of the input
    python tests_reject.py solve cert/certificate.json [--cpu]              7+7 electrons, also two runs of the ground block
"""
import contextlib, io, json, os, shutil, subprocess, sys, tempfile
from fractions import Fraction as Fr
import numpy as np
import check as c

kind, source, extra = sys.argv[1], sys.argv[2], [x for x in sys.argv if x == "--cpu"]
cert, here = json.load(open(source)), os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
vec = np.load(os.path.join(os.path.dirname(os.path.abspath(source)), cert["vector"]))
WORDS = ("PROVED", "TEST CASE", "INCOMPLETE", "RESUMED", "FAIL", "CLAIM", "refuses")


def write(change, vector=None):
    np.save(f"{tmp}/v.npy", vec if vector is None else vector)
    json.dump({**cert, "vector": "v.npy", **change}, open(f"{tmp}/c.json", "w"))


def run(change, *opts, vector=None):
    """exit status and the decisive lines of the output"""
    write(change, vector)
    out, argv = io.StringIO(), sys.argv
    sys.argv = ["check.py", f"{tmp}/c.json", *extra, *opts]
    try:
        with contextlib.redirect_stdout(out):
            c.main()
        status = 0
    except SystemExit as e:
        status = e.code
    except Exception as e:                           # an uncaught error also ends the program with status 1
        status = 1
        out.write(f"\nFAIL {type(e).__name__}: {e}")
    finally:
        sys.argv = argv
    return status, " | ".join(l.strip() for l in out.getvalue().splitlines() if any(k in l for k in WORDS))


def expect(what, result, status, word):
    code, text = result
    good = code == status and word in text and (status == 0 or "PROVED for" not in text)
    print(f"{'ok ' if good else 'BAD'} {what}: exit {code}: {text[:260]}", flush=True)
    if not good:
        sys.exit("TEST FAILED")


_init = c.Species.__init__
def flipped(self, n):
    """one hop and its reverse with the wrong sign; the hopping matrix stays symmetric"""
    _init(self, n)
    a = 5
    b = self.to[self.ptr[a]]
    back = [i for i in range(self.ptr[b], self.ptr[b + 1]) if self.to[i] == a][0]
    self.sg[self.ptr[a]] *= -1
    self.sg[back] *= -1


def optimized(*opts):
    """a separate process with python -O"""
    p = subprocess.run([sys.executable, "-O", f"{here}/check.py", f"{tmp}/c.json", *extra, *opts], capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()


def forged(names):
    key = [cert[k] for k in ("n", "U", "e1", "Kcut", "z", "nu", "ground_block")]
    open(f"{tmp}/forged", "w").writelines(json.dumps({"block": b, "cert": key, "pass": True}) + "\n" for b in names)
    return "--log", f"{tmp}/forged"


def lowest(name):
    """integer trial vector close to the lowest state of a block"""
    from scipy.sparse.linalg import LinearOperator, eigsh
    B = c.Block(c.Species(cert["n"]), dict(c.blocks())[name], cert["U"])
    (p, q), w = B.csr(0, B.n, 0, B.n), np.sqrt(B.om)

    def H(v):
        v, y = np.ascontiguousarray(v.ravel() / w)[:, None], np.zeros((B.n, 1))
        c._mul(B.n, 1, p, q, True, (B.U * B.D).astype(float), 1.0, v, y)
        return y[:, 0] * w

    e, v = eigsh(LinearOperator((B.n, B.n), H, dtype=float), k=1, which="SA", ncv=40, tol=1e-10)
    return np.rint(v[:, 0] / w / np.abs(v[:, 0] / w).max() * 2 ** 30).astype(np.int64)


names = [b for b, _ in c.blocks()]
edge, poor = vec.astype(np.int64), np.zeros_like(vec)
edge[np.argmax(np.abs(vec))] = -2 ** 63
poor[-40:] = 1
damaged = vec.copy()
damaged[np.argmax(np.abs(vec))] = 0
wide = dict(claim=["-1000", "1000"])

# input tests, the same for both sizes
expect("damaged vector", run({}, vector=damaged), 1, "does not follow")
expect("vector entry -2^63", run(wide, vector=edge), 1, "2^50")
expect("poor vector (Rayleigh quotient above nu)", run(wide, vector=poor), 1, "below nu")
expect("zero vector", run(wide, vector=np.zeros_like(vec)), 1, "not all zero")
expect("vector of floats", run(wide, vector=vec.astype(float) * np.nan), 1, "integer vector")
expect("vector too short", run(wide, vector=vec[:-1]), 1, "length of the block")
expect("claimed interval too narrow", run(dict(claim=[cert["claim"][1]] * 2)), 1, "does not follow")
for K in (cert["Kcut"] + 1, cert["Kcut"] + 1.9999, float("nan"), -26, 2):
    expect(f"cut {K}", run(dict(Kcut=K)), 1, "even integer")
for t in ([float("nan")], [float("inf")], [-1.0], [0.0], []):
    expect(f"shifts {t}", run(dict(tau=t)), 1, "tau")
expect("threshold z above e1", run(dict(z="0")), 1, "z, nu < e1")
expect("threshold with denominator 3", run(dict(z="-35/3")), 1, "denominator")
expect("unknown ground block", run(dict(ground_block="k9")), 1, "name of the ground block")
expect("handwritten log with 32 passed blocks", run({}, *forged(names)), 3, "RESUMED RUN: 32")
write(wide, poor)
expect("python -O, poor vector, handwritten log", optimized(*forged(names)), 1, "refuses")
c.Species.__init__ = flipped
expect("one hop with the wrong sign", run(wide), 1, "exact eigenvectors")
c.Species.__init__ = _init

if kind == "small":
    expect("correct certificate", run({}, "--log", f"{tmp}/log"), 0, "TEST CASE, not the theorem: 3 up + 3 down electrons, U = 8")
    expect("the same with all blocks from its log", run({}, "--log", f"{tmp}/log"), 3, "RESUMED RUN: 32")
    keep = open(f"{tmp}/log").readlines()
    open(f"{tmp}/log", "w").writelines(keep[:5])
    expect("the same with 5 blocks from its log", run({}, "--log", f"{tmp}/log"), 3, "RESUMED RUN: 5")
    expect("one block omitted", run({}, "--only", ",".join(str(i) for i in range(32) if i != 17)), 2, names[17])
    expect("quick mode", run({}, "--quick"), 2, "INCOMPLETE")
    expect("z above a level of another block", run(dict(z="-57/4")), 1, "blocks failed: k0:D4+:+ k2:--:-")
    expect("nu above the second level of the ground block", run(dict(nu="-11")), 1, "blocks failed: k4:S4-:+")
    expect("wrong ground block", run(dict(ground_block="k0:D4+:+", **wide), vector=lowest("k0:D4+:+")), 1, "k4:S4-:+")
    # lower bound for D >= 1 against dense diagonalization, 2+2 electrons, cuts that are not even integers
    sig = {c.bitperm(s, b): (s, b) for s in c.permutations(range(4)) for b in range(16)}
    dev, sp, wrong, tried = c.Device(True), c.Species(2), 0, 0
    accepted = 0
    c.say = lambda *a: None
    for U in (1, 2, 4):
        for K in (-12, -10, -8, -11, -10.001, -9, -8.001):
            e1 = Fr(int(np.floor((U + K + 2) * 64 - 1)), 64)
            try:
                low = c.low_slater(sp, K)
            except c.Rejected:                       # step1 must refuse such a cut by itself, too
                low = c.low_slater(sp, 2 * int(np.floor(K / 2)))
            for name, g in c.blocks():
                B = c.Block(sp, g, U)
                if B.n == B.n0:
                    continue
                tried += 1
                try:
                    c.step1(B, dev, low, sig, e1, K, B.parts(np)[0], 64, {})
                except c.Rejected:
                    continue
                accepted += 1
                M, (p, q), w = np.diag((B.U * B.D).astype(float)), B.csr(0, B.n, 0, B.n), np.sqrt(B.om)
                for i in range(B.n):
                    for k in q[p[i]:p[i + 1]]:
                        M[i, k >> 1] += (-1 if k & 1 else 1) * w[i] / w[k >> 1]
                wrong += np.linalg.eigvalsh(M[B.n0:, B.n0:])[0] < float(e1) - 1e-9 or K % 2 != 0
    print(f"{'ok ' if wrong == 0 else 'BAD'} lower bound for D >= 1, 2+2 electrons: {tried} claims, {accepted} accepted, {wrong} of them wrong")
    if wrong:
        sys.exit("TEST FAILED")
elif kind == "solve":
    g, other = str(names.index(cert["ground_block"])), "k0:D4b:+"      # lowest level of the other block: -11.4030
    expect("z = -11.859375 above the ground level, another block named as ground block", run(dict(ground_block=other, nu="-91/8", **wide), "--only", g, vector=lowest(other)), 1, "blocks failed: " + cert["ground_block"])
    expect("nu = -11.375 above the second level (-11.408) of the ground block", run(dict(nu="-91/8"), "--only", g), 1, "blocks failed: " + cert["ground_block"])
shutil.rmtree(tmp)
print("all wrong inputs refused")
