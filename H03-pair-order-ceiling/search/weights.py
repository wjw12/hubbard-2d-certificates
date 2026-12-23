# weight of each operator in the dual solution, to prune the set
from fam import *
import pickle
def cls(p):
  m=max(canonp(p),key=len); s=[o[2:] for o in m]; n=len(m); return (n,charge(m),spread(s) if s else 0,max([n1(x) for x in s]+[0]))
name,kw,K,lam,it=eval(sys.argv[1]); P,B,S,r,mo=one_(name,kw,K,1.6,lam,it,ret=True)
z=r['z']; off=0; tot={}; rec=[]
for (nm,ir,reps,kind,q0),(_,_,m,Fz,F0,s) in zip(P['blocks'],B['blocks']):
  ii,jj=np.triu_indices(m); v=r['X'][off:off+len(ii)]/np.where(ii==jj,1.,np.sqrt(2.)); off+=len(ii); X=np.zeros((m,m)); X[ii,jj]=v;X[jj,ii]=v; M=(F0+Fz@z).reshape(m,m); w=np.diag(X)*np.diag(M)
  for p,a in zip(reps,w): k=(nm,kind)+cls(p); t=tot.setdefault(k,[0,0.,0.]); t[0]+=1; t[1]+=a; t[2]=max(t[2],a); rec.append((nm,ir,kind,p,a))
pickle.dump(rec,open(f'{name}.pkl','wb'))
for k,t in sorted(tot.items()): print(k,t[0],f'sum {t[1]:.4f} max {t[2]:.5f}')
a=np.sort([x[4] for x in rec])[::-1]; print('ops',len(a),'needed for 90% 99% 99.9% 99.99% of the weight',[int(np.searchsorted(np.cumsum(a)/a.sum(),q)) for q in(.9,.99,.999,.9999)])
