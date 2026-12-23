# weights by symmetry class (search output, floats) -> dyadic certificate.  make_cert.py Lx Ly weights.npy e_target out.json
import sys,json,numpy as np
from fractions import Fraction as F
Lx,Ly=int(sys.argv[1]),int(sys.argv[2]); x=np.load(sys.argv[3]); target=F(sys.argv[4]); L=Lx*Ly; Q=1<<20; n=F(7,8)
site=lambda a,b:a*Ly+b
bonds=[(site(a,b),site(a+1,b)) for a in range(Lx-1) for b in range(Ly)]+[(site(a,b),site(a,b+1)) for a in range(Lx) for b in range(Ly-1)]
f=[lambda a,b:(a,b),lambda a,b:(Lx-1-a,b),lambda a,b:(a,Ly-1-b),lambda a,b:(Lx-1-a,Ly-1-b)]
if Lx==Ly: f+=[(lambda h:(lambda a,b:h(b,a)))(h) for h in list(f)]
perm=[[site(*h(*divmod(i,Ly))) for i in range(L)] for h in f]
def classes(items,act):
  c=-np.ones(len(items),int); k=0; ix={it:i for i,it in enumerate(items)}
  for i,it in enumerate(items):
    if c[i]<0:
      for p in perm: c[ix[act(p,it)]]=k
      k+=1
  return c,k
cb,nb=classes(bonds,lambda p,b:tuple(sorted((p[b[0]],p[b[1]])))); cs,ns=classes(list(range(L)),lambda p,i:p[i])
W,Us,Mu,Vb=np.split(x,[nb,nb+ns,nb+2*ns])
def rnd(z,c,tot):
  m=np.bincount(c); r=[int(round(a*Q)) for a in z]; per=[r[i] for i in c]; d=tot-sum(per)   # put the remainder on single members of a class
  i=0
  while d: per[i%len(per)]+=1 if d>0 else -1; d+=-1 if d>0 else 1; i+=1
  return per
w=rnd(W,cb,2*Q); u=rnd(Us,cs,Q); v=rnd(Vb,cb,0); mu=[int(round(Mu[i]*Q)) for i in cs]
# keep reflection symmetry: remainder must be symmetric
def sym(per,c,tot):
  k=max(c)+1; m=[int((c==j).sum()) for j in range(k)]; r=[per[int(np.nonzero(c==j)[0][-1])] for j in range(k)]
  import itertools
  best=None
  for dlt in itertools.product(range(-8,9),repeat=min(k,3)):
    s=sum(m[j]*(r[j]+(dlt[j] if j<len(dlt) else 0)) for j in range(k))
    if s==tot and (best is None or sum(map(abs,dlt))<best[0]): best=(sum(map(abs,dlt)),dlt)
  if best is None: raise SystemExit('no symmetric rounding')
  return [int(r[i]+(best[1][i] if i<len(best[1]) else 0)) for i in c]
w=sym(w,cb,2*Q); u=sym(u,cs,Q); v=sym(v,cb,0)
Lam=int((target-n*F(sum(mu),Q))*Q//1)
json.dump(dict(Lx=Lx,Ly=Ly,U=8,n='7/8',denominator=Q,w=[[*b,a] for b,a in zip(bonds,w)],v=[[*b,a] for b,a in zip(bonds,v)],u=u,mu=mu,Lam=Lam,delta=float(sys.argv[6]) if len(sys.argv)>6 else 2**-12,s=23),open(sys.argv[5],'w'))
print('e bound claimed',float(F(Lam,Q)+n*F(sum(mu),Q)))
