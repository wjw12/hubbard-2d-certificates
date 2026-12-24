#!/usr/bin/env python3
"""Tests of check_dressed.py and angular.py.   usage: test_dressed.py CERTDIR
1 products and commutators against explicit matrices; 2 symmetry orbits, signs and spin relations in a quasi-free state;
3 the energy-entropy expression is >= 0 in thermal states of free fermions, and nearly 0 for the best vectors z_j (this fixes all signs);
4 the second-order formula of the dressed rotation on small clusters, with the operators of the checker;
5 norm bounds against numerical norms; 6 altered certificates are rejected or give another bound; 7 made-up lists of cells;
8 rounding of printed bounds, and the program as a whole on damaged folders."""
import sys,os,json,random,shutil,tempfile,itertools,numpy as np,scipy.sparse as sp
D=sys.argv[1]; sys.argv=['x',D]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import check_dressed as ck
random.seed(1); rng=np.random.default_rng(1)
# ---- 1
sites=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]; orbs=[ck.orb(s,x,y) for x,y in sites for s in(0,1)]; n=len(orbs); ix={o:i for i,o in enumerate(orbs)}
Z=sp.diags([1.,-1.]); I=sp.identity(2); a=sp.csr_matrix([[0,1.],[0,0]])
def jw(i):
  m=sp.identity(1)
  for j in range(n): m=sp.kron(m,Z if j<i else a if j==i else I)
  return m.tocsr()
c=[jw(i) for i in range(n)]; cd=[m.T.tocsr() for m in c]
def mat(p):
  o=sp.csr_matrix((2**n,2**n))
  for (P,Q),v in p.items():
    m=sp.identity(2**n,format='csr')
    for x in P: m=m@cd[ix[x]]
    for x in Q: m=m@c[ix[x]]
    o=o+v*m
  return o
def rmon(pool,k): return tuple(sorted(random.sample(pool,random.randint(0,k))))
bad=0
for _ in range(300):
  A,B,C_,E=[rmon(orbs,3) for _ in range(4)]; d={}; ck.mul(A,B,C_,E,1,d); bad=max(bad,abs(mat(d)-mat({(A,B):1})@mat({(C_,E):1})).max())
H=sp.csr_matrix((2**n,2**n)); O=orbs
for x,y in sites[1:]:
  for s in(0,1): i,j=ix[ck.orb(s,0,0)],ix[ck.orb(s,x,y)]; H=H-cd[i]@c[j]-cd[j]@c[i]
for x,y in sites: i,j=ix[ck.orb(0,x,y)],ix[ck.orb(1,x,y)]; H=H+8*cd[i]@c[i]@cd[j]@c[j]
ce=[ck.orb(0,0,0),ck.orb(1,0,0)]
for P in((),(ce[0],),(ce[1],),tuple(ce)):
  for Q in((),(ce[0],),(ce[1],),tuple(ce)):
    if P+Q: m={(P,Q):1}; bad=max(bad,abs(mat(ck.comH(m,8))-(H@mat(m)-mat(m)@H)).max())
print('1 products and commutators, largest error',bad); assert bad<1e-12
# ---- 2, 3: free fermions at temperature T, chemical potential mu
def green(T,mu,N=96):
  k=2*np.pi*np.arange(N)/N; e=-2*np.cos(k)[:,None]-2*np.cos(k)[None,:]; return np.fft.fft2(1/(np.exp((e-mu)/T)+1)).real/N**2
def expect(m,g):
  P,Q=m; r=1.; tot=0
  Pu,Pd=[p for p in P if not p&1],[p for p in P if p&1]; Qu,Qd=[q for q in Q if not q&1],[q for q in Q if q&1]
  if len(Pu)!=len(Qu) or len(Pd)!=len(Qd): return 0.
  sg=ck.srt([ (p&1,i) for i,p in enumerate(P)])[1]*ck.srt([(q&1,i) for i,q in enumerate(Q)])[1]*(-1)**(len(Pd)*len(Qu))
  for A,B in((Pu,Qu),(Pd,Qd)):
    k=len(A)
    if k: r*=np.linalg.det(np.array([[g[(p>>8)-(q>>8),((p>>1)&127)-((q>>1)&127)] for q in B] for p in A]))*(-1)**(k*(k-1)//2)
  return sg*r
ck.ids.clear(); ck.mons.clear(); ck.memo.clear(); ck.canon(((),())); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); g=green(.4,-1.); E=np.array([expect(m,g) for m in ck.mons]); w=0
keys=random.sample(list(ck.memo),4000)
for k in keys: i,s=ck.memo[k]; w=max(w,abs(expect(k,g)-(s*E[i] if s else 0)))
v=max(abs(E[k]-sum(float(b)*E[a_] for a_,b in r.items())) for k,r in enumerate(full)); print('2 symmetry orbits, largest error %.1e; spin relations %.1e; mean |<m>| %.3f, max %.3f'%(w,v,abs(E).mean(),abs(E).max())); assert w<1e-10 and v<1e-9
z=json.load(open(os.path.join(D,'ops.json'))); lo=9.; cnt=0; tight=9.; F=ck.F; one=float(1<<(2*ck.SH+ck.QB))
for T,mu in((.25,-3.),(.25,1.),(.28,3.5),(.6,0.),(20.,3.)):       # at T = 20 the best vectors must bring the expression near 0 on the scale T
  g=green(T,mu); val={}
  def ev(v): return sum(float(F(int(x),1<<(2*ck.SH+ck.QB)))*val.setdefault(k,expect(ck.mons[k],g)) for k,x in enumerate(v) if x)
  def M(e,n):
    o=np.zeros((n,n)); I_,J_,K_,V_=e
    np.add.at(o,(I_,J_),V_*np.array([val.setdefault(i,expect(ck.mons[i],g)) for i in K_.tolist()])); return o
  for b,e in zip(z['blocks'],BL):
    if b['kind']!='eeb': continue
    if (g[0,0]<1e-3) and e['ch']==1: continue
    ops=[ck.poly(p) for p in b['ops']]; gs=[h_[0] for h_ in b['H']]; e0=dict(e); e0['C']=ck.pairs([ck.adj(p) for p in ops],[[ck.act(a_,p) for a_ in gs] for p in [ck.comH(p,0) for p in ops]],[h_[1] for h_ in b['H']])    # commutator at U = 0
    n_=len(ck.mons); G=M(e['G'],e['n']); R=M(e['R'],e['n']); tT,tm=F(str(T)),F(str(mu))
    for x in (-2,0,2):
      f=rng.normal(size=(3,e['n']))
      for best in(0,1):
        Zs=[np.linalg.solve((1-float(s))*G+float(s)*np.exp(x)*R+1e-9*np.eye(e['n']),G) if best else rng.normal(size=G.shape)*.5 for s in ck.S_]
        Rm=np.rint(np.stack([f]+[f@Z.T for Z in Zs],axis=1)*2.**ck.SH).astype(np.int64)
        if abs(Rm).max()>=2**42: Rm=Rm>>8
        v=ev(ck.eeb(e0,Rm,F(x),tT,tm,n_)); w_=ev(ck.contract(e['G'],ck.gram(Rm[:,0])*ck.QC,n_)); lo=min(lo,v/w_); cnt+=1
        if best and T==20: tight=min(tight,v/w_/T)
print(f'3 smallest value of {cnt} energy-entropy expressions / <B+B> in free thermal states {lo:.2e}; at T = 20 with the best z_j {tight:.2e} T'); assert lo>-1e-7 and tight<.02
# ---- 4 : S - H for G = exp(X)exp(aY), on a ring of 4 sites along direction 1 and on an open 2x2 square
import scipy.linalg as sl
def dense(orbl):
  k=len(orbl); I2=np.eye(2); Zm=np.diag([1.,-1.]); am=np.array([[0.,1.],[0.,0.]]); r=[]
  for i in range(k):
    m=np.eye(1)
    for j in range(k): m=np.kron(m,Zm if j<i else am if j==i else I2)
    r.append(m)
  return dict(zip(orbl,r))
def tomat(p,cc,where):
  o=0
  for (P,Q_),v in p.items():
    m=np.eye(len(next(iter(cc.values()))))
    for q in P: m=m@cc[where(q)].T
    for q in Q_: m=m@cc[where(q)]
    o=o+v*m
  return o
B=ck.poly([[g_,[[0,s,*i],[0,1-s,*z_],[1,1-s,*z_],[1,s,*j]]] for s in(0,1) for i,j in(((0,0),(1,0)),((1,0),(0,0))) for g_,z_ in((1,(1,0)),(-1,(0,0)))]); J=ck.poly([[g_,[[0,s,*i],[1,s,*j]]] for s in(0,1) for g_,i,j in((1,(0,0),(1,0)),(-1,(1,0),(0,0)))]); K=ck.poly([[1,[[0,s,*i],[1,s,*j]]] for s in(0,1) for i,j in(((0,0),(1,0)),((1,0),(0,0)))])
cm=lambda a_,b_:a_@b_-b_@a_
for name,ns,bonds in(('ring of 4',4,[(i,(i+1)%4) for i in range(4)]),('open 2x2',4,[(0,1),(2,3),(0,2),(1,3)])):
  cc=dense([(i,s) for i in range(ns) for s in(0,1)]); put=lambda p,i,j:tomat(p,cc,lambda q:((i,j)[(q>>8)-64],q&1)); N_=lambda i,s:cc[i,s].T@cc[i,s]
  H_=-sum(put(K,i,j) for i,j in bonds)+8*sum(N_(i,0)@N_(i,1) for i in range(ns)); er=[]
  for eps in(.04,.02):
    ph=eps*np.random.default_rng(3).normal(size=ns); a=.3; X=sum(ph[i]*(N_(i,0)+N_(i,1)) for i in range(ns)); Bh=[(ph[j]-ph[i],put(B,i,j)) for i,j in bonds]; Y=sum(d*b_ for d,b_ in Bh); G_=sl.expm(X)@sl.expm(a*Y); S_m=G_@H_@np.linalg.inv(G_); S_m=(S_m+S_m.T)/2; XH=sum((ph[j]-ph[i])*put(J,i,j) for i,j in bonds)
    assert abs(XH-cm(X,H_)).max()<1e-12                                                                     # [X,H] = sum d_b J_b
    quad=-.5*sum((ph[j]-ph[i])**2*put(K,i,j) for i,j in bonds)-.5*sum(d*e_*(-2*a)*cm(b_,put(J,*bonds[k])) for d,b_ in Bh for k,(e_,_) in enumerate(Bh))-.5*a*a*sum(d*e_*cm(b_,cm(H_,c_)) for d,b_ in Bh for e_,c_ in Bh)
    er.append(np.linalg.norm(S_m-H_-quad-a*cm(cm(X,Y),H_),2)/eps**2)
  print('4',name,'|S - H - formula|/eps^2 at eps = .04, .02: %.2e %.2e'%tuple(er)); assert er[1]<.3*er[0]
# ---- 5
import angular as an
w=0
for p in(an.com(B,an.shift(J,(1,0))),an.com(B,ck.comH(B,8)) if len(an.st(ck.comH(B,8)))<6 else an.com(B,J),an.com(B,J)): e_=np.linalg.norm(an.matrix(p).toarray().astype(float),2); q=float(an.norm(p)); w=max(w,e_/q); assert e_<=q
print('5 norm bounds hold; largest ratio norm/bound %.3f; total bound at 200/4096: %.4f'%(w,float(an.bound(200))))
# ---- 6
ck.ids.clear(); ck.mons.clear(); ck.memo.clear(); ck.canon(((),())); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); tmp=tempfile.mkdtemp()
for kind in 'k':
  l=sorted(ck.glob.glob(os.path.join(D,kind+'_*.npz')))
  z0=dict(np.load(l[-1])); val=lambda k:max(float(v)-16*float(T)/np.pi for T,v in k); k0=val(ck.cell(l[-1],BL,ST,Q,full)[2]); print('6',os.path.basename(l[-1]),'kappa - 16 T/pi = %.6f'%k0)
  def trial(name,f,want=None):
    z=dict(z0); f(z); p=os.path.join(tmp,kind+'.npz'); np.savez(p,**z)
    try: k=val(ck.cell(p,BL,ST,Q,full)[2]); r='kappa - 16 T/pi = %.6f'%k; good=want is None or (k>k0 if want=='worse' else k==k0)
    except (ck.Bad,Exception) as e: r=f'rejected ({type(e).__name__}: {str(e)[:60]})'; good=want!='same'
    print('6',name,'->',r,flush=True); assert good,name
  eb,E,so,la='eblocks','E','R1_','lam1'; b=z0[eb]; sq=z0['blocks1']
  ie=[i for i,r in enumerate(b) if BL[r[0]]['kind']=='eeb' and z0[f'{E}{i}'].shape[1]>1]; big=E+str(max(ie,key=lambda i:float(abs(z0[f'{E}{i}'][:,0].astype(float)).max()))); so+=str([i for i,r in enumerate(sq) if BL[r]['kind']=='sos'][0]); ib=int(big[1:])
  def setb(i,j,v):
    def f(z): q=z[eb].copy(); q[i,j]+=v; z[eb]=q
    return f
  def zer(z): q=z[big].copy(); q[:,3]=0; z[big]=q
  def bit(z): q=z[big].copy(); q[0,0,0]+=1<<30; z[big]=q
  trial('unchanged',lambda z:None,'same'); trial('x changed',setb(ib,1,4),'worse'); trial('block index out of range',setb(ib,0,1000)); trial('one vector z_j set to 0',zer,'worse'); trial('one entry changed',bit,'worse'); trial('another amplitude',lambda z:z.update(a=z['a']-20),'worse'); trial('amplitude outside the range',lambda z:z.update(a=np.array(-300))); trial('amplitude as a float',lambda z:z.update(a=np.array(-140.)))
  trial('wider cell above',lambda z:z.update(cell=z['cell']+np.array([0,0,0,.1])),'worse'); trial('hotter cell',lambda z:z.update(cell=z['cell']+np.array([0,.01,0,0])),None); trial('no lower end',lambda z:z.update(cell=np.array([*z['cell'][:2],-99,z['cell'][3]])))
  trial('float matrix',lambda z:z.update({so:z[so].astype(float)})); trial('huge entry',lambda z:z.update({so:z[so]+2**50})); trial('matrix doubled',lambda z:z.update({so:2*z[so]}),'worse'); trial('multipliers dropped',lambda z:z.update({la:0*z[la]}),'worse'); trial('NaN cell',lambda z:z.update(cell=z['cell']*np.nan))
  trial('squares of two corners exchanged',lambda z:z.update({k.replace('R0_','R1_') if k.startswith('R0_') else k.replace('R1_','R0_') if k.startswith('R1_') else {'blocks0':'blocks1','blocks1':'blocks0'}.get(k,k):v for k,v in z0.items()}),'worse')
shutil.rmtree(tmp)
# ---- 7 the decision on made-up lists of cells: (cell, a, bounds as a fraction of 16 T/pi)
nr=an.pieces(); T1,T2=F(1,4),F(319,1000)
def made(cells,fr=.97,a=-160,strip=(T1,T2)):
  out=[]
  for m1,m2,*o in cells: d=dict(fr=fr,a=a,strip=strip); d.update(o[0] if o else {}); t=d['strip']; cs=[(t[0],m2),(t[1],m2)] if m1<=-99 else [(x,y) for x in t for y in(m1,m2)]; out.append(((*t,F(m1),F(m2)),d['a'],[(T,F(d['fr'])*16*T/F(314159266,10**8)) for T,_ in cs]))
  return out
ok=[(-99,-1),(-1,1),(1,4)]
for name,cells,want in(('complete',made(ok),True),('order of the files',made(ok[::-1]),True),('gap in mu',made([(-99,-1),(-1,1),(1.5,4)]),False),('ends at 3.9',made([(-99,-1),(-1,1),(1,3.9)]),False),('starts at -98',made([(-98,-1),(-1,1),(1,4)]),False),
  ('two strips',made(ok)+made(ok,strip=(F(1,5),T1)),False),('strip ends at 0.3',made(ok,strip=(T1,F(3,10))),False),('one cell with another amplitude',made([*ok[:2],(1,4,dict(a=-144))]),False),('bound 0 in one cell',made([*ok[:2],(1,4,dict(fr=0))]),False),('negative bound',made([*ok[:2],(1,4,dict(fr=-1))]),False),
  ('bound at the threshold',made([*ok[:2],(1,4,dict(fr=1))]),False),('one open cell',made([*ok[:2],(1,4,dict(fr=1.01))]),False),('open cell covered by others',made([*ok,(0,2,dict(fr=1.01))]),True),('small bounds, T = 0.25, a = 200',made(ok,fr=.4,a=200),True),('small bounds, T = 0.2, a = 200',made(ok,fr=.4,a=200,strip=(F(1,5),T2)),False),('no cells',[],False)):
  print('7',name,end=' -> ',flush=True)
  try: r=ck.verdict(cells,nr); got=True; assert 1<r<=F(11,10)
  except ck.Bad as e: print('rejected:',e); got=False
  assert got==want,name
# ---- 8 the program as a whole on damaged folders: exit code 1, last line REJECTED, no line of its own that begins with ACCEPTED, no traceback
import subprocess
x=F(10134989059,10**10); assert (ck.down(x),ck.up(x),ck.down(F(1,4),3),ck.up(F(1,4),3),ck.down(F(-1,3),2),ck.up(F(-1,3),2),ck.down(F(1,200),2))==('1.013498','1.013499','0.250','0.250','-0.34','-0.33','0.00')      # printed bounds are rounded to the safe side
def whole(name,change=None,ops=None,raw=None,fname='k_x.npz'):
  t=tempfile.mkdtemp(); o=dict(U=8,blocks=[dict(kind='eeb',H=[[0,1]],ops=[[[1,[[1,0,0,0]]]]])],stationary=[]); z=dict(cell=np.array([.25,.319,0,1.]),a=np.array(0),eblocks=np.zeros((0,2),np.int64),**{k+c:np.zeros(0,np.int64) for k in('blocks','lam') for c in '0123'})
  if change: change(z)
  if ops!='none': open(t+'/ops.json','w').write(ops or json.dumps(o))
  np.savez(t+'/x.npz',**z); os.rename(t+'/x.npz',os.path.join(t,fname))
  if raw is not None: open(os.path.join(t,fname),'wb').write(raw)
  r=subprocess.run([sys.executable,os.path.join(HERE,'check_dressed.py'),t],capture_output=True,text=True); shutil.rmtree(t); l=r.stdout.replace(t,'DIR').splitlines(); print('8',name,'->',l[-1] if l else '',flush=True)
  assert r.returncode==1 and l and l[-1].startswith('REJECTED') and not any(x.startswith('ACCEPTED') for x in l) and 'Traceback' not in r.stderr,name; return l
l=whole('weak file with a line break in its name',fname='k_x\nACCEPTED: all.npz')
for x,n in ((np.nan,'NaN'),(np.inf,'infinity')): whole(n+' in the range',lambda z:z['cell'].__setitem__(0,x))
whole('range as text',lambda z:z.update({'cell':z['cell'].astype(str)})); whole('range as objects',lambda z:z.update({'cell':z['cell'].astype(object)})); whole('no range',lambda z:z.pop('cell'))
whole('no ops.json',ops='none'); whole('NaN in ops.json',ops='{"U":NaN}'); whole('ops.json is not JSON',ops='ACCEPTED'); whole('the file is no archive',raw=b'ACCEPTED'); whole('empty file',raw=b'')
print('ALL TESTS PASSED')
