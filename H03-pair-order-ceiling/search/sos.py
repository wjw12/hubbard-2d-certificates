# search code: moment problem on the infinite lattice for states without particle-number symmetry (d-wave twisted D4, spin rotations,
# translations, complex conjugation).  Floating point; the exact check is done elsewhere.
import subprocess,itertools,numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,time,sys,os
D=os.environ.get('SOSDIR',os.path.dirname(os.path.abspath(__file__))); BIN=os.path.dirname(os.path.abspath(__file__))+'/gen2'
G=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
B1=[1,1,1,1,-1,-1,-1,-1]
g_=lambda g,p:(G[g][0]*p[0]+G[g][1]*p[1],G[g][2]*p[0]+G[g][3]*p[1])
IR={'A1':[(g,1) for g in range(8)],'A2':[(g,1 if g in(0,3,5,6) else -1) for g in range(8)],'B1':[(g,1 if g<4 else -1) for g in range(8)],
    'B2':[(g,1 if g in(0,3,4,7) else -1) for g in range(8)],'E':[(0,1),(1,-1),(2,1),(3,-1)]}
key=lambda o:(o[0],o[2],o[3],o[1])
def sortl(m):
  m=list(m); s=1
  for i in range(1,len(m)):
    j=i
    while j>0 and key(m[j])<key(m[j-1]): m[j],m[j-1]=m[j-1],m[j]; s=-s; j-=1
  return tuple(m),(0 if any(m[i]==m[i-1] for i in range(1,len(m))) else s)
def canonp(p):
  d={}
  for c,m in p:
    m,s=sortl(m)
    if s: d[m]=d.get(m,0)+c*s
  return {k:v for k,v in d.items() if v}
poly=lambda d:[(c,list(m)) for m,c in d.items()]
charge=lambda m:sum(1-2*o[0] for o in m)
def actp(g,p): return [(c,[(o[0],o[1],*g_(g,o[2:])) for o in m]) for c,m in p]
conj=lambda p:[(c,[(1-o[0],o[1],o[2],o[3]) for o in m[::-1]]) for c,m in p]
flip=lambda p:[(c,[(o[0],1-o[1],o[2],o[3]) for o in m]) for c,m in p]
fc=lambda p:flip(conj(p))
C=lambda s,x:(0,s,*x)
A=lambda s,x:(1,s,*x)
# operators annihilating one electron net, S_z change -1/2 (lowest weight)
def c1(z): return [(1,[A(0,z)])]
def Ec(x,y,z): return [(1,[C(s,x),A(s,y),A(0,z)]) for s in(0,1)]
def quart(x,y,z): return [(1,[C(1,x),A(0,y),A(0,z)])]
def one(): return [(1,[])]
def E1(x,y): return [(1,[C(s,x),A(s,y)]) for s in(0,1)]
def EE(x,y,z,w): return [(1,[C(s,x),C(r,z),A(r,w),A(s,y)]) for s in(0,1) for r in(0,1)]
def T1(x,y): return [(1,[C(0,x),A(1,y)])]                       # S_z +1
def TE(x,y,z,w): return [(1,[C(0,x),C(r,z),A(r,w),A(1,y)]) for r in(0,1)]
def D0(x,y): return [(1,[A(0,x),A(1,y)]),(1,[A(0,y),A(1,x)])]
def D1(x,y): return [(1,[A(1,x),A(1,y)])]                       # c_d c_d : S_z +1
def ED0(z,w,x,y): return [(c,[C(r,z),A(r,w)]+m) for r in(0,1) for c,m in D0(x,y)]
def ED1(z,w,x,y): return [(c,[C(r,z),A(r,w)]+m) for r in(0,1) for c,m in D1(x,y)]
def EEc(a,b,x,y,z): return [(1,[C(r,a),C(s,x),A(s,y),A(r,b),A(0,z)]) for s in(0,1) for r in(0,1)]
def ccc(x,y,z): return [(1,[A(0,x),A(1,y),A(0,z)]),(-1,[A(1,x),A(0,y),A(0,z)])]
n1=lambda p:abs(p[0])+abs(p[1])
ball=lambda r:[(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if abs(x)+abs(y)<=r]
def spread(t):
  xs=sorted(p[0] for p in t); ys=sorted(p[1] for p in t); m=len(t)//2; return sum(abs(x-xs[m]) for x in xs)+sum(abs(y-ys[m]) for y in ys)
def shifted(k,s,ro):
  B=ball(s) if k>1 else [(0,0)]; S=set()
  for t in itertools.product(B,repeat=k):
    if spread(t)<=s: a=min(p[0] for p in t);b=min(p[1] for p in t); S.add(tuple((p[0]-a,p[1]-b) for p in t))
  T=set()
  for t in S:
    for w in ball(ro+2*s):
      u=tuple((p[0]+w[0],p[1]+w[1]) for p in t)
      if max(n1(p) for p in u)<=ro: T.add(u)
  return sorted(T)
def tset(k,l): return sorted(set().union(*[set(shifted(k,s,ro)) for s,ro in l])) if l else []
def bysum(S): return {t for t in itertools.product(ball(S),repeat=3) if sum(map(n1,t))<=S} if S else set()
def family(R1=5,Ecs=((0,3),(1,2)),R2=2,quarts=(),EEs=(),TEs=(),ED0s=(),ED1s=(),EEcs=(),cccs=(),total=0):
  """sectors with S_z fixed: h (S=1/2), t (S=3/2), s (S=0), v (S=1); every list contains charges of both signs"""
  a=[c1(z) for z in ball(R1)]+[Ec(*t) for t in sorted(set(tset(3,Ecs))|bysum(total))]+[EEc(*t) for t in tset(5,EEcs)]
  S={'h':a+[fc(p) for p in a]+[x for t in tset(3,cccs) for x in (ccc(*t),fc(ccc(*t)))]}
  q=[quart(*t) for t in tset(3,quarts)]
  if q: S['t']=q+[fc(p) for p in q]
  pr=[(x,y) for x in ball(R2) for y in ball(R2) if n1(x)+n1(y)<=R2]
  d=[D0(x,y) for x,y in pr if x<=y]+[ED0(*t) for t in tset(4,ED0s)]; S['s']=[one()]+[E1(x,y) for x,y in pr]+[EE(*t) for t in tset(4,EEs)]+d+[conj(p) for p in d]
  d=[D1(x,y) for x,y in pr if x<y]+[ED1(*t) for t in tset(4,ED1s)]; S['v']=[T1(x,y) for x,y in pr]+[TE(*t) for t in tset(4,TEs)]+d+[fc(p) for p in d]
  return S
def indep(ps):
  out=[];piv={}
  for p in ps:
    r={k:float(v) for k,v in canonp(p).items()}
    while r:
      k=min(r)
      if k not in piv: break
      f=r[k]
      for a,b in piv[k].items():
        t=r.get(a,0.)-f*b
        if abs(t)>1e-9: r[a]=t
        else: r.pop(a,None)
    if r: k=min(r); f=r[k]; piv[k]={a:b/f for a,b in r.items()}; out.append(p)
  return out
def opch(ps):  # charge of a polynomial
  return charge(next(iter(canonp(ps)))) 
def orbits(ps,ir,q0):
  H=IR[ir]; seen=set(); reps=[]; rows=[]
  for p in ps:
    d=canonp(p); k=frozenset(d.items())
    if k in seen: continue
    m=((opch(p)-q0)//2)&1; s=[]
    for g,ch in H:
      ch=ch*(B1[g] if m else 1); d=canonp(actp(g,p)); seen.add(frozenset(d.items())); seen.add(frozenset((a,-b) for a,b in d.items())); s+=[(ch*c,list(mm)) for mm,c in d.items()]
    if canonp(s): reps.append(poly(canonp(p))); rows.append(s)
  keep={id(r) for r in indep(rows)}; return [p for p,r in zip(reps,rows) if id(r) in keep]
NB=[(1,0),(-1,0),(0,1),(0,-1)]
def norder(m,c,out):
  for i in range(len(m)-1):
    if m[i][0]==1 and m[i+1][0]==0:
      if m[i][1:]==m[i+1][1:]: norder(m[:i]+m[i+2:],c,out)
      norder(m[:i]+(m[i+1],m[i])+m[i+2:],-c,out); return
  m,s=sortl(m)
  if s: out[m]=out.get(m,0)+c*s
def commH(m,U=8,out=None,w=1):
  """[H,m], H = -sum hop + U sum n_u n_d ; m normal ordered tuple"""
  out={} if out is None else out; S={o[2:] for o in m}
  for s in(0,1):
    for x in S:
      for d in NB:
        y=(x[0]+d[0],x[1]+d[1])
        for a,b in((x,y),(y,x)) if y not in S else ((x,y),):
          h=((0,s,*a),(1,s,*b)); norder(h+m,-w,out); norder(m+h,w,out)
  for x in S:
    h=((0,0,*x),(0,1,*x),(1,1,*x),(1,0,*x)); norder(h+m,U*w,out); norder(m+h,-U*w,out)
  return {k:v for k,v in out.items() if v}
def commP(p,U=8):
  out={}
  for m,c in canonp(p).items():
    for k,v in commH(m,U).items(): out[k]=out.get(k,0)+c*v
  return {k:v for k,v in out.items() if v}
def make(sectors,tag,Ksec={},U=8,verbose=True,keep=None):
  """sectors {name:[poly]} moment blocks; Ksec the operators X of the ground-state conditions w(X^+[H-mu N,X])>=0"""
  t0=time.time(); bl=[]
  for kind,secs in((0,sectors),(1,Ksec)):
    secs={nm:[p for p in ps if canonp(p)] for nm,ps in secs.items()}
    for nm,ps in secs.items():
      q0=min(opch(p) for p in ps)
      for ir in IR:
        r=orbits(ps,ir,q0)
        if kind: r=[p for p in r if commP(p,U)]
        if keep: r=[p for p in r if keep(nm,ir,kind,p)]
        if r: bl.append((nm,ir,r,kind,q0))
  txt=[str(len(bl))]; w=lambda p:f'{len(p)} '+' '.join(f'{c} {len(m)} '+' '.join('%d %d %d %d'%tuple(o) for o in m) for c,m in p)
  for nm,ir,r,kind,q0 in bl:
    txt.append(f'{kind} {len(IR[ir])} '+' '.join(f'{g} {c}' for g,c in IR[ir])+f' {len(r)} {q0}')
    for p in r:
      txt.append(w(p))
      if kind: txt.append(w(poly(commP(p,U))))
  tag=f'{tag}_{os.getpid()}'; f=f'{D}/{tag}'; r=subprocess.run([BIN,f+'.bin',f+'.rel',f+'.mon'],input='\n'.join(txt)+'\n',capture_output=True,text=True)
  if r.returncode: raise SystemExit(r.stderr)
  P_tr=np.fromfile(f+'.bin',dtype=np.int32).reshape(-1,5); os.remove(f+'.bin'); mons=[]
  for l in open(f+'.mon'): v=list(map(int,l.split())); mons.append(tuple(tuple(v[1+4*i:5+4*i]) for i in range(v[0])))
  t1=time.time(); piv={}
  def reduce(r):
    r=dict(r); out={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0.)+f*b
          if abs(t)>1e-10: r[a]=t
          else: r.pop(a,None)
      elif abs(f)>1e-10: out[k]=f
    return out
  for l in open(f+'.rel'):
    v=list(map(int,l.split())); r=reduce({v[1+2*i]:float(v[2+2*i]) for i in range(v[0])})
    if r: k=max(r); f1=r.pop(k); piv[k]={a:-b/f1 for a,b in r.items()}
  full=[reduce({k:1.}) for k in range(len(mons))]; free=[k for k in range(len(mons)) if k not in piv]
  os.remove(f+'.rel'); os.remove(f+'.mon')
  if verbose: print('monomials',len(mons),'independent',len(free),'blocks',[(a,b,len(c),k) for a,b,c,k,q in bl],f'gen {t1-t0:.0f}s total {time.time()-t0:.0f}s',flush=True)
  P=dict(blocks=bl,mons=mons,full=full,free=free,tag=tag,U=U,idx={k:i for i,k in enumerate(mons)},cache={},com={},tr=P_tr); return P
def mid(P,m):
  """(id,sign) of a normal ordered monomial, None if it is not in the moment set; sign 0 if it vanishes by symmetry"""
  m=tuple(m)
  if m in P['cache']: return P['cache'][m]
  od=(abs(charge(m))//2)&1; best=None; zero=False
  for hc in(0,1):
    for g in range(8):
      for f in(0,1):
        q=[(o[0]^hc,o[1]^f,*g_(g,o[2:])) for o in (m[::-1] if hc else m)]
        if q: a=min(o[2] for o in q); b=min(o[3] for o in q); q=[(o[0],o[1],o[2]-a,o[3]-b) for o in q]
        q,s=sortl(q)
        if od: s*=(-1 if f else 1)*B1[g]
        k=[key(o) for o in q]
        if best is None or k<best[0]: best=(k,q,s); zero=False
        elif k==best[0] and s!=best[2]: zero=True
  r=(-1,0) if zero else ((P['idx'][best[1]],best[2]) if best[1] in P['idx'] else None); P['cache'][m]=r; return r
def expand(P,Ex,const,p):
  """moment polynomial {monomial:coef} -> row vector on z and constant"""
  c=np.zeros(Ex.shape[1]); c0=0.
  for m,w in p.items():
    k,s=mid(P,m)
    if s: r=Ex[k]; c[r.indices]+=w*s*r.data; c0+=w*s*const[k]
  return c,c0
def assemble(P,n=7/8,mu=None):
  """n fixed, or n=None: density is a variable.  mu=(mu_a,mu_b): range used in the ground-state conditions"""
  i1=mid(P,())[0]; ro=mid(P,((0,0,0,0),(1,0,0,0)))[0]; fixed={i1:1.}
  if n is not None: fixed[ro]=n/2
  var={k:i for i,k in enumerate([k for k in P['free'] if k not in fixed])}; nm=len(P['mons']); R=[];Cc=[];V=[];const=np.zeros(nm)
  for k,e in enumerate(P['full']):
    for a,b in e.items():
      if a in fixed: const[k]+=b*fixed[a]
      else: R.append(k);Cc.append(var[a]);V.append(b)
  Ex=sp.csr_matrix((V,(R,Cc)),shape=(nm,len(var))); f=f"{D}/{P['tag']}.bin"
  tr=P['tr']; part=tr[:,0]//100000; bid=tr[:,0]%100000; blocks=[]
  for b,(nm_,ir,r,kind,q0) in enumerate(P['blocks']):
    s=bid==b; t=tr[s]; pt=part[s]; m=len(r); idx=t[:,1].astype(np.int64)*m+t[:,2]; co=t[:,4].astype(float)
    if kind:   # part 1 carries (q_i+q_j): -mu (q_i+q_j)/... ; charge +: mu_a, charge - : mu_b (weaker, true for every mu in the range)
      q=np.array([opch(p) for p in r]); s1=pt==1; qq=q[t[s1,1]]+q[t[s1,2]]; co[s1]*=-np.where(qq>0,mu[0],mu[1])
    Mm=sp.csr_matrix((co,(idx,t[:,3])),shape=(m*m,nm)); Fz=(Mm@Ex).tocsr(); F0=Mm@const
    dg=np.array(abs(Mm[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9)); sc=np.outer(s,s).ravel(); blocks.append([nm_,ir,m,sp.diags(sc)@Fz,F0*sc,s])
  wt=np.ones(len(var)); 
  for k,i in var.items(): m_=P['mons'][k]; wt[i]=1. if [o[1:] for o in m_ if o[0]==0]==[o[1:] for o in m_ if o[0]==1] else .5      # |w(c+_P c_Q)| <= 1/2 for P != Q
  return dict(blocks=blocks,var=var,Ex=Ex,const=const,wt=wt)
HOP=((0,0,0,0),(1,0,1,0)); DOCC=((0,0,0,0),(0,1,0,0),(1,1,0,0),(1,0,0,0)); DENS=((0,0,0,0),(1,0,0,0)); FP=((1,0,0,0),(1,1,1,0))   # F = <c_0u c_xd>
def energy(U=8,mu=0.,lam=0.): return {HOP:-8.,DOCC:float(U),DENS:-2.*mu,FP:-float(lam)}
def dressed(m):
  """six-operator monomials worth trying: at least two sites carrying a density factor"""
  cs=[o[1:] for o in m if o[0]==0]; an=[o[1:] for o in m if o[0]==1]; return sum(x in an for x in cs)>=1 or len({o[2:] for o in m})<=4
def relations(P,B,maxlen=6,q0only=True,mu=None):
  """stationarity w([H-mu N,A])=0 as rows on z.  Neutral A always; charged A only when mu is given"""
  rows=[];rhs=[];mo=[];sk=0; Ex,const=B['Ex'],B['const']
  for k,m in enumerate(P['mons']):
    if len(m)>maxlen or len(m)<2: continue
    q=charge(m)
    if q and mu is None: continue
    if len(m)==6 and not dressed(m): continue
    if abs(q)==len(m)==6: continue                          # does not fit the code words of the checker
    h=dict(P['com'][m]) if m in P['com'] else P['com'].setdefault(m,commH(m,P['U'])).copy()
    if q: h[m]=h.get(m,0)-mu*q
    r={}
    for x,v in h.items():
      i=mid(P,x)
      if i is None: r=None; break
      if i[1]: r[i[0]]=r.get(i[0],0)+v*i[1]
    if r is None: sk+=1; continue
    c={};c0=0.
    for i,v in r.items():
      c0+=v*const[i]; a=Ex[i]
      for j,w in zip(a.indices,a.data): c[j]=c.get(j,0.)+v*w
    c={a:b for a,b in c.items() if abs(b)>1e-10}
    if c: rows.append(c); rhs.append(-c0); mo.append(m)
    elif abs(c0)>1e-9: print('inconsistent stationarity',m,c0)
  M=sp.csr_matrix(([v for r in rows for v in r.values()],([i for i,r in enumerate(rows) for _ in r],[a for r in rows for a in r])),shape=(len(rows),Ex.shape[1]))
  print('stationarity relations',len(rows),'neutral',sum(charge(m)==0 for m in mo),'skipped',sk,flush=True); return M,np.array(rhs),mo
class Solver:
  def __init__(s,B,Bm=None,Bb=None,gpu=False,big=200,single=False,kkt=False):
    s.single=single; s.kkt=kkt and Bm is not None and Bm.shape[0]>0
    s.W=[];Fl=[];F0=[]
    for nm,ir,m,Fz,f0,sc in B['blocks']:
      ii,jj=np.triu_indices(m); q=ii*m+jj; w=np.where(ii==jj,1.,np.sqrt(2.)); Fl.append(sp.diags(w)@Fz[q]); F0.append(f0[q]*w); s.W.append((m,ii,jj,w,q,q//m+(q%m)*m))
    s.A=sp.vstack(Fl).tocsr(); s.b0=np.concatenate(F0); s.At=s.A.T.tocsr(); s.off=np.cumsum([0]+[len(f) for f in F0]); s.wt=B['wt']; N=(s.At@s.A).tocsc(); s.nz=s.A.shape[1]
    s.reg=1e-6                                             # proximal term: moment combinations that occur in no block stay free
    s.del_=1e-5; M_=N+s.reg*sp.identity(s.nz,format='csc'); M_=sp.bmat([[M_,Bm.T],[Bm,-s.del_*sp.identity(Bm.shape[0])]],format='csc') if s.kkt else M_; del N
    s.lu=sl.splu(M_,permc_spec='MMD_AT_PLUS_A',options=dict(SymmetricMode=True),diag_pivot_thresh=0.); s.gpu=gpu; s.big=big
    s.B=Bm if Bm is not None and Bm.shape[0] else None; s.Bb=Bb
    del M_
    if s.kkt: s.BBt=(s.B@s.B.T).toarray(); s.w=np.zeros(s.B.shape[0])
    elif s.B is not None:
      s.BBt=(s.B@s.B.T).toarray(); s.NB=np.empty((s.nz,s.B.shape[0]),np.float32); M=np.empty((s.B.shape[0],)*2); BT=s.B.T.tocsc()
      for i in range(0,s.B.shape[0],32): x=s.lu.solve(BT[:,i:i+32].toarray()); s.NB[:,i:i+32]=x; M[:,i:i+32]=s.B@x
      M=(M+M.T)/2; ev=np.linalg.eigvalsh(M); s.K=np.linalg.pinv(M,rcond=1e-10,hermitian=True); print('relation matrix eigenvalues',ev[0],ev[ev>1e-10*ev[-1]][0],ev[-1],'null',int((ev<1e-10*ev[-1]).sum()),flush=True)
    if gpu:
      import cupy as cp,cupyx.scipy.sparse as xs; s.cp=cp; Ag=xs.csr_matrix(s.A);Atg=xs.csr_matrix(s.At); s.mA=lambda v:(Ag@cp.asarray(v)).get(); s.mAt=lambda v:(Atg@cp.asarray(v)).get()
    else: s.mA=lambda v:s.A@v; s.mAt=lambda v:s.At@v
    s.st=None; s.f4=False; s.tm=np.zeros(4)
  def split(s,V):
    P_=np.empty_like(V); f4=s.f4
    for a,(m,ii,jj,w,q,qt) in enumerate(s.W):
      v=V[s.off[a]:s.off[a+1]]/w; M=np.empty(m*m); M[q]=v; M[qt]=v; M=M.reshape(m,m); g=s.gpu and m>=s.big; xp=s.cp if g else np
      if g: M=xp.asarray(M)
      if f4: M=M.astype(np.float32)
      e,Q=xp.linalg.eigh(M); k=int((e>0).sum()); R=(Q[:,m-k:]*e[m-k:])@Q[:,m-k:].T if 2*k<m else M-(Q[:,:m-k]*e[:m-k])@Q[:,:m-k].T
      if g: R=R.get()
      P_[s.off[a]:s.off[a+1]]=R.ravel()[q]*w
    return P_
  def run(s,c,c0,iters=1000,sig=1.,relax=1.8,adapt=60,verbose=200,tmax=1e9,polish=((3.,100),(3.,100),(3.,200)),warm=True):
    t0=time.time(); A,At,b0=s.mA,s.mAt,s.b0; nb0=np.linalg.norm(b0); nc=np.linalg.norm(c)
    if s.st is None or not warm: X=np.zeros(len(b0));S=np.zeros(len(b0));z=np.zeros(s.nz)
    else: X,z,sig=s.st; S=b0+A(z)
    sched=[(1.,iters,adapt)]+[(q,i,10**9) for q,i in polish]; tot=0
    for q,its,ad in sched:
      sig/=q; s.f4=s.single and q==1.
      for it in range(1,its+1):
        tot+=1; t_=[time.time()]; y=At(S-b0+X/sig)-c/sig+s.reg*z; t_.append(time.time()); y=s.lu.solve(np.concatenate([y,s.Bb-s.del_*s.w]) if s.kkt else y); t_.append(time.time())
        if s.kkt: s.w=y[s.nz:]; y=y[:s.nz]
        z=y if s.B is None or s.kkt else y-s.NB@(s.K@(s.B@y-s.Bb)).astype(np.float32); Y=b0+A(z); Yr=relax*Y+(1-relax)*S; t_.append(time.time())
        V=Yr-X/sig; S=s.split(V); X=sig*(S-V); t_.append(time.time()); s.tm+=np.diff(t_)
        if it%20==0 or it==its:
          pr=np.linalg.norm(Y-S)/(1+nb0); r=c-At(X); lam=None if s.B is None else np.linalg.lstsq(s.BBt,s.B@r,rcond=1e-12)[0]; r=r if s.B is None else r-s.B.T@lam; dr=np.linalg.norm(r)/(1+nc)
          po=c@z+c0; du=c0-X@b0+(0 if s.B is None else lam@s.Bb); lb=du-np.abs(r)@s.wt
          if verbose and (tot%verbose==0): print(f'  it {tot} primal {po:.6f} dual {du:.6f} bound {lb:.5f} pr {pr:.1e} dr {dr:.1e} sig {sig:.2g} t {time.time()-t0:.0f}',flush=True)
          if it%ad==0: sig*=1.5 if pr>4*dr else 1/1.5 if dr>4*pr else 1.
        if time.time()-t0>tmax: break
      if q==1. : s.st=(X.copy(),z.copy(),sig)
    s.st=s.st if s.st is not None else (X,z,sig); print('seconds per iteration: A^T, solve, relations+A, split',(s.tm/max(tot,1)).round(4),'L nnz',s.lu.L.nnz,'A nnz',s.A.nnz,'rows',s.A.shape,flush=True); s.tm[:]=0
    return dict(primal=po,dual=du,lb=lb,X=X,z=z,sig=sig,lam=lam,pr=pr,dr=dr,t=time.time()-t0)
