"""Checks an upper bound on the ground-state energy per site of the square-lattice Hubbard model (t = 1, U = 8, any density nc/n between 1/2 and 1) on the infinite lattice.
State: open strips of width W, segments of K cells of one uniform matrix product state with the quantum numbers (N, N_up - N_down), the two spin directions exchanged
in every second strip (flip = 1), joined across the seams by orthogonal 2x2 plaquette gates.   Proof and rounding analysis: proof.md.
Floating point with a proved error bound; this program computes the bound, no number from the certificate is trusted.      check_strips_density.py certificate.npz"""
import sys,os,time,math,numpy as np
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
t0=time.time(); u=2.0**-53
def need(ok,msg):
  if not ok: print('REJECTED:',msg); sys.exit(1)
sys.excepthook=lambda t,v,tb:print(f'REJECTED: the program stopped with an exception ({t.__name__})')      # malformed input that no test below names; exit code 1
PROCS=os.environ.get('PROCS','1'); need(PROCS.isascii() and PROCS.isdigit() and 0<len(PROCS)<4,'PROCS')
def each(f,xs):                                                         # f(x) for all x in order; PROCS=k in the environment: k processes (same arithmetic, same result)
  P=int(PROCS)
  if P<2: yield from map(f,xs); return
  with ProcessPoolExecutor(P,mp_context=get_context('fork')) as ex: yield from ex.map(f,xs)
top=lambda *v:float(np.max(v))                                          # largest value; a NaN stays a NaN (Python's max can drop it), and every need() below is written so that a NaN rejects
gam=lambda k:1.01*k*u                                                   # k = number of roundings on the longest path to a result; the counts are derived in proof.md
fro=lambda a:float(np.sqrt((a*a).sum()))*(1+(a.size+9)*u)
# ---- accurate products: A1 has so few bits that A1 B1 is exact in floating point (Rump); returns the product and a bound on the Frobenius norm of its error
def split(A):
  m=float(abs(A).max()) if A.size else 0.
  if m==0: return A,np.zeros_like(A)
  s=2.0**(math.ceil(math.log2(m))+math.ceil((53+math.log2(max(A.shape)+1))/2)+1); H=(A+s)-s; return H,A-H
def xmul(A,B,As=None,Bs=None):
  A1,A2=As or split(A); B1,B2=Bs or split(B); P=A1@B1; Q=A1@B2+A2@B; R=P+Q; n=A.shape[1]; return R,u*fro(R)+gam(n+3)*(fro(A1)*fro(B2)+fro(A2)*fro(B))
try: Z=np.load(sys.argv[1],allow_pickle=False); Z={k:Z[k] for k in Z.files}
except Exception as ex: need(False,f'malformed file ({type(ex).__name__})')
HD=('W','n','nc','shift','flip'); need(all(k in Z for k in HD+('keys','ptr','data','gates')),'an array is missing'); need(all(Z[k].dtype.kind in('iu' if k in HD+('keys','ptr') else 'iuf') and Z[k].dtype.itemsize<=8 and np.isfinite(Z[k]).all() for k in Z),'a number is not finite or has the wrong type')
need(all(Z[k].shape==() for k in HD) and Z['keys'].ndim==2 and Z['keys'].shape[1]==9 and Z['ptr'].shape==(len(Z['keys']),) and Z['data'].ndim==1,'shapes'); W,n,nc,shift,flip=(int(Z[k]) for k in HD); need(W>=3 and n>0 and n%W==0 and (n//W)%2==0 and 3*W<=n and n//W<=32 and n<=2*nc<=2*n and shift%2==0 and flip in(0,1),'header'); Lx=n//W
# ---- tensors: orthonormalised here; the state is defined by the resulting double precision numbers
T=[]; site=[(0,0),(1,1),(1,-1),(2,0)]                                   # labels (N, N_up - N_down) of the four states 0, up, down, c+_up c+_down |0>
keys,ptr,data=Z['keys'],Z['ptr'],Z['data']; scale=Z.get('scale',np.ones(len(keys))); need(scale.shape==(len(keys),) and scale.dtype.kind=='f' and (scale>0).all() and (scale<=1).all(),'scale')      # optional: data in units of one number per block
for i in range(n): T.append({})
for (i,ln,lj,pn,pj,rn,rj,a,b),o,sc in zip(keys.tolist(),ptr.tolist(),scale.tolist()): p=(pn,pj); need(p in site and rn==ln+pn and rj==lj+pj and 0<=i<n and a>0 and b>0 and 0<=o and o+a*b<=len(data),'tensor labels'); T[i][(ln,lj),p,(rn,rj)]=np.array(data[o:o+a*b],np.float64).reshape(a,b)*sc
def dims(t,s): 
  d={}
  for k,x in t.items(): need(d.setdefault(k[s],x.shape[0 if s==0 else 1])==x.shape[0 if s==0 else 1],'dimensions')
  return d
eps=0.
for i,t in enumerate(T):
  by={}
  for k in t: by.setdefault(k[2],[]).append(k)
  for r,ks in by.items():
    X=np.concatenate([t[k] for k in ks]); need(X.shape[0]>=X.shape[1],'rank'); q,R=np.linalg.qr(X); q=q*np.sign(np.diag(R)); need(abs(q-X).max()<1e-4,'tensors far from isometric'); o=0
    for k in ks: m=t[k].shape[0]; t[k]=np.ascontiguousarray(q[o:o+m]); o+=m
    G,e=xmul(q.T.copy(),q); eps=top(eps,fro(G-np.eye(len(G)))*(1+2*u)+e+u)
for i in range(n): need(dims(T[i],2)=={(k[0]+(nc if i==n-1 else 0),k[1]):v for k,v in dims(T[(i+1)%n],0).items()},f'bond {i}')
D0=dims(T[0],0); Dmax=max(sum(v for k,v in dims(t,0).items()) for t in T)
print(f'width {W}, cell {Lx} columns, states {sum(D0.values())}, isometry defect <= {eps:.1e}   {time.time()-t0:.0f} s',flush=True)
norm={}                                                                 # bounds on the 2-norm of |x|
def n2(x): 
  k=id(x)
  if k not in norm: a=abs(x); norm[k]=float(math.sqrt(a.sum(0).max()*a.sum(1).max()))*(1+(sum(a.shape)+9)*u)
  return norm[k]
sh=lambda k,c=1:(k[0]+c*nc,k[1]); B=T+[{(sh(k[0]),k[1],sh(k[2])):x for k,x in t.items()} for t in T[:3*W]]
by_l=[];by_r=[]
for t in B:
  a,b={},{}
  for (l,p,r),x in t.items(): a.setdefault(l,[]).append((p,r,x)); b.setdefault(r,[]).append((p,l,x))
  by_l.append(a); by_r.append(b)
# ---- environments: (blocks, bound on the Frobenius norm of the error).  A site carries an operator given by its elements {(p,p'): +1 or -1}; the map X -> sum A_p^T X A_p' (left) or
# its transpose (right) has norm at most (number of elements)^(1/2) in the Frobenius norm times the square of the norm of the isometry.
ONE={(p,p):1 for p in site}; PAR={(p,p):1-2*(p[0]%2) for p in site}; UNIT=[{(p,q):1} for p in site for q in site]
def step(X,i,op,left):
  blocks,err=X; Y={}; bd={}; side=by_l[i] if left else by_r[i]
  for (a,a2),M in blocks.items():
    if not any((p,q) in op for p,*_ in side.get(a,()) for q,*_ in side.get(a2,())): continue
    R2={}; Ms=split(M)
    for q,b2,y in side.get(a2,()): 
      if any(k[1]==q for k in op): m,em=xmul(M,y if left else y.T,Ms); R2[q]=(b2,m,em,split(m))
    for p,b,x in side.get(a,()):
      xt=sx=None
      for q,(b2,m,em,ms) in R2.items():
        c=op.get((p,q))
        if c is None: continue
        if xt is None: xt=x.T if left else x; sx=split(xt)
        v,ev=xmul(xt,m,sx,ms); g=fro(v); d=(ev+(1+eps)*em)*(1+4*u); v=-v if c<0 else v; Y[b,b2]=Y[b,b2]+v if (b,b2) in Y else v; z=bd.get((b,b2),(0.,0.,0)); bd[b,b2]=(z[0]+d,z[1]+g,z[2]+1)
  bd={b:d*(1+1e-10)+gam(t+1)*g for b,(d,g,t) in bd.items()}             # d: the two products (every block x has norm at most sqrt(1 + eps)); g: t - 1 additions of blocks
  return Y,(math.sqrt(len(op))*err*(1+n*eps)+math.sqrt(sum(e*e for e in bd.values())))*(1+1e-10)
size=lambda X:math.sqrt(sum(fro(M)**2 for M in X.values()))*(1+1e-10)
def dot(L,R): s=0.; e=0.; ks=[k for k in L[0] if k in R[0]]; [(s:=s+float((L[0][k]*R[0][k]).sum()),e:=e+gam(L[0][k].size+len(ks))*fro(L[0][k])*fro(R[0][k])) for k in ks]; return s,(e+L[1]*(size(R[0])+R[1])+size(L[0])*R[1])*(1+1e-10)
# ---- density matrices from the right: accurate products, trace norm (the exact map keeps it)
rho={}
for k,v in D0.items(): need(f'rho_{k[0]}_{k[1]}' in Z,'rho'); x=np.array(Z[f'rho_{k[0]}_{k[1]}'],np.float64); need(x.shape==(v,v),'rho'); x=(x+x.T)/2; rho[k]=x+1e-13/Dmax*np.eye(v)
tr=sum(float(np.trace(x)) for x in rho.values()); rho={k:x/tr for k,x in rho.items()}
for k,x in rho.items():
  g=(len(x)+3)*u; need(np.isfinite(x).all(),'rho')
  try: need(np.isfinite(np.linalg.cholesky(x-2*g*np.trace(x)*np.eye(len(x)))).all(),'rho')
  except np.linalg.LinAlgError: need(False,'rho is not positive')
def back(R,i,err):                                                      # one site to the left; err in trace norm (sum over the blocks)
  Y={}; E={}
  for r,M in R.items():
    for p,l,x in by_r[i].get(r,()): a,e1=xmul(x,M); b,e2=xmul(a,x.T.copy()); s=math.sqrt(x.shape[0]); Y[l]=Y[l]+b if l in Y else b; q=E.get(l,(0.,0.,0)); E[l]=(q[0]+s*(e2+e1*n2(x)),q[1]+s*fro(b),q[2]+1)
  return {l:(M+M.T)/2 for l,M in Y.items()},(err*(1+2*eps)+sum(e+gam(t+1)*g for e,g,t in E.values()))*(1+1e-10)      # symmetric part: the exact matrix is symmetric, so its distance does not grow; one more rounding
Rt=[None]*(len(B)+1); trerr=abs(sum(float(np.trace(x)) for x in rho.values())-1)+Dmax*u*4; Rt[n]=({sh(k):x for k,x in rho.items()},0.)
for i in range(n-1,-1,-1): Rt[i]=back(*Rt[i+1][:1],i,Rt[i+1][1])
eta=Rt[0][1]+sum(math.sqrt(v)*fro(Rt[0][0][k]-rho[k]) for k,v in D0.items())+4*u; need(eta<1,'rho is not a fixed point'); print(f'fixed point: |T(rho) - rho|_1 <= {eta:.1e}   {time.time()-t0:.0f} s',flush=True)
for j in range(1,3*W+1): Rt[n+j]=({sh(k):x for k,x in Rt[j][0].items()},Rt[j][1]+eta)
Rt=[({(k,k):x for k,x in r[0].items()},r[1]) for r in Rt]
start=lambda i:({k:np.eye(len(M)) for k,M in Rt[i][0].items()},0.)
# ---- strip energy of one cell without gates
a1=np.zeros((4,4)); ad=np.zeros((4,4)); a1[0,1]=a1[2,3]=1; ad[0,2]=1; ad[1,3]=-1; Pm=np.diag([1.,-1,-1,1]); cs=(a1,ad)      # site basis 0, up, down, c+_up c+_down |0>
need(all(abs(cs[a]@cs[b].T+cs[b].T@cs[a]-(a==b)*np.eye(4)).max()==0 for a in(0,1) for b in(0,1)),'site algebra')
el=lambda O:{(site[a],site[b]):int(O[a,b]) for a in range(4) for b in range(4) if O[a,b]}
def site_terms(i):
  e0=0.; e0err=0.; dens=0.; derr0=0.
  s=start(i); nxt=Rt[i+1]; v,e=dot(step(s,i,{(site[3],site[3]):1},True),nxt); e0+=8*v; e0err+=8*e; dens+=2*v; derr0+=2*e
  for p in site[1:3]: v,e=dot(step(s,i,{(p,p):1},True),nxt); dens+=v; derr0+=e
  far=i+W; near=i+1 if (i+1)%W else None
  for c in cs:                                                          # c+ on site i, strings, c on site j, for both spins; times -2 for the Hermitian conjugate
    X=step(s,i,el(c.T@Pm),True)
    for j in range(i+1,far+1):
      if j in(near,far): v,e=dot(step(X,j,el(c),True),Rt[j+1]); e0-=2*v; e0err+=2*e
      if j<far: X=step(X,j,PAR,True)
  return e0,e0err,dens,derr0
e0=0.; e0err=0.; dens=0.; derr0=0.
for q in each(site_terms,range(n)): e0+=q[0]; e0err+=q[1]; dens+=q[2]; derr0+=q[3]
e0err+=gam(9*n)*24*n; derr0+=gam(3*n)*2*n; print(f'one cell without gates: energy per site {e0/n:.9f} +- {e0err/n:.1e}, electrons {dens:.9f}   {time.time()-t0:.0f} s',flush=True)
need(abs(dens-nc)<1e-6,'density')
# ---- density matrices of the two edges
dq=lambda *os:tuple(sum(p[k]-q[k] for o in os for p,q in o) for k in(0,1)); idx={p:k for k,p in enumerate(site)}
def rdm(g):                                                             # four open sites; returns the matrix and a bound on the trace norm of its error
  Lf=[];Rg=[]; I0=start(g[0]); string=lambda *os:PAR if dq(*os)[0]%2 else ONE
  for o1 in UNIT:
    (p,q),=o1
    if idx[p]>idx[q]: continue                                          # the state is real: the matrix is symmetric
    X=step(I0,g[0],o1,True)
    for i in range(g[0]+1,g[1]): X=step(X,i,string(o1),True)
    for o2 in UNIT:
      Y=step(X,g[1],o2,True)
      for i in range(g[1]+1,g[2]): Y=step(Y,i,string(o1,o2),True)
      if Y[0]: Lf.append((o1,o2,Y))
  for o4 in UNIT:
    X=step((Rt[g[3]+1][0],0.),g[3],o4,False)
    for i in range(g[3]-1,g[2],-1): X=step(X,i,string(o4),False)
    for o3 in UNIT:
      Y=step(X,g[2],o3,False)
      if Y[0]: Rg.append((o3,o4,Y))
  # closing: all pairs of a left and a right part with opposite charge at once, one matrix product per block; error per element from the norms of the rows and columns
  D=np.zeros((4,)*8); E=np.zeros((4,)*8); gl={}; gr={}; [gl.setdefault(dq(a,b),[]).append((a,b,Y)) for a,b,Y in Lf]; [gr.setdefault(tuple(-x for x in dq(a,b)),[]).append((a,b,Y)) for a,b,Y in Rg]
  for kq,ls in gl.items():
    rs=gr.get(kq,[]); V=np.zeros((len(ls),len(rs))); er=V.copy(); S=V.copy(); c=0
    for k in sorted({k for *_,Y in ls for k in Y[0]}&{k for *_,Y in rs for k in Y[0]}):
      ia=[i for i,(*_,Y) in enumerate(ls) if k in Y[0]]; ib=[i for i,(*_,Y) in enumerate(rs) if k in Y[0]]; A=np.stack([ls[i][2][0][k].ravel() for i in ia]); B=np.stack([rs[i][2][0][k].ravel() for i in ib],1)
      A1,A2=split(A); B1,B2=split(B); R=A1@B1+(A1@B2+A2@B); h=1+(A.shape[1]+9)*u; ro=lambda x:np.sqrt((x*x).sum(1))*h; co=lambda x:np.sqrt((x*x).sum(0))*h; ix=np.ix_(ia,ib); V[ix]+=R; S[ix]+=abs(R); er[ix]+=1.01*u*abs(R)+gam(A.shape[1]+3)*(np.outer(ro(A1),co(B2))+np.outer(ro(A2),co(B))); c+=1
    er+=gam(c+1)*S; nl=[size(Y[0]) for *_,Y in ls]; nr=[size(Y[0]) for *_,Y in rs]
    for i,(o1,o2,Y) in enumerate(ls):
      for j,(o3,o4,Q) in enumerate(rs): I,J=zip(*[(idx[p],idx[q]) for o in(o1,o2,o3,o4) for p,q in o]); D[I+J]=D[J+I]=V[i,j]; E[I+J]=E[J+I]=(Y[1]*(nr[j]+Q[1])+nl[i]*Q[1]+er[i,j])*1.0001
  D=D.reshape(256,256); need(np.isfinite(D).all() and np.isfinite(E).all(),'overflow'); return D,16*fro(E)+Rt[g[3]+1][1]*(1+1e-6)      # trace norm: rounding of this contraction (Frobenius norm times sqrt 256), and the error of the right end, which the exact map does not increase
# ---- gates and energy of the dressed part, one cell
par4=np.array([0,1,1,0]); I4=np.eye(4)
def op(k,i,s,m):
  r=np.eye(1)
  for j in range(m): r=np.kron(r,Pm if j<i else cs[s] if j==i else I4)
  return r
def reorder(D,p):
  k=len(p); occ=np.stack(np.unravel_index(np.arange(4**k),(4,)*k)); pa=par4[occ]; s=np.zeros(4**k,int)
  for i in range(k):
    for j in range(i+1,k):
      if p[i]>p[j]: s+=pa[p[i]]*pa[p[j]]
  s=1-2*(s%2); D=D*s[:,None]*s[None,:]; return D.reshape((4,)*(2*k)).transpose(list(p)+[k+q for q in p]).reshape(4**k,4**k)
def tr(D,k,first): m=D.shape[0]//k; return np.einsum('iaja->ij',D.reshape(k,m,k,m)) if first else np.einsum('aiaj->ij',D.reshape(m,k,m,k))
C=[[op(0,i,s,4) for s in(0,1)] for i in range(4)]; nn=[[c.T@c for c in q] for q in C]; Hp=8*sum(q[0]@q[1] for q in nn)
for i,j in((0,1),(2,3),(0,2),(1,3)):
  for s in(0,1): t=C[i][s].T@C[j][s]; Hp=Hp-t-t.T
PL=np.kron(np.kron(Pm,Pm),np.kron(Pm,Pm)); pc=(par4[:,None]+par4[None,:]).ravel()%2; sg=1.-2*pc; xs=list(range(0,Lx,2)); m_=len(xs); U=[]; udef=0.
q4=np.array([[0,0],[1,0],[0,1],[1,1]]); lab=np.array([sum((q4[k] for k in np.unravel_index(i,(4,)*4)),np.zeros(2,int)) for i in range(256)]); lab=lab[:,0]*9+lab[:,1]
need(Z['gates'].shape==(m_,256,256),'gates')
for x in Z['gates']: g=np.array(x,np.float64); need((g[lab[:,None]!=lab[None,:]]==0).all(),'gate changes the electron numbers'); need(abs(g).max()<1.01,'gate entry above 1'); U.append(g); udef=top(udef,fro(g.T@g-np.eye(256))+gam(300)*fro(g)**2)
need(udef<1e-8,'gate is not orthogonal'); swap=lambda x:x.reshape(16,16,16,16).transpose(1,0,3,2).reshape(256,256); cut=lambda x:x.reshape(16,16,16,16).transpose(0,2,1,3).reshape(256,256); E1={};derr=0.
def edges(x): o=W*x; return [rdm(g) for g in([o,o+1,o+W,o+W+1],[o+W-2,o+W-1,o+2*W-2,o+2*W-1],[o+W-1+W*k for k in range(4)],[o+W*k for k in range(4)])]
for x,q in zip(range(0,Lx,2),each(edges,range(0,Lx,2))):
  for k,(D,e) in zip(('low','up','topE','botE'),q): E1[k,x]=D; derr=top(derr,e); need(abs(np.trace(D)-1)<1e-6,'traces')
  need(derr<1,'density matrices not accurate'); print(f'columns {x}, {x+1}: density matrices, error <= {derr:.1e}   {time.time()-t0:.0f} s',flush=True)
roll=lambda x:(x+shift)%Lx
if flip:                                                                # exchange of the spin directions in the lower strip: 0 -> 0, up <-> down, c+_up c+_down |0> -> minus itself; a signed permutation, no rounding
  xf=np.zeros((4,4)); xf[0,0]=xf[1,2]=xf[2,1]=1; xf[3,3]=-1; x2=np.kron(xf,xf); x4=np.kron(x2,x2); ip=abs(x4).argmax(1); sf=x4.sum(1)
  for k in E1:
    if k[0] in('low','botE'): E1[k]=(E1[k][np.ix_(ip,ip)]*sf[:,None])*sf[None,:]
def F(U):
  out=0.; e=[]
  for q,x in enumerate(xs):
    g=U[q]; uu=reorder(E1['up',x],(0,2,1,3)); l=reorder(E1['low',roll(x)],(0,2,1,3)); u2=tr(uu,16,False); l2=tr(l,16,True); out+=((g.T@Hp@g)*np.kron(u2,l2)).sum(1).sum(); D=[[g.T@c@g for c in r] for r in C]; e.append(D)
    for i in(0,1):
      for s in(0,1): X=np.kron(op(0,i,s,2).T@np.kron(Pm,Pm),np.eye(16))@uu; out-=2*(D[i][s]*np.kron(tr(X,16,False),l2).T).sum(1).sum(); X=np.kron(np.eye(16),op(0,i,s,2))@l; out-=2*((D[2+i][s].T@PL)*np.kron(u2,tr(X,16,True)).T).sum(1).sum()
  for q,x in enumerate(xs):
    r=(q+1)%m_; A=swap(cut(E1['topE',x])); G=swap(cut(E1['botE',roll(x)]))
    for a,b in((1,0),(3,2)):
      for s in(0,1):
        L=(e[q][a][s].T@PL).reshape(16,16,16,16); R=e[r][b][s].reshape(16,16,16,16)
        for y in(0,1):
          for z in(0,1): Lm=L*(pc==y)[None,:,None,None]*(pc==z)[None,None,None,:]; Rm=R*(sg if y else 1.+0*sg)[:,None,None,None]*(sg if z else 1.+0*sg)[None,None,:,None]; out-=2*(cut(Lm)*(A@cut(Rm)@G.T)).sum(1).sum()
  return float(out)
f0=F([np.eye(256)]*m_); f1=F(U)
# errors per cell. Operator norms: |sum_s (c+_i c_j + h.c.)| <= 2, |U n n| <= 8. Per pair of columns the dressed part has 10 bonds (4 in the plaquette, 4 to the second rows, 2 to the next plaquette) and 4 sites: norm <= 52.
hn=52.*m_; ferr=2*hn*2*derr*1.01+4*3*udef*hn+m_*gam(3000)*16.**3*400; hcell=n*(8+4.)                    # norm of all terms per cell of the strip and its seams
total=(e0+f1-f0)/n
def budget(K): left=K*n*eps*1.01; ends=4.*(W+2)/(K*n); err=(e0err+ferr+(2*left+K*eta+trerr)*2*hcell)/n+ends; return err,(abs(dens-nc)+derr0)/n+(K*eta+2*left+trerr)*2,left,ends
K=min((10**4*2**k for k in range(8)),key=lambda K:(lambda q:q[0]+10*q[1])(budget(K))); err,dn_,left,ends=budget(K)            # the number of cells per segment is free; the best of eight values is taken
print(f'gates: change per site {(f1-f0)/n:.9f}, orthogonality defect {udef:.1e}'); print(f'errors per site (segments of {K} cells): strip {e0err/n:.1e}, dressed part {ferr/n:.1e}, left end {left*4*hcell/n:.1e}, fixed point {K*eta*2*hcell/n:.1e}, segment ends {ends:.1e}, density {10*dn_:.1e}')
b=total+err+10*dn_+1e-12; need(abs(total)<1e6 and 0<=err<1e6 and 0<=dn_<1e6 and abs(b)<1e6,'no finite bound'); print(f'energy per site {total:.9f}'); print(f'PROVED: energy per site at density {nc}/{n} <= {math.ceil(b*1e6)/1e6:.6f}   ({time.time()-t0:.0f} s)')
