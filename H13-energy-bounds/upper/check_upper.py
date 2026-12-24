#!/usr/bin/env python3
"""Rigorous upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U) from a fixed matrix product state of an
open Lx x Ly cluster with N electrons, n = N/(Lx Ly).      usage: check_upper.py state.npz

State.  The file holds reduced matrices of an SU(2)-symmetric MPS as integers times powers of two.  They are expanded to blocks
labelled by (N_up,N_down) with double-precision Clebsch-Gordan factors; the resulting double-precision arrays A[i] (exact dyadic
numbers), after a column orthonormalisation from left to right, DEFINE the trial state, so no property of the Clebsch-Gordan
factors, of the QR routine, of the spin or of the search code is used.
Energy.  <psi|psi> and <psi|H|psi> are contracted in double precision from left to right.  Every environment matrix X carries a
number r with ||X_computed - X_exact||_2 <= r.  Rounding: for a computed product of an a x k and a k x b matrix,
|fl(PQ)-PQ| <= g_k |P||Q| elementwise, g_k = k u/(1-k u), u = 2^-53, for every order of summation, with or without fused
multiply-add; hence the Frobenius norm of the error is at most g_k ||P||_F ||Q||_F.  Propagation: X -> sum_s' s o_s's A_s'^T X A_s
has operator norm at most ||o|| ||G||, G = sum_s A_s^T A_s, and ||G|| <= 1 + ||G - 1||_F is bounded at every site (proof.md).
Bounds on errors are themselves evaluated in double precision and enlarged by the factor SAFE.
"""
import sys,json,time,numpy as np
from fractions import Fraction as F
from math import sqrt
u=2.0**-53; SAFE=1.001; t0=time.time()
gam=lambda k:(k+2)*u/(1-(k+2)*u)
fro=lambda M:float(np.sqrt((M*M).sum()))*(1+1e-9)
U=8
def fail(m): print('REJECTED:',ascii(str(m))[1:-1]); sys.exit(1)      # one line: text from the file cannot imitate a verdict
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {ascii(str(v)[:100])})')
sys.excepthook=malformed                              # any exception, also a NaN met by Fraction, ends the program with exit code 1
# ---- input: integer arrays of fixed type and shape only
z=np.load(sys.argv[1],allow_pickle=False)
if sorted(z.files)!=sorted(['Lx','Ly','N','rec','body','big','exps']): fail('unexpected or repeated arrays')
def scalar(k,hi):
  a=z[k]
  if a.dtype!=np.int64 or a.shape!=() or not 1<=int(a)<=hi: fail(f'{k} must be an integer in [1, {hi}]')
  return int(a)
Lx,Ly=scalar('Lx',256),scalar('Ly',16); L=Lx*Ly; N=scalar('N',2*L-1)
rec,body,big,ex=z['rec'],z['body'],z['big'],z['exps']
if (rec.dtype,body.dtype,big.dtype,ex.dtype)!=(np.int16,np.int8,np.int32,np.int8) or (rec.ndim,body.ndim,big.ndim,ex.ndim)!=(2,1,1,1) or rec.shape[1]!=9: fail('array types or shapes')
if ex.min()<-60 or ex.max()>30: fail('exponent range')
body=body.astype(np.int64); esc=body==-128
if esc.sum()!=len(big): fail('escape codes')
body[esc]=big; ex=ex.astype(int)
# ---- reduced matrices, one dictionary per site
red=[{} for _ in range(L)]; p=q=0
for i,nl,jl,ns,js,nr,jr,a,b in rec.astype(int).tolist():
  if not(0<=i<L and a>0 and b>0 and nl>=0 and jl>=0 and jr>=0 and (ns,js) in((0,0),(1,1),(2,0)) and nr==nl+ns and abs(jl-jr)==js): fail('block labels')
  if ((nl,jl),ns,(nr,jr)) in red[i]: fail('repeated block')
  if p+a*b>len(body) or q+b>len(ex): fail('data too short')
  red[i][(nl,jl),ns,(nr,jr)]=np.ldexp(body[p:p+a*b].reshape(a,b).astype(float),ex[q:q+b]); p+=a*b; q+=b
if p!=len(body) or q!=len(ex): fail('data too long')
def cg(jl,ml,s,jr):                                   # <jl/2 ml/2; 1/2 s/2 | jr/2 (ml+s)/2>, doubled spins
  if jr==jl+1: return sqrt((jl+s*ml+2)/(2*(jl+1)))
  return -s*sqrt((jl-s*ml)/(2*(jl+1)))
def layout(dims):                                     # multiplet dims -> {(Nup,Ndn): {(n,j): slice}}
  o={}
  for (n,j),d in sorted(dims.items()):
    for m in range(-j,j+1,2):
      s=o.setdefault(((n+m)//2,(n-m)//2),{}); k=sum(x.stop-x.start for x in s.values()); s[(n,j)]=slice(k,k+d)
  return o
size=lambda s:sum(x.stop-x.start for x in s.values())
# local states: 0 empty, 1 up, 2 down, 3 = c+_up c+_down |0>;  charges
chg=[(0,0),(1,0),(0,1),(1,1)]
left={(0,0):1}; Ll=layout(left); Rf={(0,0):np.ones((1,1))}
I={(0,0):np.ones((1,1))}; rI=0.; H={(0,0):np.zeros((1,1))}; rH=0.; O={}  # O[site,spin] = (blocks {(row sector,col sector)}, radius)
gmax=0.; ops=0
def acc(D,E,k,M,e):                                   # D[k]+=M ; error of the sum: one more rounding per addition
  if k in D: D[k]=D[k]+M; E[k]=E[k]+e+u*fro(D[k])
  else: D[k]=M; E[k]=e
def tot(E): return sqrt(sum(e*e for e in E.values()))*SAFE   # block matrix with one block per row and per column sector
for i in range(L):
  right={}
  for (a,ns,b),M in red[i].items():
    if a in left and (M.shape[0]!=left[a] or right.setdefault(b,M.shape[1])!=M.shape[1]): fail('bond dimensions')
  Lr=layout(right)
  # expand; A[s][(sector_r)] = array (left sector fixed by charge); absorb the triangular factor of the previous site
  A=[{} for _ in chg]
  for tau,cols in Lr.items():
    for s,(cu,cd) in enumerate(chg):
      sg=(tau[0]-cu,tau[1]-cd)
      if sg not in Ll: continue
      rows=Ll[sg]; B=np.zeros((size(rows),size(cols))); hit=False; ns=cu+cd; ml=sg[0]-sg[1]
      for a,ra in rows.items():
        for b,cb in cols.items():
          M=red[i].get((a,ns,b))
          if M is not None: B[ra,cb]=M*(cg(a[1],ml,1 if s==1 else -1,b[1]) if ns==1 else 1.); hit=True
      if hit: A[s][tau]=Rf[sg]@B
  # orthonormalise the columns by QR; the double-precision arrays A obtained here DEFINE the trial state
  Rn={}
  for tau in Lr:
    ss=[s for s in range(4) if tau in A[s]]
    if not ss: continue
    q_,r_=np.linalg.qr(np.vstack([A[s][tau] for s in ss])); k=0; Rn[tau]=r_
    for s in ss: m=A[s][tau].shape[0]; A[s][tau]=q_[k:k+m]; k+=m
    if not(np.isfinite(q_).all() and np.isfinite(r_).all()): fail('not a finite number')
  Rf=Rn
  # near-isometry defect
  G={};Eg={};FA={(s,tau):fro(B) for s in range(4) for tau,B in A[s].items()}
  for (s,tau),f in FA.items(): B=A[s][tau]; acc(G,Eg,tau,B.T@B,gam(B.shape[0])*f*f)
  g=1+max(fro(M-np.eye(len(M)))+Eg[k]+u*(fro(M)+sqrt(len(M))) for k,M in G.items())*SAFE; gmax=max(gmax,g-1); rg=sqrt(g)
  lsec=lambda s,tau:(tau[0]-chg[s][0],tau[1]-chg[s][1])
  def sand(D,E,X,s1,t1,s2,t2,c):                      # D[t1,t2] += c A_s1^T X A_s2, |c| exactly representable small integer
    global ops
    P,R=A[s1].get(t1),A[s2].get(t2)
    if P is None or R is None: return
    x=X.get((lsec(s1,t1),lsec(s2,t2)))
    if x is None: return
    Y=x@R; fY=fro(Y); M=P.T@Y; ops+=1
    e=gam(x.shape[1])*fro(x)*FA[s2,t2]*rg+gam(P.shape[0])*FA[s1,t1]*fY
    if c!=1: M=c*M; e=abs(c)*e+u*fro(M)
    acc(D,E,(t1,t2),M,e)
  Id={(k,k):M for k,M in I.items()}; Hd={(k,k):M for k,M in H.items()}
  nI={};eI={};nH={};eH={}; T=[t for t in Lr]
  for t in T:
    for s in range(4): sand(nI,eI,Id,s,t,s,t,1); sand(nH,eH,Hd,s,t,s,t,1)
    sand(nH,eH,Id,3,t,3,t,U)
  rh=rH+U*rI
  # close bonds j<i:  -(c+_j c_i + h.c.)  ->  X + X^T with X = -sum A^T O_j a_i A ;  a_up: 1->0, 3->2 ; a_dn: 2->0, 3->1 with sign -
  nb=[j for j in((i-Ly) if i>=Ly else None,(i-1) if i%Ly else None) if j is not None]
  X={};EX={}
  for j in nb:
    for sp,pairs in((0,((0,1,1),(2,3,1))),(1,((0,2,1),(1,3,-1)))):
      ob,ro=O[j,sp]
      for t in T:
        for s1,s2,c in pairs: sand(X,EX,ob,s1,t,s2,t,-c)
      rh+=2*ro
  for (t,_),M in X.items(): acc(nH,eH,(t,t),M+M.T,2*EX[t,t]+2*u*fro(M))
  # propagate open operators c+_j (string (-1)^n), open new ones c+_i: a+_i (-1)^n_i
  nO={}
  for (j,sp),(ob,ro) in O.items():
    if j+Ly>i:                                        # still needed for the bond (j,j+Ly) (or (j,j+1), which is shorter)
      D={};E={}; d=(1,0) if sp==0 else (0,1)
      for t in T:
        t1=(t[0]+d[0],t[1]+d[1])
        if t1 in Lr:
          for s,c in((0,1),(1,-1),(2,-1),(3,1)): sand(D,E,ob,s,t1,s,t,c)
      nO[j,sp]=(D,(g*ro+tot(E))*SAFE)
  if i//Ly<Lx-1 or i%Ly<Ly-1:
    for sp,pairs in((0,((1,0,1),(3,2,-1))),(1,((2,0,1),(3,1,1)))):   # a+_up:0->1,2->3 ; a+_dn:0->2,1->-3 ; times (-1)^n
      D={};E={}; d=(1,0) if sp==0 else (0,1)
      for t in T:
        t1=(t[0]+d[0],t[1]+d[1])
        if t1 in Lr:
          for s1,s2,c in pairs: sand(D,E,Id,s1,t1,s2,t,c)
      nO[i,sp]=(D,(g*rI+tot(E))*SAFE)
  rI,rH=(g*rI+tot(eI))*SAFE,(g*rh+tot(eH))*SAFE
  I={k[0]:M for k,M in nI.items()}; H={k[0]:M for k,M in nH.items()}; O=nO; left,Ll=right,Lr
up_dn=[k for k in I]
if len(I)!=1 or I[up_dn[0]].shape!=(1,1) or sum(up_dn[0])!=N: print('REJECTED: final charge',up_dn); sys.exit(1)
nn,hh=float(I[up_dn[0]][0,0]),float(H[up_dn[0]][0,0])
(rf,)=Rf.values()                                      # the state in the file is rf times the orthonormalised state, up to rounding
if rf.shape!=(1,1) or not 1e-3<abs(float(rf[0,0]))<1e3: fail('the state in the file is zero or far from normalised')
if not np.isfinite([nn,hh,rI,rH,gmax]).all(): fail('not a finite number')
lo=F(nn)-F(rI)
if lo<=0: print('REJECTED: norm not positive'); sys.exit(1)
num=F(hh)+F(rH); e=num/((F(nn)+F(rI)) if num<0 else lo)/L
Eb=F(-((-e*10**9).__floor__()),10**9)                # outward to 9 decimals
assert Eb>=e
print(f'{Lx}x{Ly} open cluster, (N_up,N_dn)={up_dn[0]}, U={U}: norm {nn!r} +- {rI:.2e}, <H> {hh!r} +- {rH:.2e}; isometry defect <= {gmax:.2e}; {ops} block products, {time.time()-t0:.0f} s')
n=F(N,L)
print(f'ACCEPTED: e({n}) <= {float(Eb):.9f}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_upper=str(Eb),e_upper_float=float(Eb),cluster=[Lx,Ly],N=N)))
