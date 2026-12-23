"""Floating-point tests of Sections 6 and 7 of proof.md (not part of the proof).  usage: python3 test_links.py [seed]   (numpy; about 3 minutes)
1. Lemma 8, and the claim in the proof of Lemma 9: smallest eigenvalue of the quadratic form for random weights.
2. Lemma 9 on small graphs: the exact lowest eigenvalue of the chain operator against the bound from the cost function.
   (Delta > 0 for two chains only; test_delta.py tests Lemma 9 with Delta > 0.)
3. Proposition 11: cost(X) computed directly from the definition of r for cert_c.json, for random chains on Z^2 and on tori, against D_1."""
import os
os.environ['OMP_NUM_THREADS']='1'
import itertools, sys
import numpy as np
import test_lemmas as tl
from check_links import load
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 5); ok=True; s2=2**.5
def Delta(l,Q):
    a,b=Q/(1+2*Q),Q/2/(1-Q); s=sum(l); c=[abs(l[0]+l[k]-(s-l[0]-l[k])) for k in (1,2,3)]
    return max(0,(a+b)/3*(s+sum(c)-min(c))-a*s)
def v(w,t):                                             # w: weights of all leaves
    return (sum(max(x,t) for x in w)+max(max(w)-t,0))/2 if len(w)==3 else (sum(w)+max(w,default=0))/2
P=np.zeros((4,4,16,16))                                 # singlet projectors (1 - swap)/2 of four spins
for i,j in itertools.permutations(range(4),2):
    for s in range(16): a,b=(s>>i)&1,(s>>j)&1; P[i,j,s,s]+=.5; P[i,j,s^((a^b)<<i)^((a^b)<<j),s]-=.5
I=np.eye(16); R=[sum(P[e,f] for f in range(4) if f!=e) for e in range(4)]
def h(M): w,V=np.linalg.eigh(M); return (V*(w/(1+2*w)))@V.T
lo,tight,form=9,9,9
for k in range(400):
    Q=rng.choice([.05,.14,.3,.5]); q=Q*rng.choice([1,rng.random()]); lam=np.exp(rng.normal(0,rng.choice([.1,1,2]),4)); rho=np.exp(rng.normal(0,1,4)); D=Delta(lam,Q)
    x=np.linalg.eigvalsh(sum(lam[e]*h(q*(1.5*I-R[e])) for e in range(4)))[0]+D; lo=min(lo,x)
    if q==Q and D>0: tight=min(tight,x/D)
    M=np.zeros((80,80)); M[:16,:16]=(lam.sum()/4+D/2)*I
    for e in range(4):
        t=q*rho[e]; w=np.zeros(4); o=[f for f in range(4) if f!=e]; w[o]=t*np.exp(rng.normal(0,1,3))*rng.choice([0,1],3,p=[.2,.8]); B=slice(16*e+16,16*e+32)
        M[B,B]=(rho[e]/4+v(list(w[o]),t)/2)*I-sum(w[f]*P[e,f] for f in o)/2; M[:16,B]=M[B,:16]=-(lam[e]*rho[e])**.5/4*I
    form=min(form,np.linalg.eigvalsh(M)[0])
ok&=lo>-1e-12 and form>-1e-12; print(f'Lemma 8: smallest eigenvalue + Delta = {lo:.2e} (relative to Delta {tight:.2e});  claim in Lemma 9: smallest eigenvalue {form:.2e}',flush=True)
def lemma9(V,edges,t,u,nu,Q,spread,skew):
    H,T,n=tl.fock(V,edges,t,u,nu); E0=np.linalg.eigvalsh(H)[0]; L,J,X_,idx=tl.chain_operator(V,edges,H,T,n,1); adj={(i,j) for i,j in edges}|{(j,i) for i,j in edges}; nbr=[[y for y in range(V) if (x,y) in adj] for x in range(V)]
    r={X:np.exp(rng.normal(0,spread))*np.prod([.12 if (X[i],X[i+1]) in adj else .05 for i in range(1,len(X)-1,2)]) for X in X_}; r[1,]*=skew; Qx={(X,x):Q*rng.random()**.3 for X in X_ for x in X}; w=np.zeros(len(L))
    for X in X_: o,ids=idx[X]; w[o:o+len(ids)]=np.sqrt(r[X[::-1]]/r[X])
    A=w[:,None]*L/w[None,:]; lam=np.linalg.eigvalsh((A+A.conj().T)/2)[0]; used=0
    def cost(X):
        nonlocal used
        c=u*len(X)+tl.g_(u)*sum(a in X or b in X for a,b in edges)
        c-=s2*sum(r[X[:j]+X[j+2:]] for j in range(1,len(X)-1,2) if (X[j],X[j+1]) in adj)/r[X]; stars={}
        for j in range(0,len(X),2):                     # insertion before X[j]; centre: a if a is next to X[j-1], otherwise b
            for a,b in adj:
                if a not in X and b not in X:
                    y=j>0 and (a,X[j-1]) in adj; k,leaf=((j-1,a),b) if y else ((j,b),a); st=stars.setdefault(k,{}); st[leaf]=st.get(leaf,0)+s2*r[X[:j]+(a,b)+X[j:]]/r[X]
        for j,x in enumerate(X):
            l=[]
            for y in nbr[x]:
                if y in X: continue
                X1=X[:j]+(y,)+X[j+1:]; l.append(r[X1]/r[X]); z=stars.pop((j,y),{}); lv=[z.get(c_,0.) for c_ in nbr[y] if c_ not in X]; c-=l[-1]+v(lv,Qx[X1,y]*l[-1])
            if len(l)==4: d=Delta(l,Q); used+=d>0; c-=d
        return c-sum((sum(z.values())+max(z.values()))/2 for z in stars.values())
    c=min((cost(X)+cost(X[::-1]))/2 for X in X_); return lam+nu-E0,c,used
ring=[(0,1),(1,2),(2,3),(0,3)]
for name,V,ed in (('4-site path',4,ring[:3]),('4-ring',4,ring),('K_{2,3}',5,[(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)]),('K_{1,4}',5,[(0,1),(0,2),(0,3),(0,4)])):
    for u,nu,Q,sp,skew in ((2.,.3,.3,.05,1),(6.,-2.,.14,.05,1),(6.,.5,.4,.5,1))+((6.,.5,.4,.05,3),(6.,1.,.14,.05,2.5))*(name=='K_{1,4}'):   # skew: unequal hop ratios, so that Delta > 0
        lam,c,used=lemma9(V,ed,np.exp(1j*rng.uniform(0,6.28,len(ed))),u,nu,Q,sp,skew); ok&=lam>=c-1e-9; print(f'Lemma 9 with Q = {Q}, {name}, U = {2*u}: exact {lam:.4f} >= bound {c:.4f}  (Delta > 0 for {used} chains)',flush=True)
# Proposition 11
U,D,C,Q,R0,RB,RA,W,BM,t,G,Ph=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cert_c.json')); u=float(U)/2; g=tl.g_(u); f=u+4*g; Q,C,D=float(Q),float(C),float(D)
nb=(2*RB+1)**2+1; na=(2*RA+1)**2; G=np.array(G).reshape(nb,na,nb)/2**24
Rm=24; bt=np.zeros((2*Rm+1,2*Rm+1))
for i in range(-Rm,Rm+1):
    for j in range(-Rm,Rm+1):
        if i or j: a,b=max(abs(i),abs(j)),min(abs(i),abs(j)); bt[i+Rm,j+Rm]=float(t[a,b]) if a<=R0 else C/(i*i+j*j)**2
beta=lambda B:bt[B[0]+Rm,B[1]+Rm] if max(abs(B[0]),abs(B[1]))<=Rm else C/(B[0]**2+B[1]**2)**2
ib=lambda B:(B[0]+RB)*(2*RB+1)+B[1]+RB if max(abs(B[0]),abs(B[1]))<=RB else nb-1
def link(l,A,r): return G[l,(A[0]+RA)*(2*RA+1)+A[1]+RA,r] if max(abs(A[0]),abs(A[1]))<=RA else 1.
sub=lambda a,b:(a[0]-b[0],a[1]-b[1]); E4=((1,0),(-1,0),(0,1),(0,-1)); add=lambda a,b:(a[0]+b[0],a[1]+b[1])
mb=lambda B:min(beta(C_) for C_ in [B]+[add(B,e) for e in E4] if C_!=(0,0))
def cost(X,L):
    """cost(X) of Lemma 9 from the definition; L = None: Z^2, insertions within distance Rins of the two ends; L: torus, all insertions, 9 or 25 lifts of each pair vector"""
    if L is None: lifts=lambda B:[B]; rep=lambda A:A; mod=lambda x:x
    else:
        mod=lambda x:(x[0]%L,x[1]%L); cc=lambda v:(v+L//2)%L-L//2; rep=lambda A:(cc(A[0]),cc(A[1])); n=2 if L==4 else 1; sh=[(i*L,j*L) for i in range(-n,n+1) for j in range(-n,n+1)]; lifts=lambda B:[add(rep(B),s) for s in sh if add(rep(B),s)!=(0,0)]
    def r(Y,mark=None):                                 # sum over the lifts by a transfer matrix; mark = i: the factor of the pair (Y[i],Y[i+1]) is m instead of beta
        z={nb-1:1.}
        for i in range(1,len(Y),2):
            A=rep(sub(Y[i],Y[i-1])); n={}
            for B in lifts(sub(Y[i+1],Y[i])):
                k=ib(B); n[k]=n.get(k,0)+(mb if i==mark else beta)(B)*sum(x*link(l,A,k) for l,x in z.items())
            z=n
        return sum(z.values())
    occ=set(X); r0=r(X); nbr=lambda x:[mod(add(x,e)) for e in E4]
    c=f*len(X)-g*sum(y in occ for x in X for y in nbr(x))/2
    for i in range(1,len(X),2):
        if X[i+1] in nbr(X[i]): c-=s2*r(X[:i]+X[i+2:])/r0
    stars={}
    for j in range(0,len(X),2):
        z=X[j]; y=X[j-1] if j else None
        if L is None: cen=[z]+([y] if j else []); A_=sorted({add(p,(i,k)) for p in cen for i in range(-Rins,Rins+1) for k in range(-Rins,Rins+1)}-occ)
        else: A_=[(i,k) for i in range(L) for k in range(L) if (i,k) not in occ]
        for a in A_:
            for b in nbr(a):
                if b in occ: continue
                w=s2*r(X[:j]+(a,b)+X[j:])/r0
                if j and y in nbr(a): k,leaf=(j-1,a),b
                elif not j or z in nbr(b): k,leaf=(j,b),a
                else: d=lambda p,s:min(B[0]**2+B[1]**2 for B in lifts(sub(p,s))); k,leaf=((j-1,a),b) if d(a,y)<=d(z,b) else ((j,b),a)
                st=stars.setdefault(k,{}); st[leaf]=st.get(leaf,0)+w
    for j,x in enumerate(X):
        l=[]
        for y in nbr(x):
            if y in occ: continue
            X1=X[:j]+(y,)+X[j+1:]; l.append(r(X1)/r0); z=stars.pop((j,y),{}); T=Q*(r(X1,(j-1)//2*2+1) if j else r(X1))/r0; c-=l[-1]+v([z.get(e,0.) for e in nbr(y) if e not in occ],T)
        if len(l)==4: c-=Delta(l,Q)
    return c-sum((sum(z.values())+max(z.values()))/2 for z in stars.values())
def chain(m,L,step):
    X=[(0,0)]
    while len(X)<2*m+1:
        x=add(X[-1],(int(rng.integers(-step,step+1)),int(rng.integers(-step,step+1)))); x=x if L is None else (x[0]%L,x[1]%L)
        if x not in X: X.append(x)
    return tuple(X)
for L,num,ms in ((None,60,(0,1,1,2,2)),(4,40,(0,1,2,3)),(5,30,(1,2,3)),(7,12,(1,2))):
    Rins=5; lo=(9,None)
    for k in range(num): X=chain(ms[k%len(ms)],L,1+k%3); lo=min(lo,(cost(X,L),X))
    good=lo[0]>=D; ok&=good; print(f'Proposition 11, {"Z^2 (insertions near the ends)" if L is None else f"torus L = {L}"}: smallest cost of {num} random chains {lo[0]:.4f} >= D_1 = {D:.4f}, at {lo[1]}',flush=True)
print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
