#!/usr/bin/env python3
"""Exact upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U=8) from an integer matrix product state of an open
Lx x Ly cluster (Ly >= 3), dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0).  State format, residue arithmetic
and evaluation are those of check_upper_exact.py (same functions, see there); here the work is shared by several processes and residues can be stored.
Proof: Theorems 1 and 1b and Section 2.2 of the document "Certified bounds on e(7/8) of the square-lattice Hubbard model at U = 8: statements
and proofs", which is the file proof.md or proof_energy_bounds.md, depending on the package that contains this program.

  check_upper_exact_par.py state.npz p q all m [residues.npz]          compute all residues in this run with m processes; optionally store them
  check_upper_exact_par.py state.npz p q combine residues.npz          combine stored residues (seconds)
  check_upper_exact_par.py state.npz p q verify residues.npz m WHICH   recompute primes with m processes and compare them with the stored residues;
                                                                       WHICH = random:k, or a list of primes such as 4194301,4193869
Exit code 0 and the word ACCEPTED: only for "all".  This run has computed every residue itself and read no stored residue; the bound is certified.
Exit code 3: "combine" and "verify".  The number printed is what the stored residues give.  It is not certified by this run.
Exit code 1 and the word REJECTED: malformed input, a violated size bound, or a stored residue that differs from the recomputed one.

What a residue file holds: the version of the arithmetic, the SHA-256 of the state file, p and q, the cluster, the primes, and for every prime the
residues of the integers nu = <psi|psi>, h = <psi|H|psi> and x = <psi| |s><t| |psi>.  A file for another state, rotation, version or list of primes
is refused.  What it can prove: nothing by itself.  The numbers are tested after the reconstruction: 0 < nu <= B', |h| <= |H| nu, |x| <= nu, and
every two-site matrix has the trace nu.  B' is a proved upper bound of nu (function norm_bound).  These tests find errors in few primes: all true
integers have size <= V = |H| B'.  If the residues are wrong only for primes with product Q, a reconstructed integer differs from the true one by a
multiple of P/Q (P = product of all primes), so if P/Q > 2V it is either right or larger than V.  The program prints the largest k such that this
holds for any k primes.  If the residues of nu are right, |H| nu can replace V, and k is larger; this second number is printed too.  Residues that are wrong for more than k primes can pass all tests: a file in which h is replaced by 2h for every prime
does.  A reader who does not trust the file runs "all", or "verify" for primes of his own choice.  A file that gives a wrong number and passes
"combine" is wrong for at least k+1 primes, so a random selection finds an error with the probability printed by "verify random:k".
"""
import re,builtins,warnings,sys,os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')          # one thread per process, m processes
import json,time,hashlib,io,math,zipfile,random,multiprocessing,numpy as np
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
t0=time.time(); U=8
def print(*a,**k): builtins.print(*[re.sub('[^ -~]','?',str(x)) for x in a],**k)          # nothing but plain characters reaches the terminal: no line break, no control sequence
warnings.showwarning=lambda m,*a,**k: print('warning:',clean(m),file=sys.stderr)
def clean(s): return re.sub('(?i)accepted|verdict','_',re.sub('[^ -~]','?',str(s)))          # text from a file cannot start a new line or imitate the result
def fail(m): print('REJECTED:',clean(m)); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {clean(v)[:100]})')
sys.excepthook=malformed
arg=sys.argv[1:]; mode=arg[3] if len(arg)>3 else ''; num={'all':(5,6),'combine':(5,),'verify':(7,)}
if mode not in num or len(arg) not in num[mode]: fail('usage: check_upper_exact_par.py state.npz p q all m [residues.npz] | combine residues.npz | verify residues.npz m WHICH')
pq=(int(arg[1]),int(arg[2])); store=arg[4] if mode!='all' else arg[5] if len(arg)==6 else None; jobs=int(arg[4]) if mode=='all' else int(arg[5]) if mode=='verify' else 1
if not 1<=jobs<=256: fail('number of processes')
if mode=='all' and store and os.path.exists(store): fail('the residue file exists already; it is not read or replaced')
if not(1<=pq[1]<=1000 and abs(pq[0])<=pq[1]): fail('rotation angle')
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
if Ly<3: fail('rotations need Ly >= 3')
pairs2=[(x*Ly+y,x*Ly+y+1) for x in range(Lx) for y in(0,Ly-2)]+[(x*Ly+y,x*Ly+y+Ly) for x in range(Lx-1) for y in(0,Ly-1)]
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
# ---- proved upper bound of nu, close to nu.  Claim: the matrix of all <psi_k|psi_l> of the left part up to site i (k, l: bond indices) is <= diag(d) as a quadratic form.
# Step: M = sum_s A[s]^T diag(d) A[s], and for any weights w > 0  M <= diag(v), v_k = sum_l |M_kl| w_l/w_k  (2|x_k x_l| <= x_k^2 w_l/w_k + x_l^2 w_k/w_l).  M is computed in
# double precision; an element has an error <= g (M_kk M_ll)^(1/2), g = 2 n 2^-53, n = number of added products + 8 (Cauchy-Schwarz).  With w_k = M_kk^(1/2) this adds at most 2 g tr M to v_k.
def norm_bound():
  d={(0,0):np.ones(1)}; ex=0
  for A in AA:
    new={}
    for t in sorted({t for a in A for t in a}):
      M=0; n=8
      for s in range(4):
        k=(t[0]-chg[s][0],t[1]-chg[s][1])
        if t in A[s] and k in d: M=M+A[s][t].T@(d[k][:,None]*A[s][t]); n+=len(d[k])
      if np.ndim(M)==2: m=np.diag(M).copy(); w=np.sqrt(np.where(m>0,m,1.)); new[t]=(abs(M)@w/w+4*n*2.0**-53*m.sum())*(1+1e-9)
    e=max(int(np.frexp(v.max())[1]) for v in new.values()); d={t:np.maximum(np.ldexp(v,-e),2.0**-900) for t,v in new.items()}; ex+=e          # scaling by a power of two; larger d is allowed
  f=F(float(d[N//2,N//2][0]))*F(2)**ex; return -(-f.numerator//f.denominator)
hnorm=2*bonds+U*L; Bt=min(B,norm_bound()); V=hnorm*Bt; SPARE=2          # |H| <= hnorm.  The primes are at least so many that wrong residues for any SPARE primes are detected
P=1; todo=[]
for p in primes():
  todo.append(p); P*=p
  if P>=need and P>2*V*2**(22*SPARE): break
else: fail('not enough primes')
k=0
while k<len(todo) and P>2*V*math.prod(todo[:k+1]): k+=1
nval=2+len(pairs2)*len(four); tag=dict(arithmetic='residues of nu, h and the two-site matrices of check_upper_exact.py, version 1',state_sha256=hashlib.sha256(open(arg[0],'rb').read()).hexdigest(),rotation=list(pq),cluster=[Lx,Ly],electrons=N,integers=nval)
print(f'{Lx}x{Ly} open cluster, N_up = N_dn = {N//2}, U={U}: at most {dmax} products summed, largest entry {max(int(abs(X).max()) for A in AA for a in A for X in a.values())}, {nval} integers, {len(todo)} primes from {todo[0]} to {todo[-1]}')
print(f'2|H|B+1 has {need.bit_length()} bits, the product of the primes is larger by the factor {float(F(P,need)):.3g}; B\' has {Bt.bit_length()} bits; wrong residues for up to {k} primes are always detected',flush=True)
def compute(ps):                                        # residues of the primes ps, in this order, computed now
  if jobs==1: yield from ((p,contract(p)) for p in ps); return
  with ProcessPoolExecutor(jobs,mp_context=multiprocessing.get_context('fork')) as ex: yield from zip(ps,ex.map(contract,ps))
if mode=='all':
  table=[]
  for p,v in compute(todo): table.append(v); print(f'prime {len(table)} of {len(todo)}, t={time.time()-t0:.0f} s',file=sys.stderr,flush=True)
  if len(table)!=len(todo) or any(len(v)!=nval for v in table): fail('number of residues')
  if store:
    with zipfile.ZipFile(store,'x',zipfile.ZIP_LZMA) as w:
      for name,a in dict(tag=np.frombuffer(json.dumps(tag).encode(),np.uint8),primes=np.array(todo,np.int32),residues=np.array(table,np.int32)).items(): b=io.BytesIO(); np.save(b,a); w.writestr(name+'.npy',b.getvalue())
else:
  z=np.load(store,allow_pickle=False)
  if sorted(z.files)!=['primes','residues','tag']: fail('residue file: unexpected, missing or repeated arrays')
  a,b,c=z['tag'],z['primes'],z['residues']
  if a.dtype!=np.uint8 or a.ndim!=1 or b.dtype!=np.int32 or b.ndim!=1 or c.dtype!=np.int32 or c.ndim!=2: fail('residue file: array types or shapes')
  have=json.loads(a.tobytes().decode())
  if type(have) is not dict or have.keys()!=tag.keys(): fail('residue file: entries of the tag')
  for q in tag:
    if json.dumps(have[q])!=json.dumps(tag[q]): fail(f'residue file: made for another case, {q} differs')
  if b.tolist()!=todo: fail('residue file: a prime is missing, repeated or not in the list')
  if c.shape!=(len(todo),nval) or c.min()<0 or (c>=b[:,None]).any(): fail('residue file: number or range of the residues')
  table=c.tolist(); done=[]
if mode=='verify':
  if arg[6].startswith('random:'):
    m=int(arg[6][7:])
    if not 1<=m<=len(todo): fail('number of primes')
    which=random.SystemRandom().sample(todo,m); miss=math.comb(max(len(todo)-k-1,0),m)/math.comb(len(todo),m)
  else: which=[int(x) for x in arg[6].split(',')]; miss=None
  if len(set(which))!=len(which) or not set(which)<=set(todo): fail(f'primes must be different and in the list from {todo[0]} to {todo[-1]}')
  for p,v in compute(which):
    if v!=table[todo.index(p)]: fail(f'the stored residues of the prime {p} are wrong: {sum(x!=y for x,y in zip(v,table[todo.index(p)]))} of {nval} differ from the recomputed ones')
    done.append(p); print(f'prime {p}: all {nval} residues recomputed, equal to the stored ones, t={time.time()-t0:.0f} s',flush=True)
P=1; val=np.zeros(nval,object)
for p,v in zip(todo,table): val=val+P*((np.array(v,object)-val)*pow(P,-1,p)%p); P*=p
val=[int(x)-P if 2*x>P else int(x) for x in val]; nu,h=val[:2]
if nu==0: fail('the state is zero')
if not 0<nu<=Bt or abs(h)>hnorm*nu or any(abs(x)>nu for x in val[2:]): fail('the reconstructed integers violate 0 < nu <= B\', |h| <= |H| nu or |x| <= nu: wrong residues')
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
    if np.trace(D)!=nu: fail('a two-site matrix does not have the trace nu: wrong residues')
    rho[ij]=D
  c2,c3,c4=modes(2),modes(3),modes(4); V=U*(dbl(c2,0)+dbl(c2,1)); u2,ga,gb,g1,g2=gate(c2,0,1),gate(c3,1,2),gate(c3,0,1),gate(c4,0,2),gate(c4,1,3); assert (g1@g2==g2@g1).all()
  K4=-(hop(c4,0,1)+hop(c4,2,3)); W2=conj(V-hop(c2,0,1),u2)-V.astype(object)*den**2; Wa=conj(-hop(c3,0,1),ga)+hop(c3,0,1).astype(object)*den**2
  Wb=conj(-hop(c3,1,2),gb)+hop(c3,1,2).astype(object)*den**2; W4=conj(conj(K4,g1),g2)-K4.astype(object)*den**4
  for x in range(Lx):
    lo,up=rho[x*Ly,x*Ly+1],rho[x*Ly+Ly-2,x*Ly+Ly-1]; q=lambda D:D.reshape(4,4,4,4); bot=sum(q(lo)[:,s,:,s] for s in range(4)); top=sum(q(up)[s,:,s,:] for s in range(4))
    dE+=bil(top,bot,W2,den**2)+bil(up,bot,Wa,den**2)+bil(top,lo,Wb,den**2)
    if x<Lx-1: dE+=bil(rho[x*Ly+Ly-1,x*Ly+2*Ly-1],rho[x*Ly,x*Ly+Ly],W4,den**4)
k2=0
while k2<len(todo) and P>2*hnorm*nu*math.prod(todo[:k2+1]): k2+=1
up=lambda e:F(-((-e*10**9).__floor__()),10**9)            # rounded up to 9 decimals
e0=F(h,nu*L); e=e0+dE/L; E0,Eb=up(e0),up(e); n=F(N,L)
if E0<e0 or Eb<e: fail('rounding')
print(f'<psi|psi> has {nu.bit_length()} bits; energy per site without rotations {float(e0)!r}, with tan(phi/2) = {pq[0]}/{pq[1]} {float(e)!r}; t={time.time()-t0:.0f} s')
print(f'if the residues of <psi|psi> are right, wrong residues of the other integers are detected for up to {k2} primes')
out=dict(n=str(n),U=U,cluster=[Lx,Ly],electrons=N,rotation=list(pq),primes=len(todo),norm=str(nu),energy=str(h))
if mode=='all':
  print(f'all {len(todo)} primes computed in this run, no stored residue used'); print(f'ACCEPTED: e({n}) <= {float(E0):.9f} without rotations'); print(f'ACCEPTED: e({n}) <= {float(Eb):.9f}')
  print(json.dumps(dict(valid=True,e_upper=str(Eb),e_upper_float=float(Eb),e_upper_plain=str(E0),e_upper_plain_float=float(E0),**out))); sys.exit(0)
if mode=='verify':
  print(f'RECOMPUTED IN THIS RUN: {len(done)} of {len(todo)} primes, equal to the stored residues; {len(todo)-len(done)} primes not recomputed')
  if miss is not None: print(f'a file that gives a wrong number and passes the tests is wrong for at least {k+1} primes; a random selection of {len(done)} finds it with probability >= {1-miss:.4f}')
  print(f'STORED RESIDUES, {len(done)} OF {len(todo)} PRIMES RECOMPUTED BY THIS RUN: they give {float(E0):.9f} without rotations and {float(Eb):.9f} with rotations for the upper bound of e({n}); not certified by this run')
else: print(f'COMBINED FROM STORED RESIDUES, NOT RECOMPUTED BY THIS RUN: they give {float(E0):.9f} without rotations and {float(Eb):.9f} with rotations for the upper bound of e({n}); not certified by this run')
print(json.dumps(dict(valid=False,certified_by_this_run=False,primes_recomputed=len(done),from_stored_residues=str(Eb),from_stored_residues_float=float(Eb),from_stored_residues_plain=str(E0),**out))); sys.exit(3)
