#!/usr/bin/env python3
"""Rigorous upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U=8) from a matrix product state of an open Lx x 4
cluster and one orthogonal gate per column on every seam between clusters.     usage: check_upper_gates4.py state.npz gates.npz

Trial state.  Phi = product of copies of the cluster state psi on all translates of the cluster; Psi = (prod of gates) Phi.  The gate of
column x acts on the four sites (x,2),(x,3) of a cluster and (x,0),(x,1) of the cluster above it, so the gates are disjoint and cover all
sites.  It is a real matrix on the 256 states of these sites (ordered as listed) with matrix elements only between states of equal
(N_up,N_dn).  The file gives its entries as integers times 2^-14; the program orthogonalises them in double precision to a matrix u.  The
gate of the trial state is the exact orthogonal polar factor of u, which differs from u by at most |u^T u - 1| in operator norm.
Evaluation.  Every term of H is dressed by one or two gates and its expectation value needs only four-site density matrices of psi
(proof_gates4.md).  They are contracted in double precision with a proved error radius, as in check_upper.py.
Rounding rules: |fl(PQ)-PQ|_F <= g_k |P|_F |Q|_F, g_k = k u/(1-k u); an elementwise product sum of n terms has error <= g_n |P|_F |Q|_F.
"""
import sys,json,time,numpy as np
from fractions import Fraction as Fr
from math import sqrt
u=2.0**-53; SAFE=1.001; t0=time.time()
gam=lambda k:(k+2)*u/(1-(k+2)*u)
fro=lambda M:float(np.sqrt((M*M).sum()))*(1+1e-9)
U=8
def fail(m): print('REJECTED:',ascii(str(m))[1:-1]); sys.exit(1)      # one line: text from the file cannot imitate a verdict
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {ascii(str(v)[:100])})')
sys.excepthook=malformed                              # any exception, also a NaN met by Fraction, ends the program with exit code 1
if len(sys.argv)!=3: fail('usage: check_upper_gates4.py state.npz gates.npz')
# ---- input: integer arrays of fixed type and shape only
z=np.load(sys.argv[1],allow_pickle=False)
if sorted(z.files)!=sorted(['Lx','Ly','N','rec','body','big','exps']): fail('unexpected or repeated arrays')
def scalar(k,hi):
  a=z[k]
  if a.dtype!=np.int64 or a.shape!=() or not 1<=int(a)<=hi: fail(f'{k} must be an integer in [1, {hi}]')
  return int(a)
Lx,Ly=scalar('Lx',256),scalar('Ly',16); L=Lx*Ly; N=scalar('N',2*L-1)
if Ly!=4: fail('Ly must be 4')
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
# ---- gates
w=np.load(sys.argv[2],allow_pickle=False)
if w.files!=['gates'] or w['gates'].dtype!=np.int16: fail('gates: arrays')
qu=np.array([sum(chg[(k>>2*(3-j))&3][0] for j in range(4)) for k in range(256)]); qd=np.array([sum(chg[(k>>2*(3-j))&3][1] for j in range(4)) for k in range(256)])
ri,rj=np.nonzero((qu[:,None]==qu[None])&(qd[:,None]==qd[None]))
if w['gates'].shape!=(Lx,len(ri)): fail('gates: shape')
gate=[];eta=0.
for x in range(Lx):
  a=np.zeros((256,256)); a[ri,rj]=w['gates'][x]*2.0**-14
  for _ in range(5): a=a@(3*np.eye(256)-a.T@a)/2                             # Newton steps towards the polar factor
  if not np.isfinite(a).all() or a[(qu[:,None]!=qu[None])|(qd[:,None]!=qd[None])].any(): fail('gate')
  G=a.T@a; f=fro(a); d_=fro(G-np.eye(256))+gam(256)*f*f+u*(fro(G)+16); eta=max(eta,d_); gate.append(a)
  if not d_<1e-8: fail('gate is not orthogonal')                              # tested here and not after the loop: max drops a NaN
eta*=SAFE
left={(0,0):1}; Ll=layout(left); Rf={(0,0):np.ones((1,1))}
I={(0,0):np.ones((1,1))}; rI=0.; gmax=0.; AA=[]; GG=[]; FF=[]; RI=[]; LI=[]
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
  # norm environment: X -> sum_s A_s^T X A_s
  nI={};eI={}
  for (s,tau),f in FA.items():
    k=(tau[0]-chg[s][0],tau[1]-chg[s][1])
    if k in I: x=I[k]; Y=x@A[s][tau]; acc(nI,eI,tau,A[s][tau].T@Y,gam(x.shape[1])*fro(x)*f*rg+gam(x.shape[0])*f*fro(Y))
  rI=(g*rI+tot(eI))*SAFE; I=nI; left,Ll=right,Lr
if len(I)!=1: fail('final charge')
(fin,nn),=I.items()
if nn.shape!=(1,1) or sum(fin)!=N: fail('final charge')
nn=float(nn[0,0])
(rf,)=Rf.values()                                      # the state in the file is rf times the orthonormalised state, up to rounding
if rf.shape!=(1,1) or not 1e-3<abs(float(rf[0,0]))<1e3: fail('the state in the file is zero or far from normalised')
if not np.isfinite([nn,rI,gmax]).all() or not abs(nn-1)+rI<1e-6 or not gmax<1e-6: fail('norm not close to 1')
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
Pmax=1.
for g in GG: Pmax*=g*(1+1e-12)                                               # >= operator norm of any partial contraction of matrix units
# ---- four-site matrices D[s,t] = <psi| |s><t| |psi>, s and t = states of the sites i1,i1+1,i3,i3+1 in the ordered basis
plus=lambda a,b:(a[0]+b[0],a[1]+b[1]); minus=lambda a,b:(a[0]-b[0],a[1]-b[1])
oddc=lambda c,d:(sum(sum(chg[s]) for s in c+d))%2
def sandwich(B1,x,B2,f1,f2): Y=x@B2; return B1.T@Y,gam(x.shape[1])*fro(x)*f2*1.01+gam(x.shape[0])*f1*fro(Y)
def open_site(X,i):                                                          # operator-norm radius
  Y={}; A,FA,g=AA[i],FF[i],GG[i]
  for (c,d),(bl,r) in X.items():
    for s in range(4):
      for t in range(4):
        o={};E=0.
        for (a,b),x in bl.items():
          a2,b2=plus(a,chg[s]),plus(b,chg[t])
          if a2 in A[s] and b2 in A[t]: o[a2,b2],e=sandwich(A[s][a2],x,A[t][b2],FA[s,a2],FA[t,b2]); E+=e*e
        if o: Y[c+(s,),d+(t,)]=(o,(g*r+sqrt(E))*SAFE)
  return Y
def pass_site(X,i):
  Y={}; A,FA,g=AA[i],FF[i],GG[i]
  for (c,d),(bl,r) in X.items():
    o={};E={}; od=oddc(c,d)
    for (a,b),x in bl.items():
      for s in range(4):
        a2,b2=plus(a,chg[s]),plus(b,chg[s])
        if a2 in A[s] and b2 in A[s]: v,e=sandwich(A[s][a2],x,A[s][b2],FA[s,a2],FA[s,b2]); acc(o,E,(a2,b2),-v if od and s in(1,2) else v,e)
    if o: Y[c,d]=(o,(g*r+tot(E))*SAFE)
  return Y
def open_back(X,i):                                                          # trace-norm radius
  Y={}; A,FA,g=AA[i],FF[i],GG[i]
  for (c,d),(bl,r) in X.items():
    for s in range(4):
      for t in range(4):
        o={};E=0.
        for (a2,b2),x in bl.items():
          if a2 in A[s] and b2 in A[t]:
            v,e=sandwich(A[s][a2].T,x,A[t][b2].T,FA[s,a2],FA[t,b2]); o[minus(a2,chg[s]),minus(b2,chg[t])]=v; E+=e*sqrt(min(v.shape))
        if o: Y[(s,)+c,(t,)+d]=(o,(g*r+E)*SAFE)
  return Y
def rdm4(i1,i3):
  X={((),()):({(k,k):M for k,M in LI[i1].items()},RI[i1])}; X=open_site(open_site(X,i1),i1+1)
  for m in range(i1+2,i3): X=pass_site(X,m)
  Z={((),()):({(k,k):M for k,M in R[i3+2].items()},rR[i3+2])}; Z=open_back(open_back(Z,i3+1),i3)
  D=np.zeros((256,256)); rad=np.zeros((256,256)); groups={}
  diag={c:sum(float(np.trace(M)) for M in bl.values())*(1+1e-9)+r for (c,d),(bl,r) in Z.items() if c==d}        # Z(c,c) >= 0: trace norm = trace
  z1=lambda c,d:sqrt(diag[c]*diag[d])*SAFE if c in diag and d in diag else 0.           # Z(c,d) = M_c R M_d^T: |Z(c,d)|_1 <= (tr Z(c,c) tr Z(d,d))^(1/2)
  for (c,d),(bl,r) in X.items(): groups.setdefault(minus(*next(iter(bl))),([],[]))[0].append((c,d))      # charge difference of bra and ket
  for (c,d),(bl,r) in Z.items():
    g=groups.get(minus(*next(iter(bl))))
    if g: g[1].append((c,d))
  num=lambda c:sum(chg[s][0]*16+chg[s][1] for s in c)
  for g,(xs,zs) in groups.items():
    if not zs: continue
    shp={}
    for S,ks in((X,xs),(Z,zs)):
      for k in ks:
        for q,M in S[k][0].items():
          if shp.setdefault(q,M.shape)!=M.shape: fail('bond dimensions')
    off={};n=0
    for q in sorted(shp): off[q]=n; n+=shp[q][0]*shp[q][1]
    def rows(S,ks):
      W=np.zeros((len(ks),n))
      for k,q in enumerate(ks):
        for b,M in S[q][0].items(): W[k,off[b]:off[b]+M.size]=M.ravel()
      return W,np.sqrt((W*W).sum(1))*(1+1e-9)
    MX,fx=rows(X,xs); MZ,fz=rows(Z,zs); V=MX@MZ.T; rz1=np.array([z1(*q) for q in zs]); ex=np.array([X[q][1] for q in xs]); ez=np.array([Z[q][1] for q in zs])
    E=gam(n)*np.outer(fx,fz)+ex[:,None]*rz1[None,:]+(Pmax+ex)[:,None]*ez[None,:]     # |tr XZ - tr X'Z'| <= |X-X'| |Z|_1 + |X'| |Z-Z'|_1
    for k,(c,d) in enumerate(xs):
      for l,(e,f) in enumerate(zs):
        if num(c)+num(e)==num(d)+num(f): p=c[0]*64+c[1]*16+e[0]*4+e[1],d[0]*64+d[1]*16+f[0]*4+f[1]; D[p]=V[k,l]; rad[p]=E[k,l]
  return D,(rad+2*(abs(nn-1)+rI)*(abs(D)+rad))*SAFE                          # radii of the elements of D/<psi|psi>; elements between different charges vanish
# ---- local operators on four sites, ordered basis; F = u^T C u with an operator-norm radius dF
au=np.array([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]]); ad=np.array([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]]); p1=np.array([1,-1,-1,1])
def mode(o,i):
  r=np.eye(1,dtype=np.int64)
  for j in range(4): r=np.kron(r,np.diag(p1) if j<i else o if j==i else np.eye(4,dtype=np.int64))
  return r
C=[[mode(a,i) for a in(au,ad)] for i in range(4)]; H4=sum(U*C[i][0].T@C[i][0]@C[i][1].T@C[i][1] for i in range(4))-sum(C[i][s].T@C[i+1][s]+C[i+1][s].T@C[i][s] for i in range(3) for s in(0,1))
fu=max(fro(a) for a in gate); g256=gam(256); dF=(2*eta+eta*eta+2*g256*fu*fu)*SAFE                    # C has at most one entry +-1 per row: C u is exact
nH=float(abs(H4).sum(1).max()); dH=((2*eta+eta*eta)*nH+2*g256*fro(H4.astype(float))*fu*fu)*SAFE       # |H4| <= largest row sum
pp=np.kron(p1,p1).astype(float); even=(np.outer(pp,pp)>0).astype(float)[None,None]; split=lambda F:F.reshape(16,16,16,16).transpose(0,2,1,3)      # F[ab,a'b'] -> [a a',b b']
perm=lambda D:split(D).reshape(256,256); sab=lambda M:float(abs(M).sum())*(1+1e-9)
total=0.;err=0.;rmax=0.;rung=[];part=[0.,0.,0.]
for x in range(Lx): D,e=rdm4(4*x,4*x+2); rung.append((D,e)); rmax=max(rmax,e.max())
def lower_pair(x): D,e=rung[x]; return np.einsum('asbs->ab',D.reshape(16,16,16,16)),(np.einsum('asbs->ab',e.reshape(16,16,16,16))+gam(16)*np.einsum('asbs->ab',abs(D).reshape(16,16,16,16)))*SAFE          # sites (x,0),(x,1)
def upper_pair(x): D,e=rung[x]; return np.einsum('sasb->ab',D.reshape(16,16,16,16)),(np.einsum('sasb->ab',e.reshape(16,16,16,16))+gam(16)*np.einsum('sasb->ab',abs(D).reshape(16,16,16,16)))*SAFE          # sites (x,2),(x,3)
F=[[[a.T@(C[j][s]@a) for s in(0,1)] for j in range(4)] for a in gate]                                 # sites j = (x,2),(x,3) below and (x,0),(x,1) above the seam
def add(v,e,k):
  global total,err
  total+=v; part[k]+=v; err+=(e+u*abs(total))*SAFE
g4=gam(256*256+8)
for x in range(Lx):
  (ra,ea),(rb,eb)=upper_pair(x),lower_pair(x)
  # (1) interactions and the three bonds inside the four sites of one gate
  G=gate[x].T@(H4@gate[x]); K=np.kron(ra,rb)
  add(float((G*K).sum()),dH+g4*fro(G)*fro(K)*1.01+float((abs(G)*(np.kron(abs(ra),eb)+np.kron(ea,abs(rb))+np.kron(ea,eb))).sum())*SAFE,0)
  # (2) bond (x,1)-(x,2) inside a cluster: c_(x,1) dressed by the gate on the seam below, c_(x,2) by the gate on the seam above
  for s in(0,1):
    Fa,Fb=split(F[x][0][s]),split(F[x][3][s]); A2=np.einsum('acbd,bd->ac',Fa,rb); B1=np.einsum('acbd,ac->bd',Fb,ra*pp[None]); Q=np.kron(B1.T*pp,A2); D,e=rung[x]
    fa,fb=fro(Fa),fro(Fb); dA=(dF+fa*fro(eb)+gam(260)*fa*(fro(rb)+1e-9))*SAFE; dB=(dF+fb*fro(ea)+gam(260)*fb*(fro(ra)+1e-9))*SAFE
    add(-2*float((Q*D).sum()),2*(float((abs(Q)*e).sum())*SAFE+dA*(1+dB)+dB*(1+dA)+dA*dB+g4*fro(Q)*(fro(D)+1e-9)*1.01),1)
  if x==Lx-1: continue
  # (3) the four bonds between the columns x and x+1: two gates on the same seam
  (Dl,el),(Du,eu)=rdm4(4*x,4*x+4),rdm4(4*x+2,4*x+6); rmax=max(rmax,el.max(),eu.max()); Dl,Du,el,eu=map(perm,(Dl,Du,el,eu)); fl,fup=fro(Dl)+fro(el),fro(Du)+fro(eu)
  for j in range(4):
    for s in(0,1):
      F1,F2=split(F[x][j][s].T)*pp[None,:,None,None],split(F[x+1][j][s])
      for a,b in((F1*even,F2*even),(F1*(1-even)*pp[None,None,None,:],F2*(1-even)*pp[None,:,None,None])):
        a=a.reshape(256,256); b=b.reshape(256,256); fa,fb=fro(a),fro(b); La=a@Dl; Mb=Du@b                 # value = sum (Du b)*(a Dl)
        add(-2*float((Mb*La).sum()),2*(float((abs(La@b.T)*eu).sum()+(abs(a.T@Mb)*el).sum())*SAFE+sab(a)*sab(b)*float(eu.max()*el.max())+(2*g256+g4)*fa*fb*fl*fup*1.01+2*g256*fa*fb*(fl*fro(eu)+fup*fro(el))*1.01),2)    # coefficients of the entries of Du, Dl times their radii
      add(0.,2*(2*dF*(1+dF)+dF*dF),2)                                                                            # u replaced by the exact gates
if not np.isfinite([total,err,rmax]).all(): fail('not a finite number')
e=(Fr(total)+Fr(err*(1+1e-6)))/L; Eb=Fr(-((-e*10**9).__floor__()),10**9); n=Fr(N,L)
if Eb<e: fail('rounding')
print(f'{Lx}x{Ly} open cluster, (N_up,N_dn)={fin}, U={U}: norm {nn!r} +- {rI:.2e}; isometry defect <= {gmax:.2e}; gates orthogonal to {eta:.1e}; largest radius of a density-matrix entry {rmax:.2e}')
print(f'energy per cluster {total!r} +- {err:.2e} (terms inside a gate, bonds between two seams, bonds between columns: {part}), t={time.time()-t0:.0f} s')
print(f'ACCEPTED: e({n}) <= {float(Eb):.9f}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_upper=str(Eb),e_upper_float=float(Eb),cluster=[Lx,Ly],N=N,parts=part)))
