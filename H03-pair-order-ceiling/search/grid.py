# certificates at the grid points of mu ("ends") and for the intervals ("middles").   resumable
from export import *
from fractions import Fraction as Fr
class Grid:
  def __init__(s,prefix,kw,lamF,nu=None,K={},U=8,keep=None,**sk):
    s.pre,s.lamF,s.nu,s.U,s.K,s.sk=prefix,lamF,nu,U,K,sk; s.P=make(family(**kw),os.path.basename(prefix),K,U=U,verbose=True,keep=keep); s.n=7/8 if nu is None else None; s.S0=None
    s.B0=assemble(s.P,n=s.n,mu=(0.,0.)); s.B1=assemble(s.P,n=s.n,mu=(1.,1.)) if K else s.B0; s.nk=[b[3] for b in s.P['blocks']]; s.P['tr']=s.P['full']=None
    s.R0=relations(s.P,s.B0,mu=0.); s.R1=relations(s.P,s.B0,mu=1.); assert s.R0[2]==s.R1[2]; s.P['com']={}; s.P['cache']={}; s.peel(); s.lam=float(Fr(lamF)); s.nuf=lambda mu:0. if s.nu is None else float(Fr(s.nu(mu) if callable(s.nu) else s.nu)); s.warm=None
  def peel(s):
    """drop relations that contain a moment which occurs in no block and in no other relation: their multiplier is zero"""
    H,h,mo=s.R0; N,n1_,_=s.R1; pat=(abs(H)+abs(N)).tocsr(); pat.data=(pat.data>1e-9)*1.; used=np.zeros(pat.shape[1],bool)
    for b in s.B0['blocks']: used|=np.asarray(abs(b[3]).sum(0)).ravel()>1e-7
    keep=np.ones(len(mo),bool)
    while True:
      cnt=np.asarray(pat[keep].sum(0)).ravel(); bad=(~used)&(cnt==1); w=np.asarray(pat@bad.astype(float)).ravel()>0; w&=keep
      if not w.any(): break
      keep&=~w
    i=np.flatnonzero(keep); s.R0=(H[i],h[i],[mo[k] for k in i]); s.R1=(N[i],n1_[i],s.R0[2]); cnt=np.asarray(pat[keep].sum(0)).ravel(); print('relations',len(mo),'after peeling',len(i),'free moments left in them',int(((cnt>0)&~used).sum()),flush=True)
  def at(s,m):
    B=dict(s.B0); B['blocks']=[]
    for b0,b1,k in zip(s.B0['blocks'],s.B1['blocks'],s.nk):
      if not k: B['blocks'].append(b0); continue
      # the diagonal scaling differs between the two assemblies; undo it
      sc=np.outer(b0[5],b0[5]).ravel()/np.outer(b1[5],b1[5]).ravel(); Fz=b0[3]+m*(sp.diags(sc)@b1[3]-b0[3]); F0=b0[4]+m*(sc*b1[4]-b0[4]); B['blocks'].append([*b0[:3],Fz.tocsr(),F0,b0[5]])
    return B,s.R0[0]+m*(s.R1[0]-s.R0[0]),s.R0[1]+m*(s.R1[1]-s.R0[1])
  def obj(s,mu): return expand(s.P,s.B0['Ex'],s.B0['const'],energy(U=s.U,lam=s.lam,mu=s.nuf(mu)))
  def rep(s,out,r,mu,t0):
    lb=r['lb']+.875*(s.nuf(mu) if isinstance(mu,str) else mu[0])
    print(f"RES {out} c(7/8) {lb:.6f} dual cost {r['dual']-r['lb']:.1e} A {(-.685484-lb)/s.lam*8**.5:.4f} {(-.699353-lb)/s.lam*8**.5:.4f} pr {r['pr']:.1e} t {time.time()-t0:.0f}",flush=True)
  def end(s,mu,it=700,first=None,**kw):
    out=f'{s.pre}_{mu}.npz'; sol=f'{s.pre}_{mu}.sol.npz'
    if os.path.exists(sol): s.warm=s.load(sol)[:3]; return
    import gc,ctypes; gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0); t0=time.time(); B,Bm,Bb=s.at(float(Fr(mu))); S=Solver(B,Bm,Bb,**s.sk); S.st=s.warm; c,c0=s.obj(mu); r=S.run(c,c0,iters=it if s.warm is not None or first is None else first,verbose=0,**kw); s.warm=S.st
    certificate(s.P,B,r,s.R0[2],out,s.lamF,mu,U=s.U); np.savez(sol,X=S.st[0],z=S.st[1],sig=S.st[2],Xf=r['X'],lam=r['lam']); s.rep(out,r,mu,t0)
  def load(s,sol): a=np.load(sol); return a['X'],a['z'],float(a['sig']),a['Xf'],a['lam']
  def middle(s,m1,m2,it=500,**kw):
    out=f'{s.pre}_{m1}_{m2}.npz'
    if os.path.exists(out): return
    t0=time.time(); a,b=[s.load(f'{s.pre}_{m}.sol.npz') for m in(m1,m2)]; f1,f2=float(Fr(m1)),float(Fr(m2)); c1,k1=s.obj(m1); c2,k2=s.obj(m2); c=(c1+c2)/2; c0=(k1+k2)/2
    H,h=s.R0[:2]; N=s.R0[0]-s.R1[0]; nn=s.R0[1]-s.R1[1]             # row(mu) = H - mu N, right side h - mu nn
    for l,f in((a[4],f2),(b[4],f1)): c=c-.5*((H-f*N).T@l); c0+=.5*((h-f*nn)@l)
    if any(s.nk):                                                # ground-state blocks: X.(part0 - mu part1) with the other end's mu
      off=0; o=[]
      for bl,k in zip(s.B0['blocks'],s.nk): o.append(off); off+=bl[2]*(bl[2]+1)//2
      for X,f in((a[3],f2),(b[3],f1)):
        B=s.at(f)[0]
        for bl,k,i in zip(B['blocks'],s.nk,o):
          if k: m=bl[2]; ii,jj=np.triu_indices(m); q=ii*m+jj; w=np.where(ii==jj,1.,np.sqrt(2.)); x=X[i:i+len(ii)]*w; c=c-.5*(bl[3][q].T@x); c0-=.5*(bl[4][q]@x)
    if s.S0 is None:
      s.Pm=dict(s.P); s.Pm['blocks']=[b for b,k in zip(s.P['blocks'],s.nk) if not k]; s.Bmid=dict(s.B0); s.Bmid['blocks']=[b for b,k in zip(s.B0['blocks'],s.nk) if not k]
      ne=[i for i,m in enumerate(s.R0[2]) if charge(m)==0]; s.mn=[s.R0[2][i] for i in ne]; s.S0=Solver(s.Bmid,s.R0[0][ne],s.R0[1][ne],**s.sk)
    n0=len(s.S0.b0); assert not any(s.nk) or s.nk==sorted(s.nk); s.S0.st=((a[0][:n0]+b[0][:n0])/2,(a[1]+b[1])/2,(a[2]*b[2])**.5)
    r=s.S0.run(c,c0,iters=it,verbose=0,**kw); certificate(s.Pm,s.Bmid,r,s.mn,out,s.lamF,m1,U=s.U); s.rep(out,r,((s.nuf(m1)+s.nuf(m2))/2,),t0)
def inputs(fams,grid,eup,out,elo='-0.85250429',U=8):
  json.dump(dict(U=U,e_upper=eup,e_lower=elo,families=[dict(ends=[f'{p}_{m}.npz' for m in grid],middles=[f'{p}_{a}_{b}.npz' for a,b in zip(grid,grid[1:])]) for p in fams]),open(out,'w'),indent=1)
PLAIN=[["7/8","-0.685484795"],["1","-0.461356589"],["15/16","-0.572434678"],["13/16","-0.772584692"],["3/4","-0.858592312"],["1/2","-0.962545650"]]
ROT=[["7/8","-0.699353774"],["1","-0.480266022"],["15/16","-0.588554295"],["13/16","-0.784791268"],["3/4","-0.868774470"],["1/2","-0.966147961"]]
def okey(ir,p):
  """name of the orbit of an operator under the group of the irrep, up to sign"""
  b=None
  for g,_ in IR[ir]:
    d=canonp(actp(g,p)); k=min(tuple(sorted((m,v*s) for m,v in d.items())) for s in(1,-1)); b=k if b is None or k<b else b
  return b
def pruned(spec):
  """keep operators whose weight in a dual solution matters: predicate for make().  spec: [(sdp/NAME.pkl of weights.py, minimal weight), ...]"""
  import pickle
  ok=set()
  for f,a0 in spec:
    rec=pickle.load(open(f,'rb')); n=0
    for nm,ir,kind,p,a in rec:
      if a>=a0: ok.add((nm,ir,kind,okey(ir,p))); n+=1
    print('kept',n,'of',len(rec),f,flush=True)
  print('union',len(ok),flush=True); return lambda nm,ir,kind,p:(nm,ir,kind,okey(ir,p)) in ok
