"""Tests of check.py: deliberately wrong certificates and wrong calls.  usage: python3 test_checker.py   (about 45 minutes)"""
import json, os, subprocess, sys, tempfile
here=os.path.dirname(os.path.abspath(__file__)); A,B,C=(os.path.join(here,f) for f in ('cert_a.json','cert_b.json','cert_c.json'))
def run(args,env=None,opt=()):
    p=subprocess.run([sys.executable,*opt,os.path.join(here,'check.py'),*args],capture_output=True,text=True,env=env)
    run.out=p.stdout; return p.returncode,(p.stdout.strip().split('\n') or [''])[-1]
def change(f,p=A):
    c=json.load(open(p)); f(c); return c
def scale(k,p,q): return lambda c:c['beta'].update({k:c['beta'][k]*p//q})
BAD={'one value 3% too small':scale('3,1',97,100),'one value 3% too large':scale('35,20',103,100),'U too small':lambda c:c.update(U='78/5'),
 'S0 below the sum':lambda c:c.update(S0='412/125'),'S0 so large that D < 0':lambda c:c.update(S0='21/5'),'tail constant too small':lambda c:c.update(C='1/10'),
 'negative value':lambda c:c['beta'].update({'5,5':-1}),'floating-point value':lambda c:c['beta'].update({'5,5':1.5}),'missing value':lambda c:c['beta'].pop('7,3'),
 'extra value':lambda c:c['beta'].update({'3,7':5}),'unknown key':lambda c:c.update(note='x')}
FAR,SELF='-1,-1;0,1;far','-3,-3;0,1;-3,-3'
BADC={'link: U too small':lambda c:c.update(U='149/10'),'link: D_1 too large':lambda c:c.update(D='3/4'),'link: one beta value 3% too small':scale('3,1',97,100),
 'link: one value in the outer table 3% too large':scale('50,20',103,100),'link: tail constant too small':lambda c:c.update(C='1/2'),'link: one link function 2% larger':lambda c:c['link'][FAR].__setitem__(0,c['link'][FAR][0]*102//100),
 'link: all potentials removed':lambda c:[x.__setitem__(1,0) for x in c['link'].values()],'link: Q > 1/2':lambda c:c.update(Q='3/5'),
 'link: window too small':lambda c:c.update(W=3),'link: BM too small':lambda c:c.update(BM=8),'link: a link function > 1':lambda c:c['link'][FAR].__setitem__(0,2**24+1),
 'link: second entry of the same orbit':lambda c:c['link'].update({'far;0,1;-1,-1':[2**23,0]}),'link: potential of a self-reversed link not 0':lambda c:c['link'].update({SELF:[c['link'][SELF][0],5]}),'link: missing value':lambda c:c['beta'].pop('7,3')}
# overflow of 64-bit numbers in ctx.c: here the output line of one single condition must show the violation (an earlier version of ctx.c failed in the first two; -2^41 = -2.199023e+12 stands for a number out of range)
RANGE={'link: beta and C multiplied by 2.6, all 385 inequalities (C2) violated':(lambda c:(scale2(c),c.update(C='13/5')),'(C2) all contexts: 385 inequalities, 385 violated'),
 'link: phi = -16 and G = 1 for one link, out of range in the inequality for |B|_inf > 200':(lambda c:c['link'].update({FAR:[2**24,2**28]}),'(C1) |B|_inf > 200, inequality (2): 1 inequalities, 1 violated, smallest slack/beta = -2.199023e+12'),
 'link: U = 1000 and D = 10^6, outside the range of ctx.c':(lambda c:c.update(U='1000',D='1000000'),'out of the range of ctx.c')}
def scale2(c): c['beta']={k:v*26//10 for k,v in c['beta'].items()}
ok=True
def expect(name,got,code,verdict=''):
    global ok; good=got[0]==code and verdict in got[1]; ok&=good; print(f'{"pass" if good else "FAIL"}  {name}: exit {got[0]}, {got[1]}',flush=True)
with tempfile.TemporaryDirectory() as d:
    def write(n,c): p=os.path.join(d,n); json.dump(c,open(p,'w')); return p
    for i,(name,f) in enumerate(BAD.items()): expect(name,run([write(f'{i}.json',change(f)),B]),1,'REJECTED')
    for i,(name,f) in enumerate(BADC.items()): expect(name,run([write(f'c{i}.json',change(f,C))]),1,'REJECTED')
    for i,(name,(f,line)) in enumerate(RANGE.items()): g=run([write(f'r{i}.json',change(f,C))]); expect(name,g if line in run.out else (g[0],'the expected line is missing: '+line),1,'REJECTED')
    expect('S0 larger than required but valid',run([write('s.json',change(lambda c:c.update(S0='33/10'))),B,C]),1,'not the three')
    expect('link: D_1 smaller than required but valid',run([A,B,write('d.json',change(lambda c:c.update(D='1/10'),C))]),1,'not the three')
    junk=os.path.join(d,'junk.json'); open(junk,'w').write('not json')
    expect('not a JSON file',run([junk,B]),1); expect('file does not exist',run([os.path.join(d,'none.json'),B]),1)
    expect('only one of the three files',run([C]),1); expect('only two of the three files',run([A,B]),1); expect('one file twice',run([A,B,B]),1); expect('four files',run([A,B,B,B]),1)
    expect('option --other',run(['--other',B]),4); expect('option --other, link certificate',run(['--other',C]),4); expect('no arguments',run([]),2); expect('unknown option',run(['--all',A,B,C]),2)
    expect('gcc missing',run([A,B,C],env={**os.environ,'PATH':d}),3); expect('gcc missing, link certificate first',run([C,A,B],env={**os.environ,'PATH':d}),3); expect('python -O',run([A,B,C],opt=('-O',)),3)
    expect('the three certificates in another order',run([C,B,A]),0)
print('ALL TESTS PASSED' if ok else 'SOME TESTS FAILED'); sys.exit(0 if ok else 1)
