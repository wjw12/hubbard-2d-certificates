# Independent test of the operator algebra in check_sos.py: for a quasi-free state (Fermi function on a 48x48 torus, density n) the
# expectation of O_i^+ g(O_j) is computed (a) by Wick's theorem for the state on the ordered product, without normal ordering, and
# (b) from the monomials produced by check_sos.py.   usage: test_sos_algebra.py cert.npz npairs [full]
import os,sys,runpy,json,numpy as np
cert,npairs,FULL=sys.argv[1],int(sys.argv[2]),len(sys.argv)>3; sys.argv=['check_sos.py',cert]; g=runpy.run_path(os.path.dirname(os.path.abspath(__file__))+'/check_sos.py'); z=np.load(cert); meta=json.loads(bytes(z['meta']).decode()); ops=json.loads(bytes(z['ops']).decode())
n=float(g['n']); L=48; k=2*np.pi*np.arange(L)/L; e=-2*(np.cos(k)[:,None]+np.cos(k)[None,:])
f=lambda mu:1/(np.exp((e-mu)/.4)+1); lo,hi=-9,9
for _ in range(80):
  m=(lo+hi)/2; lo,hi=(m,hi) if f(m).mean()<n/2 else (lo,m)
corr=np.fft.ifft2(f(lo)).real                                           # <c+_0 c_d>
def two(a,b):
  if a[0]==b[0] or a[1]!=b[1]: return 0.
  v=corr[(b[2]-a[2])%L,(b[3]-a[3])%L]; return v if a[0]==0 else float(a[2:]==b[2:])-v
def pf(m):
  if not m: return 1.
  s=0.
  for j in range(1,len(m)):
    t=two(m[0],m[j])
    if t: s+=(-1)**(j-1)*t*pf(m[1:j]+m[j+1:])
  return s
G=g['G'].tolist(); act=lambda h,m:tuple((o[0],o[1],G[h][0]*o[2]+G[h][1]*o[3],G[h][2]*o[2]+G[h][3]*o[3]) for o in m); adj=lambda m:tuple((1-o[0],*o[1:]) for o in m[::-1])
b=np.zeros(16,np.int64)
def mono_val(key):
  k_=g['decode'](key[0],b); P=[(0,o&1,o>>6,(o>>1)&31) for o in b[:k_].tolist()]; l_=g['decode'](key[1],b); Q=[(1,o&1,o>>6,(o>>1)&31) for o in b[:l_].tolist()]; return pf(tuple(P+Q))
rng=np.random.default_rng(0); worst=0; big=0
for t in range(npairs):
  B=meta['blocks'][rng.integers(len(meta['blocks']))]; i,j=rng.choice(B['ops'],2); h=int(rng.integers(8)); Oi,Oj=ops[B['sector']][i],ops[B['sector']][j]
  a=sum(ca*cb*pf(adj(tuple(map(tuple,ma)))+act(h,tuple(map(tuple,mb)))) for ca,ma in Oi for cb,mb in Oj)
  tab=np.zeros((1<<12,4),np.int64); cnt=np.zeros(1,np.int64)
  for ca,ma in Oi:
    P1,Q1=g['mono'](adj(ma))
    for cb,mb in Oj: P2,Q2=g['mono'](act(h,mb)); assert g['mul'](tab,cnt,g['arr'](P1),len(P1),g['arr'](Q1),len(Q1),g['arr'](P2),len(P2),g['arr'](Q2),len(Q2),0,ca*cb)==0
  u=tab[tab[:,0]!=0]; s=0.
  for x in u.tolist():
    p,q,sg=g['canon'](x[0],x[1],g['G'])
    if sg: s+=sg*x[3]*mono_val((p,q))
    else: assert abs(mono_val((x[0],x[1])))<1e-12
  worst=max(worst,abs(a-s)); big=max(big,abs(a))
print(f'{npairs} random products: largest |value| {big:.3f}, largest difference {worst:.2e}'); assert worst<1e-10
# relations of the spin rotation group and the final inequality in this state
worst=max(abs(sum(v*mono_val(q) for q,v in r.items())) for r in g['rel'][:3000]); print(f'spin relations: largest violation {worst:.2e}'); assert worst<1e-10
E0=-8*corr[1,0]+g['U']*n*n/4; rhs=float(g['r1'])+float(g['rn'])*n/2+sum(float(v)/2**60*mono_val(q) for q,v in g['final'].items())
print(f'energy of the quasi-free state {E0:.6f}; residual functional {rhs:.6f}; certified bound {float(g["e"]):.6f}')
if FULL:
  # the whole identity (2) of proof.md in this state: energy = squares + multipliers x commutators + residual
  from functools import lru_cache
  pfc=lru_cache(None)(pf); tot=0.
  for q,B in enumerate(meta['blocks']):
    R=z[f'R{q}']/2.**30; X=R.T@R; O=[[(c,tuple(map(tuple,m))) for c,m in ops[B['sector']][i]] for i in B['ops']]; A=[[(c,adj(m)) for c,m in p] for p in O]; M=np.zeros(X.shape)
    for j in range(len(O)):
      gj=[(ch*c,act(h,m)) for h,ch in B['H'] for c,m in O[j]]
      for i in range(j+1): M[i,j]=M[j,i]=sum(ca*cb*pfc(ma+mb) for ca,ma in A[i] for cb,mb in gj)
    assert np.linalg.eigvalsh(M)[0]>-1e-10; tot+=(X*M).sum()
  com=0.; U=g['U']
  for m,v in json.loads(bytes(z['lam']).decode()):
    m=tuple(map(tuple,m)); xs={o[2:] for o in m}; reg={(x+a,y+b_) for x,y in xs for a in(-1,0,1) for b_ in(-1,0,1)}; s=0.
    for x,y in reg:
      for w in((x+1,y),(x,y+1)):
        if w in reg:
          for sp in(0,1):
            for a,b_ in(((x,y),w),(w,(x,y))): h=((0,sp,*a),(1,sp,*b_)); s-=pf(h+m)-pf(m+h)
      h=((0,0,x,y),(1,0,x,y),(0,1,x,y),(1,1,x,y)); s+=U*(pf(h+m)-pf(m+h))
    com+=v/2.**30*s
  print(f'full identity: energy {E0:.9f} = squares {tot:.9f} + commutators {com:.9f} + residual {rhs:.9f}; difference {E0-tot-com-rhs:.2e}'); assert abs(E0-tot-com-rhs)<1e-7
