#!/usr/bin/env python3
"""Tests of the parts of check_field.py that differ from check_dressed.py.   usage: test_field.py CERTDIR   (ops.json and one f_*.npz with one vertex, mu_up != mu_down)
1 the reduction of spin >= 2 against the average P with weight 1+3cos, in a polarised free-fermion state;  2 energy-entropy expressions and squares are >= 0 in
polarised thermal states, for both spins, and a wrong chemical potential is noticed;  3 altered files are rejected or give another bound;  4 altered operators are
rejected;  5 made-up lists of cells: only complete covers with one strip, one amplitude and all bounds below 16T/pi are accepted;
6 rounding of printed bounds, and the program as a whole on damaged folders."""
import sys,os,io,contextlib,random,json,glob,numpy as np
D=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.argv=['x']; import check_field as ck
F=ck.F; random.seed(3); rng=np.random.default_rng(3); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons; NM=len(mons)
def green(T,mu,N=64): k=2*np.pi*np.arange(N)/N; e=-2*np.cos(k)[:,None]-2*np.cos(k)[None,:]; return np.fft.fft2(1/(np.exp((e-mu)/T)+1)).real/N**2
def mean(m,gu,gd,c=1.):
  """<c+_P c_Q> in the state with <c+_u c_u>=gu, <c+_d c_d>=gd turned about the y axis by the angle with cosine c"""
  P,Q_=m; k=len(P)
  if k!=len(Q_): return 0.
  if not k: return 1.
  C=np.sqrt((1+c)/2); S=np.sqrt(max(0,(1-c)/2)); u=np.array([[C,-S],[S,C]]); G=np.empty((k,k))
  for i,p in enumerate(P):
    for j,q in enumerate(Q_): d=((p>>8)-(q>>8),((p>>1)&127)-((q>>1)&127)); a,b=p&1,q&1; G[i,j]=u[a,0]*u[b,0]*gu[d]+u[a,1]*u[b,1]*gd[d]
  return np.linalg.det(G)*(-1)**(k*(k-1)//2)
x,w=np.polynomial.legendre.leggauss(8)
def means(T,mu,md):
  gu,gd=green(T,mu),green(T,md); E=np.array([mean(m,gu,gd) for m in mons]); return E,gu,gd
# 1
E,gu,gd=means(.5,.7,-1.5); ks=random.sample(range(len(mons)),2500); PE={k:sum(wi/2*(1+3*xi)*mean(mons[k],gu,gd,xi) for xi,wi in zip(x,w)) for k in ks}; need={i for k in ks for i in full[k]}-set(PE); PE.update({k:sum(wi/2*(1+3*xi)*mean(mons[k],gu,gd,xi) for xi,wi in zip(x,w)) for k in need})
e1=max(abs(PE[k]-sum(float(b)*PE[i] for i,b in full[k].items())) for k in ks); e0=max(abs(E[k]-sum(float(b)*E[i] for i,b in full[k].items())) for k in ks); nz=sum(1 for k in ks if full[k]!={k:1}); print('1 spin reduction: %d of %d monomials reduced, error in P(state) %.1e, in the state itself %.1e'%(nz,len(ks),e1,e0)); assert e1<1e-10 and nz>100 and e0>1e-4
# 2, U = 8 does not enter the means: for free fermions use the commutator without U.  Rebuild with comH at U = 0 for the energy-entropy blocks
ops=[b for b in json.load(open(D+'/ops.json'))['blocks'] if b['kind']=='eeb']; eb=[e for e in BL if e['kind']=='eeb']; n0=len(mons)
for b,e in zip(ops,eb): g=[h[0] for h in b['H']]; chi=[h[1] for h in b['H']]; o=[ck.poly(p) for p in b['ops']]; e['C0']=ck.pairs([ck.adj(p) for p in o],[[ck.act(a,p) for a in g] for p in (ck.comH(q,0) for q in o)],chi); e['C0F']=ck.flip_entries(e['C0'])
def val(v): return sum(float(F(int(q),1<<(2*ck.SH+ck.QB)))*E[k] for k,q in enumerate(v) if q)
lo=9.; bad=9.; cnt=0
for T,mu,md in((.25,1.,-2.),(.319,5.,0.),(.6,-3.,2.)):
  E,gu,gd=means(T,mu,md)
  for e in eb:
    for s,m in((0,mu),(1,md)):
      sv=(e['C'],e['F']['C']); e['C'],e['F']['C']=e['C0'],e['C0F']
      for _ in range(3):
        R=np.rint(rng.normal(size=(1,1,e['n']))*2.**(ck.SH-3)).astype(np.int64); L=[]
        for x0 in (F(-6),F(-4),F(-2),F(0),F(2),F(4),F(6)): L.append(val(ck.eeb(e,s,R,x0,F(T).limit_denominator(1000),F(m),len(mons)))); 
        lo=min(lo,min(L)); bad=min(bad,min(val(ck.eeb(e,s,R,x0,F(T).limit_denominator(1000),F(m)-6*e['ch'],len(mons))) for x0 in (F(-2),F(0),F(2)))); cnt+=1
      e['C'],e['F']['C']=sv
sq=min(val(ck.contract(ck.part(e,'G',s),ck.gram(np.rint(rng.normal(size=(1,e['n']))*2.**(ck.SH-3)).astype(np.int64))*ck.QC,len(mons))) for e in BL for s in((0,1) if e['two'] else (0,)))
print('2 %d vectors: smallest energy-entropy value %.2e (chemical potential shifted by 6: %.2e); smallest square %.2e'%(cnt,lo,bad,sq)); assert lo>-1e-6 and bad<-1e-3 and sq>-1e-9
# 3
import tempfile,shutil
fn=glob.glob(D+'/f_*.npz'); assert len(fn)==1; Z=dict(np.load(fn[0])); assert len(Z['vertices'])==1 and Z['vertices'][0,0]!=Z['vertices'][0,1]
def cell(change=None):
  z=dict(Z); t=tempfile.mkdtemp()
  if change: change(z)
  np.savez(t+'/f.npz',**z)
  try: r=ck.cell(t+'/f.npz',BL,ST,Q,full); return ' '.join('%.6f'%v for _,v in r[4])
  except (ck.Bad,ValueError,KeyError) as e: return 'rejected (%s: %s)'%(type(e).__name__,e)
  finally: shutil.rmtree(t)
def put(name,f):
  def g(z): a=z[name].copy(); r=f(a); z[name]=a if r is None else r
  return g
def inc(ix,v):
  def f(a): a[ix]+=v
  return f
def spins(a): a[:,2]=1-a[:,2]
def noD(z): z['unbounded']=np.zeros(0,np.int64)
def both(*l):
  def g(z):
    for f in l: f(z)
  return g
ref=cell(); print('3 unchanged ->',ref); need_=lambda n,r,rej: (print('3',n,'->',r,flush=True),(r.startswith('rejected') if rej else r!=ref) or sys.exit('TEST FAILED: '+n))
need_('unbounded in all directions',cell(lambda z:z.update(unbounded=np.arange(4))),1); need_('unbounded the wrong way',cell(lambda z:z.update(unbounded=np.array([0]))),1); need_('spin labels exchanged',cell(put('eblocks',spins)),1)
need_('spin labels exchanged, bounded cell',cell(both(put('eblocks',spins),noD)),0); need_('vertex moved by (3,3)',cell(put('vertices',inc((0,slice(None)),3000))),0); need_('mu_up and mu_down exchanged',cell(put('vertices',lambda a:a[:,::-1].copy())),0)
need_('vertices as floats',cell(put('vertices',lambda a:a/1000.)),1); need_('vertex far away',cell(put('vertices',inc((0,0),10**6))),1); need_('one vector entry changed',cell(put('E0',inc((0,0,0),1<<33))),0); need_('one square entry changed',cell(put('R0_0',inc((0,0,0),1<<32))),0)
need_('one multiplier changed',cell(put('lam0',inc(0,1<<32))),0); need_('multipliers missing',cell(lambda z:z.pop('lam1')),1); need_('spin label 2',cell(put('blocks0',inc((0,1),2))),1); need_('spin label 1 on a block that is the same for both spins',cell(lambda z:z.update(blocks0=np.array([[next(i for i,e in enumerate(BL) if not e['two']),1]]))),1)
need_('huge entry',cell(put('R0_0',inc((0,0,0),1<<50))),1); need_('another amplitude',cell(lambda z:z.update(a=np.array(-100))),0); need_('amplitude outside the range',cell(lambda z:z.update(a=np.array(-300))),1); need_('strip reversed',cell(put('strip',lambda a:a[::-1].copy())),1); need_('NaN strip',cell(put('strip',lambda a:a*np.nan)),1)
# 4
O=json.load(open(D+'/ops.json')); eb=next(b for b in O['blocks'] if b['kind']=='eeb'); tr=next(b for b in O['blocks'] if b['name']=='p1')
def ops(b,op,**kw):
  sv=(list(ck.mons),dict(ck.ids),dict(ck.memo)); t=tempfile.mkdtemp(); json.dump(dict(U=kw.get('U',8),blocks=[dict(b,ops=[op])],stationary=kw.get('st',[])),open(t+'/ops.json','w'))
  try:
    with contextlib.redirect_stderr(io.StringIO()): ck.load_ops(t); return 'accepted'
  except ck.Bad as e: return 'rejected (%s)'%e
  finally: shutil.rmtree(t); ck.mons[:]=sv[0]; ck.ids.clear(); ck.ids.update(sv[1]); ck.memo.clear(); ck.memo.update(sv[2])
E8=dict(eb,H=[[0,1]]); cu=[1,0,0,0]; r4=[('c_up',ops(E8,[[1,[cu]]]),0),('c+_d c_d c_u on three sites, spin 1/2 and 3/2',ops(E8,[[1,[[0,1,0,0],[1,1,1,0],[1,0,2,0]]]]),1),('sum_s c+_s c_s c_u, spin 1/2',ops(E8,[[1,[[0,1,0,0],[1,1,1,0],[1,0,2,0]]],[1,[[0,0,0,0],[1,0,1,0],[1,0,2,0]]]]),0),
 ('c_d as a lowering operator of spin up',ops(E8,[[1,[[1,1,0,0]]]]),1),('n_u - n_d as a spin 0 square',ops(dict(E8,kind='sos'),[[1,[[0,0,0,0],[1,0,0,0]]],[-1,[[0,1,0,0],[1,1,0,0]]]]),1),('c_u c_u, spin 1',ops(dict(E8,kind='sos'),[[1,[cu,[1,0,1,0]]]]),0),('c+_d c+_d c_u, 2S_z = -3',ops(dict(E8,kind='sos'),[[1,[[0,1,0,0],[0,1,1,0],cu]]]),1),('U = 7',ops(E8,[[1,[cu]]],U=7),1),('stationarity of c+_u c_d',ops(E8,[[1,[cu]]],st=[[[0,0,0,0],[1,1,1,0]]]),1)]
for n,r,rej in r4: print('4',n,'->',r); assert r.startswith('rejected')==bool(rej),n
d=ck.dressed(8); assert not any(ck.lower(p) or ck.lower(ck.flips(p)) for p in d); b=dict(d[1]); k=next(k for k in b if any(a&1 for a in k[0])); b[k]+=1; assert ck.lower(b) or ck.lower(ck.flips(b)); print('4 the parts of Q are singlets, an altered one is not')
# 5
Hs=F(2); ms=[F(-1),F(1,4),F(3,4),F(5,4),F(7,4),F(9,4),F(3),F(4)]; T1,T2=F(1,4),F(319,1000); G=[([(m+Hs,m-Hs) for m in (a,b)],[],True) for a,b in zip(ms,ms[1:])]+[([(F(1),F(-3))],[0,2],True)]+[([(F(u),F(d))],[1,2],False) for u,d in ((1,-2),(2,-1),(3,0),(4,1),(5,2))]
import angular; nb={}
def V(l,k=1.24,a=-160,t=(T1,T2),mod=None):
  done=[[t,a,v,d,[(T,F(k).limit_denominator(10**6)) for _ in v for T in t],s] for v,d,s in l]
  if mod: mod(done)
  o=io.StringIO()
  try:
    with contextlib.redirect_stdout(o): ck.verdict(done)
    return 'ACCEPTED' if 'ACCEPTED' in o.getvalue() else 'none'
  except ck.Bad as e: return 'rejected: %s'%e
def T_(n,r,ok): print('5',n,'->',r,flush=True); assert (r=='ACCEPTED')==ok,n
T_('the 13 cells',V(G),True); T_('other order',V(G[::-1]),True); r=[V(G[:i]+G[i+1:]) for i in range(13)]; print('5 one cell left out: accepted',sum(x=='ACCEPTED' for x in r),'of 13'); assert 'ACCEPTED' not in r
e=F(1,10**4); sh=lambda i,du,dd:[(([(u+du,w+dd) for u,w in v]) if j==i else v,d,s) for j,(v,d,s) in enumerate(G)]
T_('quadrant q2 moved up by 1e-4 in mu_up',V(sh(9,e,0)),False); T_('the same cell moved down (larger)',V(sh(9,-e,0)),True); T_('strip s3 lowered by 1e-4 in h (its point mu = 1, h = 2 is needed)',V(sh(2,-e,e)),False); T_('strip s4 lowered by 1e-4 in h (the quadrants cover h >= 1.75 there)',V(sh(3,-e,e)),True); T_('strip s4 lowered by 0.2501 in h',V(sh(3,-F(2501,10**4),F(2501,10**4))),False); T_('half-infinite cell moved down by 1e-4',V(sh(7,-e,-e)),False)
T_('strips without the mirrored vertices',V([(v,d,False) for v,d,s in G]),False); T_('quadrants without unbounded directions',V([(v,[],s) for v,d,s in G]),False)
def one(i,v): 
  def f(d): d[i][4][0]=(d[i][4][0][0],v)
  return f
T_('one bound at 16T/pi',V(G,mod=one(3,F(12733,10000))),False); T_('one bound 0',V(G,mod=one(8,F(0))),False); T_('one bound negative',V(G,mod=one(8,F(-1))),False)
T_('one cell with another amplitude',V(G,mod=lambda d:d[4].__setitem__(1,-150)),False); T_('one cell with another strip',V(G,mod=lambda d:d[4].__setitem__(0,(T1,F(3,10)))),False); T_('strip ends at 0.3',V(G,t=(T1,F(3,10))),False); T_('no cells',V([]),False); T_('T = 0.2, a = 200, small bounds: angular part',V(G,k=.9,a=200,t=(F(1,5),T2)),False)
# ---- 6 the program as a whole on damaged folders: exit code 1, last line REJECTED, no line of its own that begins with ACCEPTED, no traceback
import subprocess
x=F(10134989059,10**10); assert (ck.down(x),ck.up(x),ck.down(F(1,4),3),ck.up(F(1,4),3),ck.down(F(-1,3),2),ck.up(F(-1,3),2),ck.down(F(1,200),2))==('1.013498','1.013499','0.250','0.250','-0.34','-0.33','0.00')      # printed bounds are rounded to the safe side
def whole(name,change=None,ops=None,raw=None,fname='f_x.npz'):
  t=tempfile.mkdtemp(); o=dict(U=8,blocks=[dict(kind='eeb',H=[[0,1]],ops=[[[1,[[1,0,0,0]]]]])],stationary=[]); z=dict(strip=np.array([.25,.319]),a=np.array(0),vertices=np.array([[0,-1000]]),unbounded=np.zeros(0,np.int64),eblocks=np.zeros((0,3),np.int64),**{k+c:np.zeros((0,2) if k=='blocks' else 0,np.int64) for k in('blocks','lam') for c in '01'})
  if change: change(z)
  if ops!='none': open(t+'/ops.json','w').write(ops or json.dumps(o))
  np.savez(t+'/x.npz',**z); os.rename(t+'/x.npz',os.path.join(t,fname))
  if raw is not None: open(os.path.join(t,fname),'wb').write(raw)
  r=subprocess.run([sys.executable,os.path.join(HERE,'check_field.py'),t],capture_output=True,text=True); shutil.rmtree(t); l=r.stdout.replace(t,'DIR').splitlines(); print('6',name,'->',l[-1] if l else '',flush=True)
  assert r.returncode==1 and l and l[-1].startswith('REJECTED') and not any(x.startswith('ACCEPTED') for x in l) and 'Traceback' not in r.stderr,name; return l
l=whole('weak file with a line break in its name',fname='f_x\nACCEPTED: all.npz'); assert any(x.startswith("'f_x\\nACCEPTED") for x in l)
for x,n in ((np.nan,'NaN'),(np.inf,'infinity')): whole(n+' in the range',lambda z:z['strip'].__setitem__(0,x))
whole('range as text',lambda z:z.update({'strip':z['strip'].astype(str)})); whole('range as objects',lambda z:z.update({'strip':z['strip'].astype(object)})); whole('no range',lambda z:z.pop('strip'))
whole('no ops.json',ops='none'); whole('NaN in ops.json',ops='{"U":NaN}'); whole('ops.json is not JSON',ops='ACCEPTED'); whole('the file is no archive',raw=b'ACCEPTED'); whole('empty file',raw=b'')
print('ALL TESTS PASSED')
