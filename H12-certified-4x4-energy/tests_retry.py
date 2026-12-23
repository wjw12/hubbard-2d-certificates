"""A block stopped by a program error is started again once. Errors are injected here (3+3 electrons, CPU):
only a complete second attempt may count.

    python tests_retry.py cert_3up3down/certificate.json
"""
import contextlib, io, json, os, sys, tempfile
import check as c
cert, bad = sys.argv[1], 0
real_run, real_schur, real_s1 = c.run_block, c.schur, c.step1
def go(what, want, log=None):
    calls.clear(); buf = io.StringIO(); sys.argv = ['check.py', cert, '--cpu'] + (['--log', log] if log else [])
    with contextlib.redirect_stdout(buf):
        try: c.main(); code = 0
        except SystemExit as e: code = e.code or 0
    out = buf.getvalue().strip().split('\n')
    good = code == want[0] and out[-1].startswith(want[1])
    global bad
    bad += not good
    print('ok ' if good else 'BAD', what, '| exit', code, '|', [l.strip() for l in out if 'ERROR' in l or 'FAIL' in l], '|', out[-1][:150], flush=True)
    return out
calls = []
def inject(fn, when, exc, mode='before'):
    def f(*a):
        calls.append(1)
        if len(calls) in when:
            if mode == 'after': fn(*a)
            raise exc
        return fn(*a)
    return f
L = os.path.join(tempfile.mkdtemp(), 'blocks.jsonl')
c.schur = inject(real_schur, {5}, MemoryError('injected'), 'after'); go('one error at the end of the elimination, one block', (0, 'TEST CASE'), L)
r = [json.loads(l) for l in open(L)]; print('   log:', len(r), 'blocks, pass', sum(x['pass'] for x in r), 'with error', [(x['block'], x['error'], x['pass'], 'schur_bound' in x) for x in r if 'error' in x])
c.schur = real_schur
c.run_block = inject(real_run, {1, 3, 5}, RuntimeError('injected'), 'after'); go('attempt 1 lost after the block had passed, three blocks', (0, 'TEST CASE'))
c.run_block = inject(real_run, {7, 8}, MemoryError('injected'), 'after'); go('both attempts of one block lost', (1, 'NOT PROVED, blocks failed'))
c.run_block = inject(real_run, set(range(1, 65)), MemoryError('injected')); go('error in every attempt', (1, 'NOT PROVED, blocks failed'))
c.run_block = real_run
def refuse(*a): raise c.Rejected('test refused')
c.step1 = inject(real_s1, {4}, c.Rejected('test refused')); go('a refused block is not started again', (1, 'NOT PROVED, blocks failed')); bad += len(calls) != 32; print('   step-1 calls:', len(calls), '(32 expected)')
c.step1 = inject(real_s1, {4}, MemoryError('injected')); s = c.step1
c.step1 = lambda *a: refuse() if len(calls) == 4 and not calls.append(1) else s(*a); go('error, then the second attempt is refused', (1, 'NOT PROVED, blocks failed'))
print('TEST FAILED' if bad else 'all as expected')
sys.exit(bad > 0)
