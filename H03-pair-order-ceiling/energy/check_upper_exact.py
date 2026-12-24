#!/usr/bin/env python3
"""Exact upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U=8) from an integer matrix product state of an open
Lx x Ly cluster.  All numbers are integers; no rounding enters the bound.                usage: check_upper_exact.py state.npz [p q]

State.  psi = sum over the local states s_0 ... s_{L-1} of the number A_0[s_0] A_1[s_1] ... A_{L-1}[s_{L-1}] |s_0 ... s_{L-1}>, with integer
matrices A_i[s] built from the integers of the file (below).  Sites i = x Ly + y; s = 0 empty, 1 up, 2 down, 3 = c+_up c+_down|0>.  Bond indices
carry (N_up,N_dn) of the sites to the left, and A_i[s] connects (a,b) to (a,b)+(N_up,N_dn)(s) only.  The last bond has the single index (N/2,N/2).
So psi has exactly these electron numbers, and nu = <psi|psi>, h = <psi|H|psi> are integers.  Result: e(N/L) <= h/(nu L) (proof_energy_bounds.md, Theorem 1).
Evaluation.  nu and h are computed modulo many primes p < 2^22 and reconstructed by the Chinese remainder theorem.  This is exact because
  |nu| <= B = prod_i max_k sum_l |G_i[k,l]|,  G_i = sum_s A_i[s]^T A_i[s],  and  |h| <= (2 bonds + U L) B,
and the product of the primes is larger than twice this.  Modular matrix products are done in double precision: residues have |x| <= 2^21 and at
most 1000 terms are added, so every partial sum is an integer below 2^53 and is represented exactly.
With p q: the product state is dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0) (proof_energy_bounds.md, Theorem 1b).
The one- and two-site matrices <psi| |s><t| |psi> are integers of size <= nu.  They are reconstructed in the same way, and the change of the energy
is a rational number, evaluated with integers of arbitrary size.
"""
import sys,re,json,time,builtins,warnings,numpy as np
from fractions import Fraction as F
t0=time.time(); U=8
def print(*a,**k): builtins.print(*[re.sub('[^ -~]','?',str(x)) for x in a],**k)          # nothing but plain characters reaches the terminal: no line break, no control sequence
warnings.showwarning=lambda m,*a,**k: print('warning:',clean(m),file=sys.stderr)
def clean(s): return re.sub('(?i)accepted|verdict','_',re.sub('[^ -~]','?',str(s)))          # text from a file cannot start a new line or imitate the result
def fail(m): print('REJECTED:',clean(m)); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {clean(v)[:100]})')
sys.excepthook=malformed
if len(sys.argv) not in(2,4): fail('usage: check_upper_exact.py state.npz [p q]')
pq=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)==4 else None
if pq and not(1<=pq[1]<=1000 and abs(pq[0])<=pq[1]): fail('rotation angle')
z=np.load(sys.argv[1],allow_pickle=False)
if sorted(z.files)!=['Lx','Ly','N','body','rec']: fail('unexpected or repeated arrays')
def scalar(k,hi):
  a=z[k]
  if a.dtype!=np.int64 or a.shape!=() or not 1<=int(a)<=hi: fail(f'{k} must be an integer in [1, {hi}]')
  return int(a)
Lx,Ly=scalar('Lx',64),scalar('Ly',16); L=Lx*Ly; N=scalar('N',2*L-1); rec,body=z['rec'],z['body']
if rec.dtype!=np.int16 or body.dtype!=np.int16 or rec.ndim!=2 or rec.shape[1]!=9 or body.ndim!=1: fail('array types or shapes')
body=body.astype(np.int64)
# ---- blocks M[(n,j),(n',j')] of site i.  A label (n,j), j = 0,1,..., stands for the j+1 values m = -j,-j+2,...,j with (N_up,N_dn) = ((n+m)/2,(n-m)/2)
red=[{} for _ in range(L)]; p=0
for i,nl,jl,ns,js,nr,jr,a,b in rec.astype(int).tolist():
  if not(0<=i<L and a>0 and b>0 and nl>=0 and jl>=0 and jr>=0 and (ns,js) in((0,0),(1,1),(2,0)) and nr==nl+ns and abs(jl-jr)==js): fail('block labels')
  if ((nl,jl),ns,(nr,jr)) in red[i]: fail('repeated block')
  if p+a*b>len(body): fail('data too short')
  red[i][(nl,jl),ns,(nr,jr)]=body[p:p+a*b].reshape(a,b); p+=a*b
if p!=len(body): fail('data too long')
def layout(dims):
  o={}
  for (n,j),d in sorted(dims.items()):
    for m in range(-j,j+1,2):
      s=o.setdefault(((n+m)//2,(n-m)//2),{}); k=sum(x.stop-x.start for x in s.values()); s[(n,j)]=slice(k,k+d)
  return o
size=lambda s:sum(x.stop-x.start for x in s.values()); chg=[(0,0),(1,0),(0,1),(1,1)]; dmax=0; B=1; AA=[]; left={(0,0):1}; Ll=layout(left)
def exact(P,Q):                                         # integer matrix product, checked to stay below 2^53
  if P.shape[1]*int(abs(P).max())*int(abs(Q).max())>=2**53: fail('integer range')
  return np.rint(P.astype(float)@Q.astype(float)).astype(np.int64)
for i in range(L):
  right={}
  for (a,ns,b),M in red[i].items():
    if a not in left or M.shape[0]!=left[a] or right.setdefault(b,M.shape[1])!=M.shape[1]: fail('bond dimensions')
  if i==L-1 and right!={(N,0):1}: fail('final electron number')
  Lr=layout(right); A=[{} for _ in chg]; g=0
  for tau,cols in Lr.items():
    G=np.zeros((size(cols),)*2,np.int64)
    for s,(cu,cd) in enumerate(chg):
      sg=(tau[0]-cu,tau[1]-cd)
      if sg not in Ll: continue
      rows=Ll[sg]; X=np.zeros((size(rows),size(cols)),np.int64); ml=sg[0]-sg[1]; ns=cu+cd
      for (nl,jl),ra in rows.items():
        for (nr,jr),cb in cols.items():
          M=red[i].get(((nl,jl),ns,(nr,jr)))
          if M is not None: X[ra,cb]=M*(1 if ns!=1 or jr==jl+1 else -(jl-ml)//2 if s==1 else (jl+ml)//2)     # integer factors; any choice defines a state
      if X.any(): A[s][tau]=X; G+=exact(X.T,X)
    dmax=max(dmax,size(cols)); g=max(g,int(abs(G).sum(1).max()))
  if g==0: fail('the state is zero')
  if max((int(abs(X).max()) for a in A for X in a.values()))>2**21-1: fail('integer range')
  B*=g; AA.append([{t:X.astype(float) for t,X in a.items()} for a in A]); left,Ll=right,Lr
if dmax>1000: fail('bond dimension above 1000')
if pq and Ly<3: fail('rotations need Ly >= 3')
pairs2=[] if not pq else [(x*Ly+y,x*Ly+y+1) for x in range(Lx) for y in(0,Ly-2)]+[(x*Ly+y,x*Ly+y+Ly) for x in range(Lx-1) for y in(0,Ly-1)]
four=[(a,b,c,d) for a in range(4) for b in range(4) for c in range(a,4) for d in range(4) if all(chg[a][q]+chg[b][q]==chg[c][q]+chg[d][q] for q in(0,1))]
bonds=(Lx-1)*Ly+Lx*(Ly-1); need=2*(2*bonds+U*L)*B+1
def contract(p):                                        # nu, h and the two-site matrices modulo p
  red_=lambda M:M-np.rint(M*(1/p))*p                    # M integer, |M| < 2^53: the result is exact, congruent to M, and at most p/2+2 in size
  lsec=lambda s,t:(t[0]-chg[s][0],t[1]-chg[s][1])
  def sand(D,A,X,s1,t1,s2,t2,c):                        # D[t1,t2] += c A_s1^T X A_s2 for integers |c| <= 8
    P,R=A[s1].get(t1),A[s2].get(t2)
    if P is None or R is None: return
    x=X.get((lsec(s1,t1),lsec(s2,t2)))
    if x is None: return
    M=red_(P.T@red_(x@R)); D[t1,t2]=D[t1,t2]+c*M if (t1,t2) in D else c*M          # at most 40 terms of size 2^25 before the next reduction
  I={((0,0),(0,0)):np.ones((1,1))}; H={}; O={}; env=[]          # O[j,spin]: c+_j waiting for its partner, with the string (-1)^n
  for i in range(L):
    A=AA[i]; T=sorted({t for a in A for t in a}); env.append(I); nI={}; nH={}; nO={}
    for t in T:
      for s in range(4): sand(nI,A,I,s,t,s,t,1); sand(nH,A,H,s,t,s,t,1)
      sand(nH,A,I,3,t,3,t,U)
    X={}
    for j in ([i-Ly] if i>=Ly else [])+([i-1] if i%Ly else []):        # -(c+_j c_i + h.c.);  c_up: 1->0, 3->2;  c_dn: 2->0, 3->1 with sign -
      for sp,pairs in((0,((0,1,1),(2,3,1))),(1,((0,2,1),(1,3,-1)))):
        for t in T:
          for s1,s2,c in pairs: sand(X,A,O[j,sp],s1,t,s2,t,-c)
    for k,M in X.items(): nH[k]=nH[k]+M+M.T if k in nH else M+M.T
    for (j,sp),ob in O.items():
      if j+Ly>i:
        D=nO[j,sp]={}
        for t in T:
          for s,c in((0,1),(1,-1),(2,-1),(3,1)): sand(D,A,ob,s,(t[0]+(sp==0),t[1]+(sp==1)),s,t,c)
    if i<L-1:                                           # c+_i (-1)^n_i:  up 0->1, 2->3 with sign -;  down 0->2, 1->3 with sign (-)(-) = +
      for sp,pairs in((0,((1,0,1),(3,2,-1))),(1,((2,0,1),(3,1,1)))):
        D=nO[i,sp]={}
        for t in T:
          for s1,s2,c in pairs: sand(D,A,I,s1,(t[0]+(sp==0),t[1]+(sp==1)),s2,t,c)
    I,H,O=({k:red_(M) for k,M in nI.items()},{k:red_(M) for k,M in nH.items()},{q:{k:red_(M) for k,M in D.items()} for q,D in nO.items()})
  k=((N//2,N//2),)*2; f=lambda D:int(D[k][0,0])%p if k in D else 0
  out=[f(I),f(H)]
  if pairs2:                                            # right environments and <psi| |s1 s2><t1 t2| |psi> for the sites i < j, string P between them if |s1><t1| is odd
    R=[None]*L+[{(N//2,N//2):np.ones((1,1))}]
    for i in range(L-1,0,-1):
      D={}
      for s in range(4):
        for t,M in AA[i][s].items():
          if t in R[i+1]: k=lsec(s,t); D[k]=D.get(k,0)+red_(red_(M@R[i+1][t])@M.T)
      R[i]={k:red_(M) for k,M in D.items()}
    for i,j in pairs2:
      X={}
      for s1 in range(4):
        for t1 in range(s1,4):
          D={}
          for (k,_),x in env[i].items(): a=(k[0]+chg[s1][0],k[1]+chg[s1][1]); b=(k[0]+chg[t1][0],k[1]+chg[t1][1]); sand(D,AA[i],env[i],s1,a,t1,b,1)
          for m in range(i+1,j):
            E={}
            for a,b in D:
              for s in range(4): sand(E,AA[m],D,s,(a[0]+chg[s][0],a[1]+chg[s][1]),s,(b[0]+chg[s][0],b[1]+chg[s][1]),-1 if s in(1,2) and (sum(chg[s1])+sum(chg[t1]))%2 else 1)
            D={k:red_(M) for k,M in E.items()}
          X[s1,t1]=D
      for s1,s2,t1,t2 in four:
        D={}; v=0
        for a,b in X[s1,t1]: sand(D,AA[j],X[s1,t1],s2,(a[0]+chg[s2][0],a[1]+chg[s2][1]),t2,(b[0]+chg[t2][0],b[1]+chg[t2][1]),1)
        for (a,b),M in D.items():
          if a in R[j+1]: assert a==b; v+=int(red_(red_(M)*R[j+1][a].T).sum())          # elements below 2^43, then at most 10^6 terms of size 2^21
        out.append(v%p)
  return out
def primes():                                           # all primes below 2^22 in descending order
  s=np.ones(2**22,bool); s[:2]=False
  for q in range(2,2**11):
    if s[q]: s[q*q::q]=False
  return np.nonzero(s)[0][::-1].tolist()
P=1; used=0; val=np.zeros(2+len(pairs2)*len(four),object)
for p in primes():
  val=val+P*((np.array(contract(p),object)-val)*pow(P,-1,p)%p); P*=p; used+=1
  if P>=need: break
else: fail('not enough primes')
val=[int(x)-P if 2*x>P else int(x) for x in val]; nu,h=val[:2]
if nu==0: fail('the state is zero')
assert 0<nu<=B and 2*abs(h)<need and all(abs(x)<=nu for x in val[2:])
dE=F(0)
if pq:                                                  # ---- change of the energy per cluster by the rotations; matrices of integers on 2, 3 or 4 sites, lower cluster first
  au=np.array([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]]); ad=np.array([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]]); Pa=np.diag([1,-1,-1,1])
  def modes(m):
    def g(o,i):
      r=np.eye(1,dtype=np.int64)
      for j in range(m): r=np.kron(r,Pa if j<i else o if j==i else np.eye(4,dtype=np.int64))
      return r
    return [[g(a,i) for a in(au,ad)] for i in range(m)]
  hop=lambda c,i,j:sum(c[i][s].T@c[j][s]+c[j][s].T@c[i][s] for s in(0,1)); dbl=lambda c,i:c[i][0].T@c[i][0]@c[i][1].T@c[i][1]; den=2*(pq[0]**2+pq[1]**2)
  def gate(c,a,b):                                      # den u,  u = 1 + sin T + (1-cos) T^2,  sin = 2pq/(p^2+q^2),  1-cos = 2p^2/(p^2+q^2),  T2 = 2T
    one=np.eye(len(c[0][0]),dtype=np.int64); n_=lambda i,s:c[i][s].T@c[i][s]; M=0
    for i,j in((a,b),(b,a)):
      for s in(0,1): M=M+n_(i,1-s)@c[i][s].T@c[j][s]@(one-n_(j,1-s))
    T2=M-M.T; assert (T2@T2@T2==-4*T2).all(); num=den*one+2*pq[0]*pq[1]*T2+pq[0]**2*(T2@T2); assert (num.T@num==den*den*one).all(); return num
  conj=lambda W,u:u.T.astype(object)@W.astype(object)@u.astype(object)
  def bil(a,b,W,d):                                     # tr[(a x b) W]/(d nu^2)
    i,j=np.nonzero(W); m=len(b); return F(int((a[j//m,i//m]*b[j%m,i%m]*W[i,j]).sum()),d*nu*nu)
  rho={}
  for m,ij in enumerate(pairs2):
    D=np.zeros((16,16),object)
    for (a,b,c,d),x in zip(four,val[2+m*len(four):]): D[4*a+b,4*c+d]=D[4*c+d,4*a+b]=x
    assert np.trace(D)==nu; rho[ij]=D
  c2,c3,c4=modes(2),modes(3),modes(4); V=U*(dbl(c2,0)+dbl(c2,1)); u2,ga,gb,g1,g2=gate(c2,0,1),gate(c3,1,2),gate(c3,0,1),gate(c4,0,2),gate(c4,1,3); assert (g1@g2==g2@g1).all()
  K4=-(hop(c4,0,1)+hop(c4,2,3)); W2=conj(V-hop(c2,0,1),u2)-V.astype(object)*den**2; Wa=conj(-hop(c3,0,1),ga)+hop(c3,0,1).astype(object)*den**2
  Wb=conj(-hop(c3,1,2),gb)+hop(c3,1,2).astype(object)*den**2; W4=conj(conj(K4,g1),g2)-K4.astype(object)*den**4
  for x in range(Lx):
    lo,up=rho[x*Ly,x*Ly+1],rho[x*Ly+Ly-2,x*Ly+Ly-1]; q=lambda D:D.reshape(4,4,4,4); bot=sum(q(lo)[:,s,:,s] for s in range(4)); top=sum(q(up)[s,:,s,:] for s in range(4))
    dE+=bil(top,bot,W2,den**2)+bil(up,bot,Wa,den**2)+bil(top,lo,Wb,den**2)
    if x<Lx-1: dE+=bil(rho[x*Ly+Ly-1,x*Ly+2*Ly-1],rho[x*Ly,x*Ly+Ly],W4,den**4)
e=F(h,nu*L)+dE/L; Eb=F(-((-e*10**9).__floor__()),10**9); n=F(N,L)
if Eb<e: fail('rounding')
print(f'{Lx}x{Ly} open cluster, N_up = N_dn = {N//2}, U={U}: largest block {dmax}, <psi|psi> has {nu.bit_length()} bits (bound {B.bit_length()}), {used} primes, t={time.time()-t0:.0f} s')
print(f'energy per site h/(nu L) = {float(F(h,nu*L))!r}'+(f', with rotations tan(phi/2) = {pq[0]}/{pq[1]}: {float(e)!r}' if pq else '')); print(f'ACCEPTED: e({n}) <= {float(Eb):.9f}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_upper=str(Eb),e_upper_float=float(Eb),cluster=[Lx,Ly],N=N,**(dict(gate=pq) if pq else {}),norm=str(nu),energy=str(h))))
