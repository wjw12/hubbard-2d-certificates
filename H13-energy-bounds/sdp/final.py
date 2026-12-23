# final.py name spec iters tmax [warmstart.npz]  : solve, then write the integer certificate
from t5 import *
import json
def certificate(P,bl,Bm,r,out,U=8,n='7/8',drop=1e-9):
  X,off=r['X'],r['off']; secs={}; blocks=[]; arrs={}; S=2.0**30
  for a,((nm,ir,reps),(_,_,m,_,_,s)) in enumerate(zip(P['blocks'],bl)):
    ii,jj=np.triu_indices(m); v=X[off[a]:off[a+1]]/np.where(ii==jj,1.,np.sqrt(2.)); M=np.zeros((m,m)); M[ii,jj]=v; M[jj,ii]=v
    e,Q=np.linalg.eigh(M); k=e>drop*max(1e-3,e.max()); R=(Q[:,k]*np.sqrt(e[k])).T*s; 
    if k.sum()==0: continue
    if k.sum()>m*.6: R=np.linalg.qr(R,mode='r')
    Ri=np.rint(R*S).astype(np.int64); assert abs(Ri).max()<2**31
    ol=secs.setdefault(nm,[]); idx=[]
    for p in reps: ol.append([[int(c),[list(o) for o in mm]] for c,mm in p if len(set(mm))==len(mm)]); idx.append(len(ol)-1)
    arrs[f'R{len(blocks)}']=Ri.astype(np.int32); blocks.append(dict(sector=nm,irrep=ir,H=IR[ir],ops=idx))
  A=np.concatenate([[0]]); 
  lam=[[[list(o) for o in m],int(round(l*S))] for m,l in zip(P['relmon'],r['lam']) if round(l*S)]
  np.savez_compressed(out,meta=np.frombuffer(json.dumps(dict(U=U,n=n,blocks=blocks,table=23)).encode(),np.uint8),ops=np.frombuffer(json.dumps(secs).encode(),np.uint8),lam=np.frombuffer(json.dumps(lam).encode(),np.uint8),**arrs)
  print('certificate',out,os.path.getsize(out),'bytes',flush=True)
if __name__=='__main__':
  name=sys.argv[1]; P=make(comp(eval(sys.argv[2])),name,verbose=False); bl,c,c0,var=assemble(P); rel=relations(P,4); Bm,Bb=assembleB(P,rel,var)
  assert Bm.shape[0]==len(P['relmon'])
  w=np.load(sys.argv[5]) if len(sys.argv)>5 else None
  import gc; gc.collect(); G=os.environ.get('GPU','0')=='1'; kw=dict(B=Bm,Bb=Bb,gpu=G,relax=1.8); r=None
  if int(sys.argv[3]): r=admm(bl,c,c0,iters=int(sys.argv[3]),verbose=100,tmax=float(sys.argv[4]),**kw,**({} if w is None else dict(X=w['X'],z=w['z'],S='z',sig=float(w['sig']) if 'sig' in w else 3.4))); np.savez(name+'_X.npz',X=r['X'],z=r['z'],off=r['off'],sig=r['sig']); w=r
  for q,it in((3.,100),(3.,100),(3.,200)): w=dict(w); w['sig']=float(w.get('sig',3.4))/q; r=admm(bl,c,c0,iters=it,verbose=100,adapt=10**9,X=w['X'],z=w['z'],S='z',sig=w['sig'],**kw); w=r
  certificate(P,bl,Bm,r,name+'_cert.npz')
