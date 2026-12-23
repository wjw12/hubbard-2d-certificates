#!/usr/bin/env python3
"""Test of the exact checker on states with known moments: random translation-invariant quasi-free states with d-wave pairing (real, singlet).
The left side of the identity of a certificate, h - lambda F - S - H + mu C, is evaluated term by term as expectation values of the raw,
unordered operator strings (Pfaffians of two-point functions; no normal ordering, no canonical forms).  The right side is the reduced polynomial of
the checker.  Both must agree for every such state.  usage: test_gauss.py cert.npz [cert2.npz middle.npz]"""
import sys,os,json,time,numpy as np,numba as nb
from fractions import Fraction as F
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import check_ceiling as cc
G=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]; GA=np.array(G,np.int64)
W=40                                                             # table of two-point functions for |r| < W
def state(seed,pair=1.):
  r=np.random.default_rng(seed); L=128; k=2*np.pi*np.arange(L)/L; kx,ky=np.meshgrid(k,k,indexing='ij'); C=np.cos
  e=-2*(C(kx)+C(ky))+r.normal()*C(kx)*C(ky)+.5*r.normal()*(C(2*kx)+C(2*ky))-r.uniform(-1,1); d=pair*(r.uniform(.2,1.5)*(C(kx)-C(ky))+.5*r.normal()*(C(2*kx)-C(2*ky))); E=np.sqrt(e*e+d*d); T=np.tanh(E/r.uniform(.1,2)); n=.5*(1-e/E*T); f=.5*d/E*T
  nr=np.fft.ifft2(n).real; fr=np.fft.ifft2(f).real; ix=np.arange(-W,W+1)%L; return nr[np.ix_(ix,ix)],fr[np.ix_(ix,ix)]
@nb.njit
def two(a,b,n,f):                                                # <a b>, operator = (type 0 creation / 1 annihilation, spin, x, y)
  dx=b[2]-a[2]+W; dy=b[3]-a[3]+W
  if a[0]!=b[0]:
    if a[1]!=b[1]: return 0.
    return n[dx,dy] if a[0]==0 else (1. if dx==W and dy==W else 0.)-n[dx,dy]
  if a[1]==b[1]: return 0.
  s=1. if a[1]==0 else -1.
  return s*f[dx,dy]*(1. if a[0]==1 else -1.)
@nb.njit
def pf(M,ix,k):
  if k==0: return 1.
  if k==2: return M[ix[0],ix[1]]
  s=0.; sub=np.empty(k-2,np.int64)
  for j in range(1,k):
    v=M[ix[0],ix[j]]
    if v==0.: continue
    p=0
    for i in range(1,k):
      if i!=j: sub[p]=ix[i]; p+=1
    s+=(v if j%2 else -v)*pf(M,sub,k-2)
  return s
@nb.njit
def ev(S,k,n,f):                                                 # expectation of the operator string S[0..k-1]
  if k%2: return 0.
  M=np.zeros((k,k))
  for i in range(k):
    for j in range(i+1,k): M[i,j]=two(S[i],S[j],n,f)
  return pf(M,np.arange(k),k)
def pack(ps):                                                    # polynomials -> arrays
  ptr=[0];co=[];ln=[];op=[]
  for p in ps:
    for c,m in p: co.append(c);ln.append(len(m));op.append(list(m)+[(0,0,0,0)]*(12-len(m)))
    ptr.append(len(co))
  return np.array(ptr),np.array(co,float),np.array(ln),np.array(op,np.int64).reshape(-1,12,4)
@nb.njit
def block(A,B,X,wt,ch,GA,gs,n,f):                                # sum_ij X_ij wt_j sum_g ch[j,g] <O_i^+ g(O2_j)>
  p1,c1,l1,o1=A; p2,c2,l2,o2=B; S=np.zeros((24,4),np.int64); t=0.
  for i in range(len(p1)-1):
    for a in range(p1[i],p1[i+1]):
      k=l1[a]
      for x in range(k): S[x]=o1[a,k-1-x]; S[x,0]=1-S[x,0]
      for j in range(len(p2)-1):
        w=X[i,j]*wt[j]
        if w==0.: continue
        for b in range(p2[j],p2[j+1]):
          for q in range(len(gs)):
            g=GA[gs[q]]
            for x in range(l2[b]):
              o=o2[b,x]; S[k+x,0]=o[0];S[k+x,1]=o[1];S[k+x,2]=g[0]*o[2]+g[1]*o[3];S[k+x,3]=g[2]*o[2]+g[3]*o[3]
            t+=w*c1[a]*c2[b]*ch[j,q]*ev(S,k+l2[b],n,f)
  return t
def commutator(p,U):                                             # [H,p] as raw strings
  o=[]
  for c,m in p:
    S={tuple(x[2:]) for x in m}; bonds={(a,b) for x in S for d in((1,0),(-1,0),(0,1),(0,-1)) for y in[(x[0]+d[0],x[1]+d[1])] for a,b in((x,y),(y,x))}
    for a,b in bonds:
      for s in(0,1): h=[(0,s,*a),(1,s,*b)]; o+=[(-c,h+list(m)),(c,list(m)+h)]
    for x in S: h=[(0,0,*x),(1,0,*x),(0,1,*x),(1,1,*x)]; o+=[(c*U,h+list(m)),(-c*U,list(m)+h)]
  return o
q=lambda m:sum(1-2*x[0] for x in m)
def parts(name,states):
  """expectations of S, H, C of a certificate in each state"""
  z=np.load(name); T=lambda k:json.loads(z[k].tobytes()); meta=T('meta'); ops=T('ops'); U=meta['U']; out=np.zeros((len(states),3))
  for i,b in enumerate(meta['blocks']):
    O=[[(c,[tuple(x) for x in m]) for c,m in ops[b['sector']][k]] for k in b['ops']]; R=z[f'R{i}']/2.**30; X=R.T@R; qs=[q(p[0][1]) for p in O]; gs=np.array([g for g,c in b['H']])
    ch=np.array([[c*((1 if g<4 else -1) if ((k-qs[0])//2)%2 else 1) for g,c in b['H']] for k in qs],float); A=pack(O); o1=np.ones(len(O))
    for s,(n,f) in enumerate(states):
      if b['kind']==0: out[s,0]+=block(A,A,X,o1,ch,GA,gs,n,f)
      else: out[s,1]+=block(A,pack([commutator(p,U) for p in O]),X,o1,ch,GA,gs,n,f); out[s,2]+=block(A,A,X,np.array(qs,float),ch,GA,gs,n,f)
  for m,l in T('lam'):
    l/=2.**30; m=[tuple(x) for x in m]; cm=commutator([(1,m)],U)
    for s,(n,f) in enumerate(states):
      E=lambda p:sum(c*ev(np.array(m_,np.int64),len(m_),n,f) for c,m_ in p); out[s,1]+=l*E(cm); out[s,2]+=l*q(m)*E([(1,m)])
  return out,float(F(meta['mu'])),float(F(meta['lam'])),U
def reduced(c,n,f):
  """right side: the checker's polynomial r_1 + r_n n_up + sum r_m m"""
  r1,rn,fin=c['reduced']; t=float(r1)+float(rn)*n[W,W]; l=float(r1)+float(rn)*n[W,W]; buf=np.zeros(16,np.int64)
  for (a,b),v in fin.items():
    k=cc.decode(a,buf); P=buf[:k].tolist(); k=cc.decode(b,buf); Q=buf[:k].tolist(); S=[(0,o&1,o>>6,(o>>1)&31) for o in P]+[(1,o&1,o>>6,(o>>1)&31) for o in Q]
    x=ev(np.array(S,np.int64),len(S),n,f); bd=1. if a==b else .5; assert abs(x)<=bd+1e-12,'monomial bound violated'; t+=float(v)/2.**60*x; l-=abs(float(v))/2.**60*bd
  return t,l
if __name__=='__main__':
  st=[state(s) for s in range(4)]+[state(9,0.)]; f=sys.argv[1:]; P=[parts(x,st) for x in f]; U=P[0][3]; e=lambda n,f_:-8*n[W+1,W]+U*(n[W,W]**2+f_[W,W]**2)
  c=[cc.certificate(x,U) for x in f[:2]]; c+= [cc.certificate(f[2],U,(c[0],c[1]))] if len(f)>2 else []; bad=0
  for i,x in enumerate(f):
    for s,(n,g) in enumerate(st):
      S,H,C=P[i][0][s]; mu,lam=P[i][1:3]
      if i<2: H_,C_=H,mu*C
      else: H_=(P[0][0][s,1]+P[1][0][s,1])/2+H; C_=(P[1][1]*P[0][0][s,2]+P[0][1]*P[1][0][s,2])/2
      lhs=e(n,g)-lam*g[W+1,W]-S-H_+C_; rhs,low=reduced(c[i],n,g); d=2*n[W,W]-.875; ok=abs(lhs-rhs)<1e-7*(1+abs(S)+abs(H_)+abs(C_)) and S>=-1e-9; bad+=not ok
      print(f"{x} state {s}: n={2*n[W,W]:.4f} F={g[W+1,W]:+.4f} e={e(n,g):+.4f} <S>={S:.5f} <H>={H_:+.5f} mu<C>={C_:+.5f} left {lhs:+.10f} right {rhs:+.10f} {'ok' if ok else 'DIFFERENT'}; left+<S>-(c+nu d)={lhs+S-float(c[i]['c'])-float(c[i]['nu'])*d:.4f}>=0")
  print('PASS' if not bad else f'FAIL {bad}'); sys.exit(bad>0)
