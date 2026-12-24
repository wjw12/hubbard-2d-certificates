#!/usr/bin/env python3
"""Rigorous upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U=8) from a fixed matrix product state of an open
Lx x Ly cluster, Ly >= 3, with N electrons, n = N/(Lx Ly), and two-site gates on the seams.   usage: check_upper_seam.py state.npz [p q]

Trial state.  Phi = product of copies of the cluster state psi on all translates of the cluster (as in check_upper.py); Psi = (prod_x u_x) Phi,
one gate u_x on every bond that joins the top site (x,Ly-1) of a cluster to the bottom site (x,0) of the next one above.  With
|ion> = (|2,0>+|0,2>)/sqrt2 and |cov> = singlet of the two sites, u rotates the plane (ion,cov) by the angle phi, tan(phi/2) = p/q, and is
the identity on the complement.  Its matrix is rational in the occupation basis.  The gates conserve N and are orthogonal, so <H>_Psi per
site is an upper bound on e(n) (proof.md).
Evaluation.  <psi|H|psi>, all other numbers of check_upper.py and the two-site density matrices D of psi next to the seams are contracted
in double precision with a proved error radius.  The change of the energy by the gates is a bilinear form in the D of the two clusters;
its coefficients and its value are computed with integers.
With p = 0 the program gives the bound of check_upper.py.  Rounding rules as there: |fl(PQ)-PQ|_F <= g_k |P|_F |Q|_F.  Right environments
carry a trace-norm radius: X -> sum_s A_s X A_s^T has trace-norm at most ||G|| |X|_1.
"""
import sys,json,time,numpy as np
from fractions import Fraction as F
from math import sqrt
u=2.0**-53; SAFE=1.001; t0=time.time()
gam=lambda k:(k+2)*u/(1-(k+2)*u)
fro=lambda M:float(np.sqrt((M*M).sum()))*(1+1e-9)
U=8; pq=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,1)
def fail(m): print('REJECTED:',ascii(str(m))[1:-1]); sys.exit(1)      # one line: text from the file cannot imitate a verdict
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {ascii(str(v)[:100])})')
sys.excepthook=malformed                              # any exception, also a NaN met by Fraction, ends the program with exit code 1
if len(sys.argv) not in(2,4) or not(0<abs(pq[1])<=10**4 and abs(pq[0])<=10**4): fail('angle')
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
gmax=0.; ops=0; AA=[]; GG=[]; FF=[]; RI=[]; LI=[]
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
  g=1+max(fro(M-np.eye(len(M)))+Eg[k]+u*(fro(M)+sqrt(len(M))) for k,M in G.items())*SAFE; gmax=max(gmax,g-1); rg=sqrt(g); AA.append(A); GG.append(g); FF.append(FA); LI.append(I); RI.append(rI)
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
if Ly<3 or F(nn)-F(rI)<=F(1,2) or abs(nn-1)+rI>1e-6: print('REJECTED: cluster too narrow or norm not close to 1'); sys.exit(1)
# ---- right environments, bounded in trace norm: R[i] is the exact sum over the sites i..L-1 up to rR[i]
R=[None]*(L+1); rR=[0.]*(L+1); R[L]={k:np.ones((1,1)) for k in Ll}; tn=lambda M,e:sqrt(min(M.shape))*e*(1+1e-9)
for i in range(L-1,-1,-1):
  D={};E={}
  for s in range(4):
    for t,B in AA[i][s].items():
      if t not in R[i+1]: continue
      k=(t[0]-chg[s][0],t[1]-chg[s][1]); Y=B@R[i+1][t]; M=Y@B.T; f=FF[i][s,t]
      acc(D,E,k,M,gam(B.shape[1])*(fro(R[i+1][t])*f*sqrt(GG[i])+fro(Y)*f))
  R[i]=D; rR[i]=(GG[i]*rR[i+1]+sum(tn(D[k],e) for k,e in E.items()))*SAFE
trR=[sum(float(np.trace(M)) for M in r.values())*(1+1e-9)+e for r,e in zip(R,rR)]          # trace norm of the exact (positive) matrices
# ---- two-site matrices D[s1,s2;t1,t2] = <E^i_{s1 t1} (string) E^j_{s2 t2}> = <psi| |s1 s2><t1 t2| |psi> in the ordered basis of the sites i<j
def rdm(i,j):
  D=np.zeros((4,)*4); rad=0.
  for s1 in range(4):
    for t1 in range(s1,4):
      X={};E={}; odd=(sum(chg[s1])+sum(chg[t1]))%2; A=AA[i]; g=GG[i]
      for tau,B in A[s1].items():
        k=(tau[0]-chg[s1][0],tau[1]-chg[s1][1]); t=(k[0]+chg[t1][0],k[1]+chg[t1][1])
        if t in A[t1] and k in LI[i]:
          x=LI[i][k]; Y=x@A[t1][t]; acc(X,E,(tau,t),B.T@Y,gam(x.shape[1])*fro(x)*FF[i][t1,t]*sqrt(g)+gam(B.shape[0])*FF[i][s1,tau]*fro(Y))
      r=(g*RI[i]+tot(E))*SAFE
      for m in range(i+1,j):
        A=AA[m]; g=GG[m]; Z={};E={}
        for (a,b),x in X.items():
          for s in range(4):
            a2=(a[0]+chg[s][0],a[1]+chg[s][1]); b2=(b[0]+chg[s][0],b[1]+chg[s][1])
            if a2 in A[s] and b2 in A[s]:
              Y=x@A[s][b2]; v=A[s][a2].T@Y; acc(Z,E,(a2,b2),-v if odd and s in(1,2) else v,gam(x.shape[1])*fro(x)*FF[m][s,b2]*sqrt(g)+gam(x.shape[0])*FF[m][s,a2]*fro(Y))
        X=Z; r=(g*r+tot(E))*SAFE
      A=AA[j]; g=GG[j]; opn=1.0
      for m in range(j+1): opn*=GG[m]*(1+1e-12)
      for s2 in range(4):
        for t2 in range(4):
          if any(chg[s1][q]+chg[s2][q]!=chg[t1][q]+chg[t2][q] for q in(0,1)): continue
          v=0.; e=0.; cnt=0
          for (a,b),x in X.items():
            a2=(a[0]+chg[s2][0],a[1]+chg[s2][1])
            if a2 in A[s2] and a2 in A[t2] and a2 in R[j+1]:
              Y=x@A[t2][a2]; M=A[s2][a2].T@Y; Q=R[j+1][a2]; w=float((M*Q.T).sum()); fM=fro(M); fQ=fro(Q); v+=w; cnt+=1
              e+=(gam(x.shape[1])*fro(x)*FF[j][t2,a2]*sqrt(g)+gam(x.shape[0])*FF[j][s2,a2]*fro(Y))*fQ+gam(M.size)*fM*fQ+cnt*u*(abs(v)+abs(w))
          D[s1,s2,t1,t2]=D[t1,t2,s1,s2]=v
          rad=max(rad,(e+g*r*trR[j+1]+opn*rR[j+1])*SAFE)                    # |tr(dX R)| <= |dX| |R|_1 ; |tr(X dR)| <= |X| |dR|_1
  return D,rad
# ---- gate and dressed operators with integers; sites of the lower cluster first
B=48; rmax=0.
def quant(D,rad):                                                          # integers in units 2^-B and an entrywise radius for D/<psi|psi>
  global rmax
  rmax=max(rmax,rad); return np.rint(np.ldexp(D.reshape(16,16),B)).astype(np.int64).astype(object),rad+2.0**-B+(abs(nn-1)+rI)*2
au=np.array([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]]); ad=np.array([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]]); Pa=np.diag([1,-1,-1,1])
def modes(m): 
  def f(o,i):
    r=np.eye(1,dtype=np.int64)
    for j in range(m): r=np.kron(r,Pa if j<i else o if j==i else np.eye(4,dtype=np.int64))
    return r
  return [[f(a,i) for a in(au,ad)] for i in range(m)]
hop=lambda c,i,j:sum(c[i][s].T@c[j][s]+c[j][s].T@c[i][s] for s in(0,1))
dbl=lambda c,i:c[i][0].T@c[i][0]@c[i][1].T@c[i][1]
def gate(c,a,b):                                                          # den*u, den = p^2+q^2, u = 1 + (cos-1) T^2.. on the plane, T = generator with T^3 = -T
  p,q=pq; one=np.eye(len(c[0][0]),dtype=np.int64); nb=lambda i,s:c[i][s].T@c[i][s]; M=0
  for s in(0,1): M=M+nb(a,1-s)@c[a][s].T@c[b][s]@(one-nb(b,1-s))+nb(b,1-s)@c[b][s].T@c[a][s]@(one-nb(a,1-s))
  T2=M-M.T                                                                # = 2 T
  assert (T2@T2@T2==-4*T2).all()
  # u = 1 + sin T + (1-cos) T^2, sin = 2pq/den, 1-cos = 2p^2/den ; T = T2/2
  num=2*(p*p+q*q)*one+2*p*q*T2+p*p*(T2@T2); den=2*(p*p+q*q); assert (num.T@num==den*den*one).all(); return num,den
def conj(W,u): return u.T.astype(object)@W.astype(object)@u.astype(object)
def bil(ra,rb,W,den):                                                     # tr[(ra x rb) W]/den and the error from the radii
  (a,ea),(b,eb)=ra,rb; x=y=0; i,j=np.nonzero(W); na=len(a); nb=len(b); v=W[i,j]
  pa=a[j//nb,i//nb]; pb=b[j%nb,i%nb]; x=int((pa*pb*v).sum()); w=float(sum(abs(t) for t in v)/den)
  err=float((abs(pa)*abs(v)).sum()/den/2**B)*eb+float((abs(pb)*abs(v)).sum()/den/2**B)*ea+w*ea*eb
  return F(x,den<<(2*B)),err*SAFE
def one(D,k): (d,e)=D; d=d.reshape(4,4,4,4); return (sum(d[:,s,:,s] for s in range(4)) if k==0 else sum(d[s,:,s,:] for s in range(4))),4*e
c2,c3,c4=modes(2),modes(3),modes(4); den=0
u2,den=gate(c2,0,1); W2=conj(-hop(c2,0,1)+U*(dbl(c2,0)+dbl(c2,1)),u2)-(U*(dbl(c2,0)+dbl(c2,1))).astype(object)*den**2
ga,_=gate(c3,1,2); Wa=conj(-hop(c3,0,1),ga)+hop(c3,0,1).astype(object)*den**2                                # lower cluster (Ly-2),(Ly-1); upper (0)
gb,_=gate(c3,0,1); Wb=conj(-hop(c3,1,2),gb)+hop(c3,1,2).astype(object)*den**2                                # lower (Ly-1); upper (0),(1)
g1,_=gate(c4,0,2); g2,_=gate(c4,1,3); assert (g1@g2==g2@g1).all(); K4=-(hop(c4,0,1)+hop(c4,2,3)); W4=conj(conj(K4,g1),g2)-K4.astype(object)*den**4
dE=F(0); err=0.; o=lambda x,y:x*Ly+y; prev=None
for x in range(Lx):
  lo_=quant(*rdm(o(x,0),o(x,1))); up_=quant(*rdm(o(x,Ly-2),o(x,Ly-1))); bot=one(lo_,0); top=one(up_,1)
  parts=[bil(top,bot,W2,den**2),bil(up_,bot,Wa,den**2),bil(top,lo_,Wb,den**2)]
  if x<Lx-1: parts.append(bil(quant(*rdm(o(x,Ly-1),o(x+1,Ly-1))),quant(*rdm(o(x,0),o(x+1,0))),W4,den**4))
  for v,e in parts: dE+=v; err+=e
print(f'{Lx}x{Ly} open cluster, (N_up,N_dn)={up_dn[0]}, U={U}: norm {nn!r} +- {rI:.2e}, <H> {hh!r} +- {rH:.2e}; isometry defect <= {gmax:.2e}, t={time.time()-t0:.0f} s')
print(f'gates with tan(phi/2)={pq[0]}/{pq[1]}: change per cluster {float(dE):.9f} +- {err:.2e}; largest radius of a density-matrix entry {rmax:.2e}, t={time.time()-t0:.0f} s')
if not np.isfinite([err,rmax]).all(): fail('not a finite number')
num=F(hh)+F(rH); e0=num/((F(nn)+F(rI)) if num<0 else F(nn)-F(rI)); e=(e0+dE+F(err*(1+1e-6)))/L
Eb=F(-((-e*10**9).__floor__()),10**9); assert Eb>=e; n=F(N,L)
print(f'ACCEPTED: e({n}) <= {float(Eb):.9f}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_upper=str(Eb),e_upper_float=float(Eb),cluster=[Lx,Ly],N=N,gate=pq)))
