# independent check of check_upper_gates4.py: random states and random gates, clusters stacked in y as one explicit Fock-space vector.
# usage: test_gates4.py            (three small cases; the vectors are built with fermion operators and signs of their own)
import os,sys,subprocess,json,tempfile,numpy as np
from scipy.linalg import expm,polar
H=os.path.dirname(os.path.abspath(__file__))+'/'; T=tempfile.mkdtemp()+'/'; rng=np.random.default_rng(7)
chg=[(0,0),(1,0),(0,1),(1,1)]; loc=np.array([[k>>2*(3-j)&3 for j in range(4)] for k in range(256)]); Q=np.array([[sum(chg[a][s] for a in r) for s in(0,1)] for r in loc])
ri,rj=np.nonzero((Q[:,None]==Q[None]).all(2))
def state(f,Lx,N,d):                                             # random reduced matrices with d copies of every multiplet
  L=4*Lx; ok=lambda i,n,j:0<=n<=N and 0<=j<=min(i,L-i,n,N-n) and N-n<=2*(L-i) and n<=2*i and (n-j)%2==0
  dim=lambda i,n,j:1 if i in(0,L) else d
  rec=[];body=[];ex=[]
  for i in range(L):
    for nl in range(N+1):
      for jl in range(N+1):
        if not ok(i,nl,jl): continue
        for ns,js in((0,0),(1,1),(2,0)):
          for jr in {abs(jl-js),jl+js}:
            if ok(i+1,nl+ns,jr): a,b=dim(i,nl,jl),dim(i+1,nl+ns,jr); rec.append([i,nl,jl,ns,js,nl+ns,jr,a,b]); body.append(rng.integers(-127,128,a*b)); ex.append(rng.integers(-8,-5,b))
  for k in range(2):                                             # second pass: scale the last matrices so that the norm is close to 1
    np.savez(f,Lx=np.int64(Lx),Ly=np.int64(4),N=np.int64(N),rec=np.array(rec,np.int16),body=np.concatenate(body).astype(np.int8),big=np.zeros(0,np.int32),exps=np.concatenate(ex).astype(np.int8))
    if k==0: e=int(round(np.log2(vector(f)[1]))); ex=[x-e if r[0]==L-1 else x for r,x in zip(rec,ex)]
def gates(f,Lx,size):
  o=[]
  for x in range(Lx): a=np.zeros((256,256)); a[ri,rj]=rng.normal(size=len(ri)); a=a-a.T; o.append(np.rint(expm(size*a/np.linalg.norm(a,2))[ri,rj]*2**14).astype(np.int16))
  np.savez(f,gates=np.array(o)); u=[]
  for g in o: a=np.zeros((256,256)); a[ri,rj]=g/2.0**14; u.append(polar(a)[0])
  return u
def vector(f):                                                   # the expansion of test_upper.py
  src=open(H+'test_upper.py').read(); src=src[:src.index('au=np.array')]; a=sys.argv; sys.argv=['',f]; g={}; exec(src,g); sys.argv=a; p=g['psi']; return p/np.sqrt(p@p),np.sqrt(p@p)
# vectors are (codes, values), base-4 digits 0 empty, 1 up, 2 down, 3 = c+_up c+_down |0>, site 0 is the leading digit
dig=lambda k,i:(k>>2*(n-1-i))&3
odd=lambda a:((a==1)|(a==2)).astype(np.int64)
def before(k,i,skip=()):                                         # parity of the electrons on the sites < i not in skip
  t=np.zeros(len(k),np.int64)
  for j in range(i):
    if j not in skip: t+=odd(dig(k,j))
  return t
def reorder(k,S):                                                # parity of the permutation that brings the modes of the sites S, in the order of S, to the front
  o=[odd(dig(k,i)) for i in S]; t=sum(o[a]*before(k,S[a],S) for a in range(4))
  return t+sum(o[a]*o[b] for a in range(4) for b in range(a+1,4) if S[a]>S[b])
def gate(u,S,v):
  k,x=v; x=x*(1-2*(reorder(k,S)&1)); t=sum(dig(k,S[a])<<2*(3-a) for a in range(4)); sh=[2*(n-1-i) for i in S]; rest=k-sum(dig(k,S[a])<<sh[a] for a in range(4)); K=[];X=[]
  new=[sum(int(loc[a,j])<<sh[j] for j in range(4)) for a in range(256)]
  for q in np.unique(Q,axis=0):                                  # one block of equal electron numbers at a time; different blocks give different codes
    B=np.nonzero((Q==q).all(1))[0]; m=np.isin(t,B); r,i=np.unique(rest[m],return_inverse=True); M=np.zeros((len(B),len(r))); M[np.searchsorted(B,t[m]),i]=x[m]; M=u[np.ix_(B,B)]@M
    for a,b in enumerate(B): K.append(r+new[b]); X.append(M[a])
  k=np.concatenate(K); x=np.concatenate(X); m=x!=0; k,x=k[m],x[m]; o=np.argsort(k); k,x=k[o],x[o]; return k,x*(1-2*(reorder(k,S)&1))
def hop(i,s,j,v):                                                # <v| c+_is c_js |v>
  def ann(i,k,x): m=(dig(k,i)>>s&1)==1; k,x=k[m],x[m]; sg=before(k,i)+(dig(k,i)&1 if s else 0); return k-((s+1)<<2*(n-1-i)),x*(1-2*(sg&1))
  (k,x),(l,y)=ann(i,*v),ann(j,*v); p=np.minimum(np.searchsorted(l,k),len(l)-1); return float((x*y[p])[l[p]==k].sum())
def docc(i,v): return float((v[1]**2)[dig(v[0],i)==3].sum())
for Lx,N,copies,size,d in((1,4,3,1.2,3),(2,2,3,.9,3),(2,4,2,1.5,2)):
  state(T+'s.npz',Lx,N,d); u=gates(T+'g.npz',Lx,size); psi=vector(T+'s.npz')[0]; L=4*Lx; n=copies*L; v=(np.zeros(1,np.int64),np.ones(1)); w=np.nonzero(psi)[0]
  for c in range(copies): v=((v[0][:,None]*4**L+w[None]).ravel(),(v[1][:,None]*psi[w][None]).ravel())
  site=lambda c,x,y:c%copies*L+4*x+y; E0=None
  seams=range(copies if copies==3 else 1)                        # three clusters: ring, every term as on the infinite lattice; two clusters: one seam, without the bonds between two seams
  for step in(0,1):
    if step:
      for c in seams:
        for x in range(Lx): v=gate(u[x],[site(c,x,2),site(c,x,3),site(c+1,x,0),site(c+1,x,1)],v)
    p=[0.,0.,0.]
    for c in seams:
      for x in range(Lx):
        S=[site(c,x,2),site(c,x,3),site(c+1,x,0),site(c+1,x,1)]; p[0]+=8*sum(docc(i,v) for i in S)-2*sum(hop(S[a],s,S[a+1],v) for a in range(3) for s in(0,1))
        if copies==3: p[1]-=2*sum(hop(site(c,x,1),s,site(c,x,2),v) for s in(0,1))
        if x<Lx-1: p[2]-=2*sum(hop(i,s,i+4,v) for i in S for s in(0,1))
    if step==0: E0=np.array(p)/len(seams)
  p=np.array(p)/len(seams); r=subprocess.run([sys.executable,H+'check_upper_gates4.py',T+'s.npz',T+'g.npz'],capture_output=True,text=True).stdout.strip().split('\n'); j=json.loads(r[-1]); q=np.array(j['parts'])
  if copies==2: q[1]=0
  print(f'{Lx}x4 cluster, N={N}, {copies} clusters, {len(v[0])} amplitudes, norm {v[1]@v[1]:.12f}\n  without gates {E0}\n  with gates    {p}\n  checker       {q}   largest difference {abs(p-q).max():.1e}   bound minus energy {j["e_upper_float"]*L-sum(j["parts"]):.1e}',flush=True)
  assert abs(p-q).max()<1e-9
# special gates on the stored 8x4 state: identity (check_upper.py) and the rotation of Theorem 1b on the two middle sites (check_upper_seam.py)
au=np.array([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]],float); ad=np.array([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]],float); P=np.diag([1.,-1,-1,1]); I=np.eye(4)
def mode(o,i):
  r=np.eye(1)
  for j in range(4): r=np.kron(r,P if j<i else o if j==i else I)
  return r
c=[[mode(o,i) for o in(au,ad)] for i in range(4)]; one=np.eye(256); nn=lambda i,s:c[i][s].T@c[i][s]
M=sum(nn(i,1-s)@c[i][s].T@c[j][s]@(one-nn(j,1-s)) for i,j in((1,2),(2,1)) for s in(0,1)); K=(M-M.T)/2; p,q=9,100; rot=one+2*p*q/(p*p+q*q)*K+2*p*p/(p*p+q*q)*K@K
run=lambda *a:json.loads(subprocess.run([sys.executable,H+a[0],H+'m84_3e-4.npz',*a[1:]],capture_output=True,text=True).stdout.strip().split('\n')[-1])['e_upper_float']
for name,g,ref in(('identity',one,('check_upper.py',)),('rotation 9/100',rot,('check_upper_seam.py','9','100'))):
  np.savez(T+'g.npz',gates=np.tile(np.rint(g[ri,rj]*2**14).astype(np.int16),(8,1))); a,b=run('check_upper_gates4.py',T+'g.npz'),run(*ref); print(f'8x4 state, {name}: {a:.9f}, {ref[0]}: {b:.9f} (the matrix elements of the gate are rounded to 2^-14)'); assert abs(a-b)<(2e-7 if name=='identity' else 1e-5)
# malformed gate files and state files must be rejected
def rejected(name,state,gates):
  np.savez(T+'b.npz',**gates); np.savez(T+'t.npz',**state); r=subprocess.run([sys.executable,H+'check_upper_gates4.py',T+'t.npz',T+'b.npz'],capture_output=True,text=True); o=r.stdout.strip().split('\n')
  print(f'  {name}: {o[-1][:110]}'); assert r.returncode!=0 and o[-1].startswith('REJECTED') and 'ACCEPTED' not in r.stdout
z={k:v for k,v in np.load(H+'m84_3e-4.npz').items()}; g=np.tile(np.rint(one[ri,rj]*2**14).astype(np.int16),(8,1)); h=g.copy(); h[3]=0; l=g.copy(); l[2,5:900]=9000
for name,st,ga in (('gates in floating point',z,dict(gates=g.astype(float))),('gates as 64-bit integers',z,dict(gates=g.astype(np.int64))),('one column missing',z,dict(gates=g[:7])),('one more column',z,dict(gates=np.vstack([g,g[:1]]))),
  ('one matrix element missing',z,dict(gates=g[:,1:])),('additional array',z,dict(gates=g,more=g)),('wrong name',z,dict(gate=g)),('zero gate',z,dict(gates=h)),('singular gate',z,dict(gates=l)),
  ('state zero',dict(z,body=np.where(z['body']==-128,-128,0).astype(np.int8),big=0*z['big']),dict(gates=g)),('Ly = 3',dict(z,Ly=np.int64(3)),dict(gates=g)),('Ly in floating point',dict(z,Ly=np.float64(4)),dict(gates=g)),('Lx = 7',dict(z,Lx=np.int64(7)),dict(gates=g[:7])),('N = 27',dict(z,N=np.int64(27)),dict(gates=g)),
  ('state data truncated',dict(z,body=z['body'][:-1]),dict(gates=g)),('repeated block',dict(z,rec=np.vstack([z['rec'],z['rec'][-1:]])),dict(gates=g)),('exponents 127',dict(z,exps=np.full_like(z['exps'],127)),dict(gates=g))): rejected(name,st,ga)
print('all comparisons passed, all malformed files rejected')
