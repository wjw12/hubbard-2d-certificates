# independent check of check_upper.py on a small cluster: expand the stored MPS to a Fock-space vector and use Jordan-Wigner matrices
import os,sys,subprocess,json,numpy as np,scipy.sparse as sp
from sympy.physics.quantum.cg import CG
from sympy import Rational as Q
f=sys.argv[1]; z=np.load(f); Lx,Ly,N=int(z['Lx']),int(z['Ly']),int(z['N']); L=Lx*Ly
body=z['body'].astype(np.int64); body[body==-128]=z['big']; ex=z['exps'].astype(int); p=q=0
vec={(0,0):{(0,):np.ones((1,1))}}                                  # {(n,2j): {(2m,): array[config,bond]}}
vec={(0,0,0):np.ones((1,1))}                                       # (n,2j,2m) -> array (4^i configs, bond)
rec=[r for r in z['rec'].astype(int).tolist()]; k=0; cgc={}
def cg(*a):
  if a not in cgc: cgc[a]=float(CG(Q(a[0],2),Q(a[1],2),Q(a[2],2),Q(a[3],2),Q(a[4],2),Q(a[5],2)).doit())
  return cgc[a]
for i in range(L):
  new={}
  while k<len(rec) and rec[k][0]==i:
    _,nl,jl,ns,js,nr,jr,a,b=rec[k]; k+=1; M=body[p:p+a*b].reshape(a,b)*2.0**ex[q:q+b]; p+=a*b;q+=b
    for ml in range(-jl,jl+1,2):
      if (nl,jl,ml) not in vec: continue
      v=vec[nl,jl,ml]
      for ms in range(-js,js+1,2):
        c=cg(jl,ml,js,ms,jr,ml+ms) if abs(ml+ms)<=jr else 0.
        if c==0: continue
        loc={(0,0):0,(1,1):1,(1,-1):2,(2,0):3}[ns,ms]; w=v@M*c; t=new.setdefault((nr,jr,ml+ms),np.zeros((4**(i+1),b))); t[np.arange(len(v))*4+loc]+=w
  vec=new
(v,)=vec.values(); psi=v[:,0]
au=np.array([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]],float); ad=np.array([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]],float); Pp=np.diag([1.,-1,-1,1]); I4=np.eye(4)
def full(op,i):
  o=sp.identity(1)
  for j in range(L): o=sp.kron(o,Pp if j<i else op if j==i else I4,format='csr')
  return o
c=[[full(a,i) for a in(au,ad)] for i in range(L)]; H=sp.csr_matrix((4**L,4**L))
for s in(0,1): assert abs((c[0][s]@c[1][1]+c[1][1]@c[0][s])).max()==0 and abs(c[2][s].T@c[2][s]+c[2][s]@c[2][s].T-sp.identity(4**L)).max()==0
for x in range(Lx):
  for y in range(Ly):
    i=x*Ly+y; H=H+8*(c[i][0].T@c[i][0]@c[i][1].T@c[i][1])
    for X,Y in((x+1,y),(x,y+1)):
      if X<Lx and Y<Ly:
        for s in(0,1): h=c[i][s].T@c[X*Ly+Y][s]; H=H-h-h.T
E=psi@(H@psi)/(psi@psi); r=subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/check_upper.py',f],capture_output=True,text=True).stdout.strip().split('\n'); j=json.loads(r[-1])
print('independent energy per site',E/L,' checker',j['e_upper_float'],' difference',j['e_upper_float']-E/L); assert -1e-12<j['e_upper_float']-E/L<2e-9
