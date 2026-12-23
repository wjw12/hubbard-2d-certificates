from sos import *
import json
def certificate(P,B,r,mo,out,lamF,mu,U=8,drop=1e-9,bits=30):
  """write the integer certificate; lamF rational string: multiplier of F; mu rational string (or None when no charged multiplier is used)"""
  X=r['X']; S=2.0**bits; secs={}; blocks=[]; arrs={}; off=0
  for (nm,ir,reps,kind,q0),(_,_,m,_,_,s) in zip(P['blocks'],B['blocks']):
    ii,jj=np.triu_indices(m); v=X[off:off+len(ii)]/np.where(ii==jj,1.,np.sqrt(2.)); off+=len(ii); M=np.zeros((m,m)); M[ii,jj]=v; M[jj,ii]=v
    if kind: M*=2.                                        # the solver's matrix is w(O_i^+[K,O_j])+w([K,O_i]^+O_j)
    e,Q=np.linalg.eigh(M); k=e>drop*max(1e-3,e.max()); R=(Q[:,k]*np.sqrt(e[k])).T*s
    if k.sum()==0: continue
    if k.sum()>m*.6: R=np.linalg.qr(R,mode='r')
    Ri=np.rint(R*S).astype(np.int64); assert abs(Ri).max()<2**31
    ol=secs.setdefault(nm,[]); idx=[]
    for p in reps: ol.append([[int(c),[list(map(int,o)) for o in mm]] for c,mm in p]); idx.append(len(ol)-1)
    # character for the charge of the first operator of the block
    m0=((opch(reps[0])-q0)//2)&1; H=[[g,int(c*(B1[g] if m0 else 1))] for g,c in IR[ir]]
    arrs[f'R{len(blocks)}']=Ri.astype(np.int32); blocks.append(dict(kind=kind,sector=nm,irrep=ir,H=H,ops=idx))
  L=[[[list(map(int,o)) for o in m],int(round(l*2**30))] for m,l in zip(mo,r['lam']) if round(l*2**30)]
  J=lambda o:np.frombuffer(json.dumps(o,separators=(',',':')).encode(),np.uint8)
  np.savez_compressed(out,meta=J(dict(U=U,mu=str(mu),lam=str(lamF),blocks=blocks,table=22)),ops=J(secs),lam=J(L),**arrs); print('certificate',out,os.path.getsize(out),'bytes',flush=True)
def solve(kw,mu,lamF,out,K={},n=7/8,it=700,polish=((3.,100),(3.,100),(3.,200)),charged=True,extra=None,verbose=0,**sk):
  """extra: multiplier nu added to the objective as -nu n when the density is free"""
  from fractions import Fraction as Fr
  P=make(family(**kw),'c',K,verbose=False); m_=float(Fr(mu)); B=assemble(P,n=n,mu=(m_,m_)); Bm,Bb,mo=relations(P,B,mu=float(Fr(mu)) if charged else None); S=Solver(B,Bm,Bb,**sk)
  c,c0=expand(P,B['Ex'],B['const'],energy(lam=float(Fr(lamF)),mu=0. if extra is None else extra)); r=S.run(c,c0,iters=it,polish=polish,verbose=verbose); certificate(P,B,r,mo,out,lamF,mu if charged else 0); print(f"{out} mu {mu} lamF {lamF} lb {r['lb']:.6f} dual {r['dual']:.6f} t {r['t']:.0f}",flush=True); return r
