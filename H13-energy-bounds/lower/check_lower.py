#!/usr/bin/env python3
"""Exact check of a cluster lower bound on e(n), the ground-state energy per site of the infinite square-lattice Hubbard
model H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id at density n.   usage: check_lower.py cert.json

The certificate lists dyadic weights of an open Lx x Ly cluster operator
   h = -sum_b w_b K_b + sum_i (u_i U n_iu n_id - mu_i n_i) + sum_b v_b n_i n_j ,   K_b = sum_s (c+_is c_js + h.c.)
and a dyadic number Lam.  The program checks with integers only that
 (1) the horizontal and vertical bond weights add up to 2, sum u_i = 1, sum v_b = 0;
 (2) h - Lam >= 0 for every particle number N = 0..2 Lx Ly, in the sector with the smallest |Sz| (enough because of SU(2)).
Then e(n) >= Lam + n * sum_i mu_i  (proof.md).

(2): each N sector is split by the two reflections of the cluster.  The reflections are built as signed permutations S and the
program checks S^2 = 1 and S h = h S exactly.  P has the unnormalised symmetric combinations as columns (entries 0, +1, -1), and
C = P^T (h - Lam) P is an integer matrix times 2^-20.  A floating-point Cholesky factor of C - delta P^T P is rounded to a matrix
R of multiples of 2^-s; from there on everything is exact: the entries of 2^2s R^T R are sums of integers whose partial sums are
below 2^53 in magnitude (Cauchy-Schwarz with the checked column norms), so that double precision performs them without any
rounding, in any order.  Finally E = C - R^T R must be diagonally dominant with nonnegative diagonal, which gives
C = R^T R + E >= 0.  The Cholesky routine itself is not trusted.
"""
import sys,re,json,itertools,time
from fractions import Fraction as F
import numpy as np, scipy.sparse as sp, scipy.linalg as sl
Q=1<<20
def fail(msg): print('REJECTED:',ascii(str(msg))[1:-1]); sys.exit(1)      # one line: text from the file cannot imitate a verdict
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {ascii(str(v)[:100])})')
sys.excepthook=malformed                                              # any exception ends the program with exit code 1
def integer(x,lo,hi,what):
  if type(x) is not int or not lo<=x<=hi: fail(f'{what} must be an integer in [{lo}, {hi}], got {str(x)[:40]}')
  return x
def constant(x): fail(f'{x} in the file')
c=json.load(open(sys.argv[1]),parse_constant=constant)
if type(c) is not dict or set(c)-{'s'}!={'Lx','Ly','U','n','denominator','w','u','mu','v','Lam','delta'}: fail('unexpected or missing entries')
Lx,Ly=integer(c['Lx'],1,4,'Lx'),integer(c['Ly'],1,4,'Ly'); L=Lx*Ly; U=integer(c['U'],0,64,'U'); integer(c['denominator'],Q,Q,'denominator')
if type(c['n']) is not str or not re.fullmatch(r'[0-9]{1,3}/[0-9]{1,3}',c['n']) or not 0<F(c['n'])<2: fail('density')
n=F(c['n']); W=2**32                                                  # |weights| <= 2^32 : every entry of h and of P^T h P stays below 2^55
for k in('w','v'):
  if type(c[k]) is not list or any(type(b) is not list or len(b)!=3 for b in c[k]): fail('bond list')
  for i,j,x in c[k]: integer(i,0,L-1,'site'); integer(j,0,L-1,'site'); integer(x,-W,W,'weight')
for k in('u','mu'):
  if type(c[k]) is not list or len(c[k])!=L: fail('index sets')
  for x in c[k]: integer(x,-W,W,'weight')
integer(c['Lam'],-W,W,'Lam'); integer(c.get('s',23),10,26,'s')
if type(c['delta']) not in(int,float) or not 0<=c['delta']<1: fail('delta')
site=lambda x,y:x*Ly+y
hb=[(site(x,y),site(x+1,y)) for x in range(Lx-1) for y in range(Ly)]; vb=[(site(x,y),site(x,y+1)) for x in range(Lx) for y in range(Ly-1)]
bonds=hb+vb; w={tuple(b[:2]):b[2] for b in c['w']}; v={tuple(b[:2]):b[2] for b in c['v']}; u=c['u']; mu=c['mu']; Lam=c['Lam']
if sorted(w)!=sorted(bonds) or sorted(v)!=sorted(bonds) or len(c['w'])!=len(bonds) or len(c['v'])!=len(bonds): fail('index sets')
if sum(w.values())!=2*Q: fail('bond weights do not sum to 2')
if sum(u)!=Q: fail('U weights do not sum to 1')
if sum(v.values())!=0: fail('density-density weights do not cancel')
print('weights: sums exact; mu =',F(sum(mu),Q),' Lam =',F(Lam,Q))
def configs(k):
  st=[sum(1<<i for i in t) for t in itertools.combinations(range(L),k)]; return st,{a:i for i,a in enumerate(st)}
def single(k):
  """one spin species, k electrons: hopping matrix sum_b w_b K_b, occupations, reflections (integers)"""
  st,ix=configs(k); d=len(st); R,C,V=[],[],[]
  for col,a in enumerate(st):
    for (i,j) in bonds:
      for p,q in((i,j),(j,i)):                       # c+_p c_q |a>, |a> = prod_{increasing i} c+_i |0>
        if a>>q&1 and not a>>p&1:
          b=a^(1<<q); s=bin(a&((1<<q)-1)).count('1')+bin(b&((1<<p)-1)).count('1'); R.append(ix[b|1<<p]);C.append(col);V.append((-1)**s*w[(i,j)])
  T=sp.csr_matrix((np.array(V,dtype=np.int64),(R,C)),shape=(d,d),dtype=np.int64); occ=np.array([[a>>i&1 for i in range(L)] for a in st],dtype=np.int64).reshape(d,L)
  refl=[]
  for f in(lambda x,y:site(Lx-1-x,y),lambda x,y:site(x,Ly-1-y)):
    r=[];sg=[]
    for a in st:
      im=[f(*divmod(i,Ly)) for i in range(L) if a>>i&1]; inv=sum(im[p]>im[q] for p in range(len(im)) for q in range(p+1,len(im)))
      r.append(ix[sum(1<<i for i in im)]); sg.append((-1)**inv)
    refl.append(sp.csr_matrix((np.array(sg,dtype=np.int64),(r,range(d))),shape=(d,d)))
  return T,occ,refl
def dominated(C,D,delta,s):
  """prove that the integer matrix C (units 1/Q) is >= 0;  D = diagonal of P^T P"""
  m=C.shape[0]; A=C.toarray().astype(np.float64)/Q; A[np.arange(m),np.arange(m)]-=delta*D
  try: R=sl.cholesky(A,lower=False,overwrite_a=True,check_finite=False)
  except sl.LinAlgError: return None
  R=np.rint(np.triu(R)*2.0**s); nrm=np.einsum('ij,ij->j',R,R)
  if not nrm.max()*(1+1e-9)<2.0**53 or int(abs(C).max())*2**(2*s-20)>=2**52: fail('integer range')       # a NaN in R fails here
  off=np.zeros(m); dia=np.zeros(m); Cc=C.tocsc(); scale=2.0**(2*s-20); B=1024
  for a in range(0,m,B):
    J=slice(a,min(m,a+B)); G=R[:J.stop,:J.stop].T@R[:J.stop,J]                       # exact: rows 0..J.stop
    E=Cc[:J.stop,J].toarray().astype(np.float64)*scale-G; k=np.arange(J.start,J.stop); dia[J]=E[k,k-J.start]; E[k,k-J.start]=0
    X=np.abs(E)                                                                      # integers; sums stay below 2^53 (checked)
    if not X.max(initial=0)*m<2.0**52: fail('integer range')
    off[J]+=X.sum(0); off[:J.start]+=X[:J.start].sum(1)
  return (dia-off).min()/2.0**(2*s)
s0=c.get('s',23); delta=c['delta']; worst=9; t0=time.time(); spc={}
for N in range(2*L+1):
  nu,nd=(N+1)//2,N//2
  for k in(nu,nd):
    if k not in spc: spc[k]=single(k)
  (Tu,ou,Ru),(Td,od,Rd)=spc[nu],spc[nd]; du,dd=len(ou),len(od); D=du*dd
  dg=np.zeros((du,dd),dtype=np.int64)
  for i in range(L): dg+=u[i]*U*np.outer(ou[:,i],od[:,i])-mu[i]*(ou[:,i][:,None]+od[:,i][None,:])
  for (i,j),x in v.items(): dg+=x*(ou[:,i][:,None]+od[:,i][None,:])*(ou[:,j][:,None]+od[:,j][None,:])
  H=(sp.diags(dg.ravel()-Lam,dtype=np.int64)-sp.kron(Tu,sp.identity(dd,dtype=np.int64))-sp.kron(sp.identity(du,dtype=np.int64),Td)).tocsr().astype(np.int64)
  if (H!=H.T).nnz: fail('h not symmetric')
  S=[sp.kron(a,b).tocsr().astype(np.int64) for a,b in zip(Ru,Rd)]; I=sp.identity(D,dtype=np.int64,format='csr')
  for a in S:
    if (a@a!=I).nnz or (a.T!=a).nnz or (a@H!=H@a).nnz: fail('reflection is not a symmetry')
  if (S[0]@S[1]!=S[1]@S[0]).nnz: fail('reflections do not commute')
  res=[];tot=0
  for e0 in(1,-1):
    for e1 in(1,-1):
      P=((I+e0*S[0])@(I+e1*S[1])).tocsc(); P.eliminate_zeros()                         # 4 x projector; columns e_i symmetrised
      first=np.full(D,-1); nz=np.diff(P.indptr)>0; lead=np.array([P.indices[P.indptr[i]:P.indptr[i+1]].min() if nz[i] else -1 for i in range(D)])
      P=P[:,np.nonzero(lead==np.arange(D))[0]]; r=P.shape[1]; tot+=r
      if r==0: continue
      g=abs(P).max(axis=0).toarray().ravel(); P=(P@sp.diags(1/g)).tocsc(); P.data=np.rint(P.data); P=P.astype(np.int64)
      G=(P.T@P).tocsr(); Dg=G.diagonal(); 
      if (G!=sp.diags(Dg,dtype=np.int64)).nnz or Dg.min()<1: fail('columns of P not orthogonal')
      for a,e in zip(S,(e0,e1)):
        if (a@P!=e*P).nnz: fail('P not symmetric')
      C=(P.T@H@P).tocsr(); x=dominated(C,Dg.astype(float),delta,s0)
      if x is None or not x>=0: fail(f'N={N} parity {e0,e1}: h - Lam not certified ({x})')
      res.append(x)
  if tot!=D: fail('symmetry sectors do not span the space')          # orthogonal nonzero columns, D of them
  worst=min(worst,*res); print(f'N={N:2d} (up,down)=({nu},{nd}) dim {D}: h - Lam >= 0 proved, smallest diagonal excess {min(res):.2e}  t={time.time()-t0:.0f}s',flush=True)
b=F(Lam,Q)+n*F(sum(mu),Q)
print(f'ACCEPTED: e({n}) >= {b} = {float(b):.8f} at U={U}  (cluster {Lx}x{Ly})'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_lower=str(b),e_lower_float=float(b))))
