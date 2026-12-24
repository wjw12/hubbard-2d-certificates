"""cellrun5.py: certificates on wide cells by the corner method.
The energy-entropy expressions are affine in (T,mu).  Solve the relaxation at the centre, keep its energy-entropy vectors, and find for each corner of
the cell squares and commutators that complete the identity.  The bound is then valid on the whole cell, by interpolation of the four identities.
usage: cellrun5.py CONF OUT a4096 "T1,T2,m1,m2[,T0,mu0];..." rounds iters     CONF = JSON file {st,CH,X5,tag,xs,X0}
Resumable: finished cells are skipped; the state after each round is kept in OUT/mid_*.pkl; the tangents of the last centre start the next one, or the whole state in the file named by the variable SEED."""
import sys,os,json,pickle,math,time
from dr import *
from dr3 import more5
from solve2 import Prob
from fastblock import Key
import kms
SH=34; QC=1<<24; ETA=1e-9; up=lambda v:math.ceil(v*QC)/QC
def cblock(H_,m,T,mu,Z,x0):                                    # mu = ch*mu; matrix form at one point, coefficients of the checker
  G,Cc,R=[H_[q] for q in 'GCR']; one=np.eye(m); w0=WN[0]; c=x0-ETA+w0; ex=math.exp(x0); O=Cc*.5+up(mu-T*c)*G+up(T*w0*ex)*R
  for s,w,z in zip(SN[1:],WN[1:],Z):
    z=np.where(abs(z)<1e-10,0,z); y=one-z; k=lambda a:sp.csr_matrix(np.kron(a.T,a.T)); zz=k(z); O=O+up(T*w/s)*(k(y)@G)+up(-T*w)*(zz@G)+up(T*w*ex)*(zz@R)
  return O
def pull(H_,Fj,T,mu,x0):                                       # the functional sum_f E(f; z) over the monomials
  g=lambda a:(a.T@a).ravel(); f=Fj[:,0]; Y=g(f); ex=math.exp(x0)
  if Fj.shape[1]==1: return H_['C'].T@Y*.5+up(mu-T*(1+x0-ETA))*(H_['G'].T@Y)+up(T*ex)*(H_['R'].T@Y)
  w0=WN[0]; a=up(mu-T*(x0-ETA+w0))*Y; b=up(T*w0*ex)*Y
  for j,(s,w) in enumerate(zip(SN[1:],WN[1:])): z=Fj[:,1+j]; gz=g(z); a=a+up(T*w/s)*g(f-z)+up(-T*w)*gz; b=b+up(T*w*ex)*gz
  return H_['C'].T@Y*.5+H_['G'].T@a+H_['R'].T@b
def tri(b): ii,jj=np.triu_indices(b[2]); return ii,jj,np.where(ii==jj,1.,np.sqrt(2.)),ii*b[2]+jj
def psd(X,off,q,b):
  ii,jj,w,_=tri(b); v=X[off[q]:off[q+1]]/w; m=b[2]; Y=np.zeros((m,m)); Y[ii,jj]=v; Y[jj,ii]=v; e,Q=np.linalg.eigh(Y); e=np.maximum(e,0); k=e>1e-9*max(1e-3,e.max()); return e[k],Q[:,k]
def main():
  cf=json.load(open(sys.argv[1])); OUT=sys.argv[2]; a4=int(sys.argv[3]); cells=[tuple(map(float,c.split(','))) for c in sys.argv[4].split(';')]; rounds,iters=int(sys.argv[5]),int(sys.argv[6]); os.makedirs(OUT,exist_ok=True)
  tag=cf['tag']+'_%d'%os.getpid(); xs=cf.get('xs',[-6,-4,-2,0,2,4,6]); X0=cf.get('X0',[-2,0,2]); al=a4/4096; os.environ['X5']=repr(cf.get('X5',[])); os.environ['L5']=repr(cf.get('L5',[])); st=cf['st']
  SEC=comp({**SETS[st[0]],**eval(st[1:] or '{}')}); AUX=charged(*eval(cf['CH'])); more5(SEC,AUX); P=make(SEC,tag,verbose=False,aux=AUX,comm=commp); print('blocks',max(len(b[2]) for b in P['blocks']),'moments',len(P['free']),flush=True); rel=relations(P,4)
  if not os.path.exists(OUT+'/ops.json'): from cellrun3 import export; export(P,OUT+'/ops.json')
  tr=np.fromfile(f"{D}/{tag}.bin",dtype=np.int32).reshape(-1,5); stt=np.searchsorted(tr[:,0],np.arange(len(P['blocks'])+1)); H={}; nm_=len(P['mons'])
  for b,(nm,ir,rp) in enumerate(P['blocks']):
    if ':' in nm: t=tr[stt[b]:stt[b+1]]; m=len(rp); base,q=nm.split(':'); H.setdefault((base,ir),{})[q]=fullm(sp.csr_matrix((t[:,4].astype(float),(t[:,1].astype(np.int64)*m+t[:,2],t[:,3])),shape=(m*m,nm_)),m); H[base,ir]['m']=m
  del tr; keys=sorted(H); tb=table(1,False); i1=mid(P,())[0]; names=[]; sg=lambda base:1 if base[0]=='a' else -1; n0=mid(P,((0,0,0,0),(1,0,0,0)))[0]
  for nm,ir,r in P['blocks']:
    q=nm.split(':')[1] if ':' in nm else ''
    if q in('','C'): names.append((nm.split(':')[0],ir,'eeb' if q else 'sos'))
  kms.CELL=(.25,.25,1.,1.); kms.EEB.clear(); bl_,_,_,var,vec,cs=assembleK(P,0,0.,0.,[0.]); SOS=[b for b in bl_ if b[0]!='eeb']; Bm0,Bb0=assembleB(P,rel,var,n=0); R_=[];C_=[];V_=[];const=np.zeros(nm_)
  for k,e in P['full'].items():
    for a,b in e.items():
      if a==i1: const[k]+=float(b)
      else: R_.append(k);C_.append(var[a]);V_.append(float(b))
  Ex=sp.csr_matrix((V_,(R_,C_)),shape=(nm_,len(var)))
  for x in ('in','bin','rel','mon'):
    if os.path.exists(f'{D}/{tag}.{x}'): os.remove(f'{D}/{tag}.{x}')
  def scaled(kind,ir,m,O): dg=np.array(abs(O[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9)); sc=np.outer(s,s).ravel(); O=(sp.diags(sc*np.triu(np.ones((m,m))).ravel())@O).tocsr(); O.eliminate_zeros(); return [kind,ir,m,(O@Ex).tocsr().astype(np.float32 if kind=='e' else float),O@const,s]   # upper triangle only
  def lin(d):
    v=np.zeros(Ex.shape[1]); k0=0.
    for k,w in d.items():
      if not k: k0+=w; continue
      i=mid(P,k); v+=w*i[1]*np.asarray(Ex[i[0]].todense()).ravel(); k0+=w*i[1]*const[i[0]]
    return v,k0
  hop=lin({(C(0,(0,0)),A(0,(1,0))):4.}); L=lin(tb['Lxx'][0]); M=lin(tb['Mxx'][0,0]); ob=[(hop,2.),(L,4*al),(M,2*al*al)]; cQ=-sum(f*v[0] for v,f in ob); cQ0=-sum(f*v[1] for v,f in ob); ev=lambda v,z:v[0]@z+v[1]
  GB=[scaled('G',k[1],H[k]['m'],H[k]['G']) for k in keys]; sos2=SOS+GB; use=np.zeros(len(var),bool)
  for b in sos2: use[np.unique(b[3].indices)]=True
  Bd=Bm0.toarray(); u,s,_=np.linalg.svd(Bd[:,~use],full_matrices=True) if (~use).any() else (np.eye(len(Bd)),np.zeros(0),0); r=int((s>1e-9*max(1,s.max(initial=0))).sum()); U_=u[:,r:]; B2=U_.T@Bd[:,use]; b2=U_.T@Bb0; u,s,vt=np.linalg.svd(B2,full_matrices=False); r=int((s>1e-8*s.max(initial=1)).sum()); b2=(u[:,:r].T@b2)/s[:r]; B2=vt[:r].copy(); B2[abs(B2)<1e-12]=0; B2=sp.csr_matrix(B2); print('moments in squares',int(use.sum()),'of',len(var),'relations',r,flush=True); del Bd,u,U_
  sosu=[b[:3]+[b[3][:,use]]+b[4:] for b in sos2]; pinvB=None; u,s,vt=np.linalg.svd(Bm0.toarray(),full_matrices=False); r=int((s>1e-8*s.max()).sum()); Bc=sp.csr_matrix(np.where(abs(vt[:r])<1e-12,0,vt[:r])); bc=(u[:,:r].T@Bb0)/s[:r]; del u,vt; Q2=Prob(int(use.sum()),B2,b2); [Q2.add(b) for b in sosu]
  seedf=OUT+'/seed.pkl'
  for ce in cells:
    T1,T2,m1,m2=ce[:4]; fn=OUT+'/k_%g_%g_%g_%g.npz'%ce[:4]
    if os.path.exists(fn): continue
    t0=time.time(); low=m1<=-99; T0,mu0=ce[4:6] if len(ce)>4 else (T1+.2*(T2-T1),m2 if low else (m1+m2)/2); ce=ce[:4]; ky=[k for k in keys if sg(k[0])>0 or not low]   # a cell without lower end uses only operators that lower N
    mf=OUT+'/mid_%g_%g_%d%s.pkl'%(T0,mu0,a4,'_low' if low else ''); r=None; st_=pickle.load(open(mf,'rb')) if os.path.exists(mf) else None
    def eblock(rec):
      (base,ir),x0,Z=rec; h=H[base,ir]; mu=sg(base)*mu0
      O=cblock(h,h['m'],T0,mu,Z,x0) if Z is not None else h['C']*.5+up(mu-T0*(1+x0-ETA))*h['G']+up(T0*math.exp(x0))*h['R']; return scaled('e',ir,h['m'],O)
    rd0=0
    if st_: recs,rd0=st_['recs'],st_['rd']; r=dict(X=st_['X'],z=st_['z'],sig=st_['sig'],off=st_['off'],primal=st_['p'],dual=st_['d'])
    else: recs=[(k,float(x),None) for k in ky for x in xs]+(pickle.load(open(seedf,'rb')) if os.path.exists(seedf) and not low else [])
    if st_ is None and os.environ.get('SEED') and not low: st0=pickle.load(open(os.environ['SEED'],'rb')); recs=st0['recs']; r=dict(X=st0['X'],z=st0['z'],sig=st0['sig'],off=st0['off']); print('start from',os.environ['SEED'],flush=True)
    if os.environ.get('NOEEB'): recs=[]; r=None; rounds=0                 # pilot: squares and commutators only, no temperature
    pr=Prob(len(var),Bc,bc); info=[]; ne=len(SOS); new=st_ is None
    for b in SOS: pr.add(b)
    def put(l):                                                  # blocks of a list of records, grouped by key; the order of the records is kept
      out=[None]*len(l)
      for k in sorted({q[0] for q in l}):
        ix=[i for i,q in enumerate(l) if q[0]==k and q[2] is not None and not os.environ.get('SPARSE')]
        if ix:
          K_=Key(H[k],Ex,const,up,ETA); tn=K_.tensors()
          for i in ix: out[i]=(K_,)+K_.block(tn,T0,sg(k[0])*mu0,l[i][2],l[i][1])[:3]; F_,f_,s_=out[i][1:]; r_,c_=np.nonzero(F_); out[i]=(K_.m,K_.cols,(r_.astype(np.int32),c_.astype(np.int32),F_[r_,c_],F_.shape),f_,s_)
          del tn
      for q,o in zip(l,out):
        if o is None: b=eblock(q); pr.add(b); info.append((b[2],b[5]))
        else: m,cols,(r_,c_,v_,sh),f_,s_=o; Fd=np.zeros(sh); Fd[r_,c_]=v_; pr.add_dense(m,cols,Fd,f_,q[0]); info.append((m,s_))
    put(recs)
    save=lambda rd:(pickle.dump(dict(recs=recs,rd=rd,X=r['X'],z=r['z'],sig=r['sig'],off=r['off'],p=r['primal'],d=r['dual']),open(mf+'~','wb')),os.replace(mf+'~',mf))
    print('  assembled',len(pr.F),'blocks t %.0f'%(time.time()-t0),flush=True)
    for rd in range(rd0,rounds+1):
      if st_ is not None and rd==rd0: continue
      if r is not None:                                        # drop vectors without weight, add tangents at the present state
        z=r['z']; val=Ex@z+const; o=r['off']; w_=[r['X'][o[ne+i]:o[ne+i+1]][[int(j*(2*m-j+1)//2) for j in range(m)]].sum() for i,(m,_) in enumerate(info)]; kp=[i for i,v in enumerate(w_) if v>1e-3]
        Xs=np.concatenate([r['X'][:o[ne]]]+[r['X'][o[ne+i]:o[ne+i+1]] for i in kp]); pr.drop([ne+i for i in range(len(info)) if i not in set(kp)]); recs=[recs[i] for i in kp]; info=[info[i] for i in kp]
        nw=[]
        for k in ky:
          h=H[k]; m=h['m']; G_,R=[(h[q]@val).reshape(m,m) for q in 'GR']; e=2e-4*np.trace(G_+R)/m
          for x0 in X0: nw.append((k,float(x0),tang(G_+e*np.eye(m),R+e*np.eye(m),x0,0)))
        put(nw); recs=recs+nw; kw=dict(X=np.concatenate([Xs,np.zeros(pr.off()[-1]-len(Xs))]),z=r['z'],sig=r['sig'])
      else: kw={}
      d0=r.get('dual') if r else None; r=pr.run(cQ,cQ0,iters=iters*(2 if rd==rounds else 1),tol=2e-6,**kw); z=r['z']
      print('MID T %g mu %g a %d round %d blocks %d kappa %.4f/%.4f K %.4f L %.3f M %.2f n %.4f D %.4f t %.0f'%(T0,mu0,a4,rd,len(pr.F),-r['primal'],-r['dual'],2*ev(hop,z),2*ev(L,z),2*ev(M,z),2*(Ex@z+const)[n0],vec[1]@z+cs[1],time.time()-t0),flush=True); save(rd)
      if 16*T0/math.pi+r['primal']>float(os.environ.get('STOP',9)): break      # closed at the centre with room for the corners
    if new or rounds>rd0:
      for q,k in((3.,150),(3.,150),(3.,300)): r=pr.run(cQ,cQ0,iters=k,adapt=10**9,tol=1e-9,X=r['X'],z=r['z'],sig=r['sig']/q)
      save(rounds)
    arr={}; meta=[]; Fs=[]; wt=[]
    for q,(rec,(m_,s_)) in enumerate(zip(recs,info)):
      e,Q=psd(r['X'],r['off'],ne+q,(0,0,m_)); wt.append(e.sum())
      if not len(e): continue
      (base,ir),x0,Z=rec; F0=(Q*np.sqrt(e)).T*s_
      if Z is None and len(e)>.6*m_: F0=np.linalg.qr(F0,mode='r')
      Fj=np.stack([F0]+([F0@np.where(abs(y)<1e-10,0,y).T for y in Z] if Z is not None else []),axis=1); I_=np.rint(Fj*2.**SH).astype(np.int64)
      arr[f'E{len(meta)}']=I_; meta.append([names.index((base,ir,'eeb')),int(round(4*x0))]); Fs.append((rec[0],x0,I_/2.**SH))
    if new and not low: pickle.dump([recs[i] for i in sorted(sorted((i for i in range(len(recs)) if recs[i][2] is not None),key=lambda i:-wt[i])[:3*len(keys)*2])],open(seedf,'wb'))
    vE=lambda T,mu:sum(pull(H[k],F_,T,sg(k[0])*mu,x0) for k,x0,F_ in Fs)
    At=lambda bs,X:(lambda off:sum(b[3][tri(b)[3]].T@(X[off[i]:off[i+1]]*tri(b)[2]) for i,b in enumerate(bs)))(np.cumsum([0]+[b[2]*(b[2]+1)//2 for b in bs]))
    pinvB=np.linalg.pinv(Bm0.T.toarray(),rcond=1e-10) if pinvB is None else pinvB
    v0=vE(T0,mu0); l0=pinvB@(cQ-Ex.T@v0-At(SOS,r['X'][:r['off'][ne]])); Xw=np.concatenate([r['X'][:r['off'][ne]],np.zeros(sum(b[2]*(b[2]+1)//2 for b in GB))]); zw=r['z'][use]; sig=r['sig']*27; est=[]
    for ic,(T,mu) in enumerate(((T1,m2),(T2,m2)) if low else ((T1,m1),(T1,m2),(T2,m1),(T2,m2))):
      v=vE(T,mu); cc=cQ-Ex.T@v; cc0=cQ0-v@const; c1_=cc-Bm0.T@l0; q=Q2.run(c1_[use],cc0+l0@Bb0,iters=iters,tol=1e-6,X=Xw,z=zw,sig=sig)
      for f,k in((3.,150),(3.,150),(3.,300)): q=Q2.run(c1_[use],cc0+l0@Bb0,iters=k,adapt=10**9,tol=1e-9,X=q['X'],z=q['z'],sig=q['sig']/f)
      Xp=[]; mt_=[]
      for i,b in enumerate(sos2):
        e,Q=psd(q['X'],q['off'],i,b); ii,jj,w,_=tri(b); Xp.append(((Q*e)@Q.T)[ii,jj]*w)
        if not len(e): continue
        F0=(Q*np.sqrt(e)).T*b[5]; F0=np.linalg.qr(F0,mode='r') if len(e)>.6*b[2] else F0; j=names.index((b[0],b[1],'sos')) if i<len(SOS) else names.index((*keys[i-len(SOS)],'eeb'))
        arr[f'R{ic}_{len(mt_)}']=np.rint(F0[:,None,:]*2.**SH).astype(np.int64); mt_.append(j)
      Xp=np.concatenate(Xp); r0=cc-At(sos2,Xp); lm=pinvB@r0; res=r0-Bm0.T@lm; du=cc0-Xp@np.concatenate([b[4][tri(b)[3]]*tri(b)[2] for b in sos2])+lm@Bb0; arr[f'blocks{ic}']=np.array(mt_,dtype=np.int64); arr[f'lam{ic}']=np.rint(lm*2.**SH).astype(np.int64); est.append((T,mu,-du+abs(res).sum()))
      print('CORNER T %g mu %g need %.4f primal/dual %.5f/%.5f |r|_1 %.5f estimate %.5f margin %.5f t %.0f'%(T,mu,16*T/math.pi,-q['primal'],-q['dual'],abs(res).sum(),est[-1][2],16*T/math.pi-est[-1][2],time.time()-t0),flush=True)
    np.savez_compressed(fn,cell=np.array(ce),a=np.array(a4,dtype=np.int64),eblocks=np.array(meta,dtype=np.int64).reshape(-1,2),**arr)
    print('CELL4',ce,'a',a4,'margin %.5f'%min(16*T/math.pi-k for T,_,k in est),'size %.1f MB'%(os.path.getsize(fn)/1e6),'t %.0f'%(time.time()-t0),flush=True)
if __name__=='__main__': main()
