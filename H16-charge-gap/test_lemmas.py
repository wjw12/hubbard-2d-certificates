"""Floating-point sanity checks of Lemmas 1, 3 and 5 by exact diagonalization of small graphs.  They are not part of the proof.
Lemma 1: arbitrary graphs and complex hopping of any modulus.  Lemmas 3 and 5: graphs without triangles, hopping of modulus 1.
usage: python3 test_lemmas.py     (numpy and scipy; about 3 minutes)"""
import os
os.environ['OMP_NUM_THREADS']='1'
import itertools, sys
import numpy as np
from scipy.linalg import expm
def fock(V,edges,t,u,nu):
    """Fock space of V sites: H - nu Qc, the bond operators T_e, the occupations n_x of the basis states"""
    dim=1<<(2*V)
    def hop(i,j):                                       # c+_i c_j
        A=np.zeros((dim,dim),complex)
        for s in range(dim):
            if not (s>>j)&1: continue
            s1=s^(1<<j); sg=(-1)**bin(s1&((1<<j)-1)).count('1')
            if (s1>>i)&1: continue
            A[s1|(1<<i),s]+=sg*(-1)**bin(s1&((1<<i)-1)).count('1')
        return A
    T={}
    for (i,j),c in zip(edges,t):
        A=sum(c*hop(2*i+a,2*j+a) for a in (0,1)); T[i,j]=T[j,i]=A+A.conj().T
    n=np.array([[((s>>(2*i))&1)+((s>>(2*i+1))&1) for i in range(V)] for s in range(dim)])
    H=np.diag(u*((n-1)**2).sum(1)-nu*(n-1).sum(1)).astype(complex)-sum((T[e] for e in edges),np.zeros((dim,dim)))
    return H,T,n
def chain_operator(V,edges,H,T,n,sign):
    """L_+ (sign=1) or L_- (sign=-1), the map J, the chains and their blocks"""
    dim=len(H); adj={(i,j) for i,j in edges}|{(j,i) for i,j in edges}
    X_=[c for m in range(1,V+1,2) for c in itertools.permutations(range(V),m)]; idx={}; N=0
    for X in X_:
        ok=np.ones(dim,bool)
        for j,x in enumerate(X): ok&=n[:,x]-1==(sign if j%2==0 else -sign)
        ids=np.nonzero(ok)[0]; idx[X]=(N,ids); N+=len(ids)
    L=np.zeros((N,N),complex); J=np.zeros((N,dim))
    for X in X_:
        o,ids=idx[X]; L[o:o+len(ids),o:o+len(ids)]+=H[np.ix_(ids,ids)]
        if len(X)==1: J[np.arange(o,o+len(ids)),ids]=1
        def add(Y,e): p,jd=idx[Y]; L[p:p+len(jd),o:o+len(ids)]-=T[e][np.ix_(jd,ids)]
        free=[y for y in range(V) if y not in X]
        for j,x in enumerate(X):
            for y in free:
                if (x,y) in adj: add(X[:j]+(y,)+X[j+1:],(x,y))                    # hop
        for j in range(0,len(X)-1,2):
            if (X[j],X[j+1]) in adj: add(X[:j]+X[j+2:],(X[j],X[j+1]))             # cap
        for j in range(0,len(X),2):
            for b in free:
                for a in free:
                    if (a,b) in adj: add(X[:j+1]+(b,a)+X[j+1:],(a,b))             # cup
    return L,J,X_,idx
def lemma1(V,edges,t,u,nu,beta):
    H,T,n=fock(V,edges,t,u,nu); w,R=np.linalg.eigh(H); lhs=np.diag((n-1).sum(1))@((R*np.exp(-beta*w))@R.conj().T); rhs=0
    for sg in (1,-1): L,J,_,_=chain_operator(V,edges,H,T,n,sg); rhs=rhs+sg*J.T@expm(-beta*L)@J
    return abs(lhs-rhs).max()/abs(lhs).max()
kap=lambda u:2*u+6**.5
g_=lambda u:((kap(u)**2+16)**.5-kap(u))/8
def lemma3(V,edges,t,u,nu):
    """smallest value of E_nu(Lambda minus S) - E_nu(Lambda) - g * (number of edges touching S)"""
    def E(R):
        if not R: return 0.
        k=[(R.index(a),R.index(b),c) for (a,b),c in zip(edges,t) if a in R and b in R]
        return np.linalg.eigvalsh(fock(len(R),[(a,b) for a,b,_ in k],[c for _,_,c in k],u,nu)[0])[0]
    E0=E(list(range(V)))
    return min(E([x for x in range(V) if x not in S])-E0-g_(u)*sum(a in S or b in S for a,b in edges) for k in range(1,V+1) for S in itertools.combinations(range(V),k))
def lemma5(V,edges,t,u,nu,rng):
    """(min spec Re(w L_+ w^-1) + nu - E_nu,  lower bound from the cost function), random positive r"""
    H,T,n=fock(V,edges,t,u,nu); E0=np.linalg.eigvalsh(H)[0]; L,J,X_,idx=chain_operator(V,edges,H,T,n,1); adj={(i,j) for i,j in edges}|{(j,i) for i,j in edges}
    r={X:np.exp(rng.normal(0,.05))*np.prod([.12 if (X[i],X[i+1]) in adj else .05 for i in range(1,len(X)-1,2)]) for X in X_}
    w=np.zeros(len(L))
    for X in X_: o,ids=idx[X]; w[o:o+len(ids)]=np.sqrt(r[X[::-1]]/r[X])
    A=w[:,None]*L/w[None,:]; lam=np.linalg.eigvalsh((A+A.conj().T)/2)[0]
    def cost(X):
        c=u*len(X)+g_(u)*sum(a in X or b in X for a,b in edges); free=[y for y in range(V) if y not in X]
        c-=sum(r[X[:j]+(y,)+X[j+1:]] for j,x in enumerate(X) for y in free if (x,y) in adj)/r[X]
        c-=2**.5*sum(r[X[:j]+X[j+2:]] for j in range(1,len(X)-1,2) if (X[j],X[j+1]) in adj)/r[X]
        for j in range(0,len(X),2):
            for b in free:
                q=[r[X[:j]+(a,b)+X[j:]] for a in free if (a,b) in adj]
                if q: c-=2**.5*(sum(q)+max(q))/2/r[X]
        return c
    return lam+nu-E0,min((cost(X)+cost(X[::-1]))/2 for X in X_)
if __name__=='__main__':
    rng=np.random.default_rng(1); ok=True
    ring=[(0,1),(1,2),(2,3),(0,3)]; phase=lambda m:np.exp(1j*rng.uniform(0,6.28,m))
    for name,V,ed in (('dimer',2,ring[:1]),('3-site path',3,ring[:2]),('triangle',3,[(0,1),(1,2),(0,2)]),('4-ring',4,ring),('K4',4,ring+[(0,2),(1,3)])):
        e=max(lemma1(V,ed,phase(len(ed))*rng.uniform(.5,1.5,len(ed)),u,nu,b) for u,nu,b in ((2.,.3,1.),(1.5,-.4,2.))); ok&=e<1e-11
        print(f'Lemma 1, {name}: largest relative deviation {e:.1e}',flush=True)
    for name,V,ed in (('4-site path',4,ring[:3]),('4-ring',4,ring),('K_{2,3}',5,[(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)])):
        for u,nu,t in ((2.,0.,np.ones(len(ed))),(6.,0.,phase(len(ed))),(2.,.7,phase(len(ed))),(6.,3.,phase(len(ed))),(6.,-5.,phase(len(ed)))):
            a=lemma3(V,ed,t,u,nu); lam,c=lemma5(V,ed,t,u,nu,rng); ok&=a>=-1e-10 and lam>=c-1e-9
            print(f'{name}, U = {2*u}, nu = {nu}: Lemma 3 smallest slack {a:.4f};  Lemma 5: exact {lam:.4f} >= bound {c:.4f}',flush=True)
    print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
