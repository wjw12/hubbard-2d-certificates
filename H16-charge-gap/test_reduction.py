"""Test of Proposition 11 and of the reduction in Section 8 (floating point, not part of the proof).   usage: python3 test_reduction.py [seed] [scale]   (numpy, numba; scale multiplies the number of cases)
It uses cert_c.json, but no code of check_links.py and ctx.c.

A. Tori L = 4,...,7. For a chain X, cost(X) of Lemma 9 is computed directly: all moves on the torus, r(X) with the lifts summed up to |B| < 400, the weight of each inserted pair
   (a,b) divided between the stars with centre a and centre b as in the proof of Proposition 11. It is compared with the lower bound that Sections 7 and 8 give for this chain,
       low(X) = D_1 + (1/r(X)) sum over the lifts of X of (product of the factors) * [ slack of (C2)/G_1 + sum over the pairs i of (slack of pair i) ],
   where the slack of pair i is: left side - right side of (C1), divided by rho, in the reduced form of Section 8 (window W and I_out) if |B_i|_inf <= BM, and the left side of (2), divided by beta,
   if BM < |B_i|_inf <= 40; lifts with a longer B_i are dropped (their slack is >= 0). Claim: cost(X) >= low(X) for every chain, whatever the signs of the slacks are.
   (The first rule for the stars is used for all pairs. The certificate promises a positive slack only for one of the two rules, so low(X) < D_1 would not be an error.)
B. Z^2, random B and contexts: the reduced slack must not be larger than the slack of (C1) with all stars |c|_inf <= 14 computed directly (|B|_inf <= BM: window; BM < |B|_inf <= 60: inequality (2)).
C. |B|_inf > N: the left side of (2), computed directly, must not be smaller than the bound of check.py for this region (0.122 after division by beta)."""
import json,os,sys,math
os.environ['OMP_NUM_THREADS']='1'
from fractions import Fraction as F
import numpy as np, numba as nb
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cert_c.json')))
U,D,C,Q=(float(F(J[k])) for k in ('U','D','C','Q')); RB,W,BM,R0=J['RB'],J['W'],J['BM'],J['R0']; BOX=125; WB=14
u=U/2; kap=2*u+math.sqrt(6); Gam=(math.sqrt(kap*kap+16)-kap)/2; f=u+Gam; g=Gam/4; s2=math.sqrt(2)
OFF=1100; xs=np.arange(-OFF,OFF+1); r2=(xs[:,None]**2+xs[None,:]**2).astype(float); r2[OFF,OFF]=1; be=C/r2**2; be[OFF,OFF]=0; del r2
for k,v in J['beta'].items():
    a,b=map(int,k.split(','))
    for p,q in ((a,b),(b,a)):
        for s in (1,-1):
            for t in (1,-1): be[OFF+s*p,OFF+t*q]=v/J['den']
FAR=(2*RB+1)**2; GG=np.ones((FAR+1,3,3,FAR+1)); PH=np.zeros_like(GG)
idx=lambda P: FAR if P is None else (P[0]+RB)*(2*RB+1)+P[1]+RB
par=lambda s: None if s=='far' else tuple(map(int,s.split(',')))
for k,(vg,vp) in J['link'].items():
    P,A,R=map(par,k.split(';'))
    for M in ((1,0,0,1),(0,-1,1,0),(-1,0,0,-1),(0,1,-1,0),(1,0,0,-1),(-1,0,0,1),(0,1,1,0),(0,-1,-1,0)):
        p,a,q=(None if z is None else (M[0]*z[0]+M[1]*z[1],M[2]*z[0]+M[3]*z[1]) for z in (P,A,R))
        for i,j,sg in ((p,q,1),(q,p,-1)): t=(idx(i),a[0]+1,a[1]+1,idx(j)); GG[t]=vg/2**24; PH[t]=sg*vp/2**24
EX=np.array([1,-1,0,0]); EY=np.array([0,0,1,-1])
@nb.njit(inline='always')
def br(p,q): return (p+RB)*(2*RB+1)+q+RB if max(abs(p),abs(q))<=RB else FAR
@nb.njit(inline='always')
def gl(P,a,b,R): return GG[P,a+1,b+1,R] if max(abs(a),abs(b))==1 else 1.0
@nb.njit(inline='always')
def mb(p,q):
    m=be[OFF+p,OFF+q]
    for i in range(4):
        if p+EX[i]!=0 or q+EY[i]!=0: m=min(m,be[OFF+p+EX[i],OFF+q+EY[i]])
    return m
@nb.njit
def delta(l):
    s=l.sum(); c1=abs(l[0]+l[1]-l[2]-l[3]); c2=abs(l[0]+l[2]-l[1]-l[3]); c3=abs(l[0]+l[3]-l[1]-l[2]); a=Q/(1+2*Q); b=Q/(2*(1-Q))
    return max(0.,(a+b)/3*(s+c1+c2+c3-min(c1,c2,c3))-a*s)
@nb.njit(inline='always')
def star(s,m,smt,k,hop,t): return .5*(smt+max(m-t,0.)) if hop and k==3 else .5*(s+m)      # s, m, smt: sum of w, maximum of w, sum of max(w,t); k leaves
# context (kind,A,P): kind 0 empty, 1 with P = far, 2 with P in K_B. Left context: visible sites y-A, y-A-P; right context: z+A, z+A+P
@nb.njit
def pair(B0,B1,L,R,W,Iout):
    """[left side - right side of (C1)]/rho with y = 0, z = B, the first rule, stars |c|_inf <= W, I_out for the others; nan if the contexts do not occur"""
    ox=np.empty(6,np.int64); oy=np.empty(6,np.int64); ox[0]=0; oy[0]=0; ox[1]=B0; oy[1]=B1; n=2
    if L[0]>0: ox[n]=-L[1]; oy[n]=-L[2]; n+=1
    if L[0]==2: ox[n]=-L[1]-L[3]; oy[n]=-L[2]-L[4]; n+=1
    if R[0]>0: ox[n]=B0+R[1]; oy[n]=B1+R[2]; n+=1
    if R[0]==2: ox[n]=B0+R[1]+R[3]; oy[n]=B1+R[2]+R[4]; n+=1
    for i in range(n):
        for j in range(i):
            if ox[i]==ox[j] and oy[i]==oy[j]: return np.nan
    def occ(p,q):
        for i in range(n):
            if ox[i]==p and oy[i]==q: return True
        return False
    P=br(L[3],L[4]) if L[0]==2 else FAR; PR=br(R[3],R[4]) if R[0]==2 else FAR
    GL=lambda e0,e1,X: 1.0 if L[0]==0 else gl(P,L[1]+e0,L[2]+e1,X)
    GR=lambda e0,e1,X: 1.0 if R[0]==0 else gl(X,R[1]-e0,R[2]-e1,PR)
    bB=br(B0,B1); rho=be[OFF+B0,OFF+B1]*GL(0,0,bB)*GR(0,0,bB); ly=np.zeros(4); lz=np.zeros(4); ny=0; nz=0
    for e in range(4):
        e0=EX[e]; e1=EY[e]
        if occ(e0,e1): ny+=1
        else: ly[e]=be[OFF+B0-e0,OFF+B1-e1]*GL(e0,e1,br(B0-e0,B1-e1))*GR(0,0,br(B0-e0,B1-e1))
        if occ(B0+e0,B1+e1): nz+=1
        else: lz[e]=be[OFF+B0+e0,OFF+B1+e1]*GL(0,0,br(B0+e0,B1+e1))*GR(e0,e1,br(B0+e0,B1+e1))
    rhs=ly.sum()+lz.sum()
    if ny==0: rhs+=delta(ly)
    if nz==0: rhs+=delta(lz)
    if B0*B0+B1*B1==1: rhs+=s2*(1.0 if L[0]==0 or R[0]==0 else gl(P,L[1]+B0+R[1],L[2]+B1+R[2],PR))
    ph=(PH[bB,L[1]+1,L[2]+1,P] if L[0]>0 else 0.)+(PH[bB,R[1]+1,R[2]+1,PR] if R[0]>0 else 0.)
    for cl in range(2):                      # 0: centre a = c;  1: centre b = z - c
        for c0 in range(-W,W+1):
            for d in range(-W,W+1):
                if c0==0 and d==0: continue
                p=c0 if cl==0 else B0-c0; q=d if cl==0 else B1-d
                if occ(p,q): continue
                hop=abs(c0)+abs(d)==1; t=0.
                if hop:
                    e=0
                    while EX[e]!=(c0 if cl==0 else -c0) or EY[e]!=(d if cl==0 else -d): e+=1
                    q0=B0-c0; q1=B1-d; t=Q*mb(q0,q1)/be[OFF+q0,OFF+q1]*(ly[e] if cl==0 else lz[e])
                s=0.; m=0.; smt=0.; k=0; cc=c0*c0+d*d; o0=br(c0,d); gc=GL(0,0,o0) if cl==0 else GR(0,0,o0)
                for i in range(4):
                    p1=p+EX[i]; q1=q+EY[i]
                    if occ(p1,q1): continue
                    k+=1; v0=B0-p1 if cl==0 else p1; v1=B1-q1 if cl==0 else q1; vv=v0*v0+v1*v1; w=0.
                    if (cc<=vv if cl==0 else cc<vv):
                        o=br(v0,v1); w=s2*be[OFF+c0,OFF+d]*be[OFF+v0,OFF+v1]*gc*(gl(o0,EX[i],EY[i],o)*GR(0,0,o) if cl==0 else GL(0,0,o)*gl(o,-EX[i],-EY[i],o0))
                    s+=w; m=max(m,w); smt+=max(w,t)
                rhs+=star(s,m,smt,k,hop,t)
    return ((2*f-g/2*(ny+nz)+ph)*rho-rhs-GL(0,0,FAR)*GR(0,0,FAR)*s2*Iout)/rho
@nb.njit
def Isum(B0,B1,lo,hi):                       # the part lo < |c|_inf <= hi of I(B)
    r=0.
    for c0 in range(-hi,hi+1):
        for d in range(-hi,hi+1):
            if max(abs(c0),abs(d))<=lo or (c0==0 and d==0) or (c0==B0 and d==B1): continue
            cc=c0*c0+d*d; s=0.; m=0.; s_=0.; m_=0.
            for i in range(4):
                p=c0+EX[i]; q=d+EY[i]
                if (p==0 and q==0) or (p==B0 and q==B1): continue
                vv=(B0-p)**2+(B1-q)**2; w=be[OFF+B0-p,OFF+B1-q]
                if cc<=vv: s+=w; m=max(m,w)
                if cc<vv: s_+=w; m_=max(m_,w)
            r+=be[OFF+c0,OFF+d]*.5*(s+m+s_+m_)
    return r
@nb.njit
def T(B0,B1):                                # T(B)/beta(B)
    r=2*f*be[OFF+B0,OFF+B1]-s2*Isum(B0,B1,0,BOX)
    for e in range(4): r-=2*be[OFF+B0+EX[e],OFF+B1+EY[e]]
    return r/be[OFF+B0,OFF+B1]
@nb.njit
def X_(B0,B1,k1,L):                          # X_1 (k1) or X_0 of Section 8, divided by beta(B); nan if the context does not occur
    ox=np.zeros(3,np.int64); oy=np.zeros(3,np.int64); n=1; P=FAR
    if L[0]>0: ox[1]=-L[1]; oy[1]=-L[2]; n=2
    if L[0]==2:
        ox[2]=-L[1]-L[3]; oy[2]=-L[2]-L[4]; n=3; P=br(L[3],L[4])
        if ox[2]==0 and oy[2]==0: return np.nan
    def occ(p,q):
        for i in range(n):
            if ox[i]==p and oy[i]==q: return True
        return False
    GL=lambda e0,e1,X: 1.0 if L[0]==0 else gl(P,L[1]+e0,L[2]+e1,X)
    G0=GL(0,0,FAR); r=0.; lam=np.zeros(4); t=np.zeros(4); n0=0
    for e in range(4):
        v=be[OFF+B0-EX[e],OFF+B1-EY[e]]; r+=v
        if occ(EX[e],EY[e]): n0+=1
        else: lam[e]=v*GL(EX[e],EY[e],FAR)/G0; t[e]=Q*mb(B0-EX[e],B1-EY[e])*GL(EX[e],EY[e],FAR)/G0
    r-=lam.sum()
    if n0==0: r-=delta(lam)
    r+=be[OFF+B0,OFF+B1]*((PH[FAR,L[1]+1,L[2]+1,P] if L[0]>0 else 0.)-g/2*n0)
    for c0 in range(-W,W+1):
        for d in range(-W,W+1):
            if c0==0 and d==0: continue
            cc=c0*c0+d*d; s=0.; m=0.; sw=0.; mw=0.; smt=0.; k=0; blocked=occ(c0,d); te=0.
            for e in range(4):
                if EX[e]==c0 and EY[e]==d: te=t[e]
            for i in range(4):
                p=c0+EX[i]; q=d+EY[i]
                if p==0 and q==0: continue
                vv=(B0-p)**2+(B1-q)**2; w0=s2*be[OFF+c0,OFF+d]*be[OFF+B0-p,OFF+B1-q] if (cc<=vv if k1 else cc<vv) else 0.
                s+=w0; m=max(m,w0)
                if blocked or occ(p,q): continue
                k+=1; w=w0*GL(0,0,br(c0,d))*gl(br(c0,d),EX[i],EY[i],FAR)/G0; sw+=w; mw=max(mw,w); smt+=max(w,te)
            r+=.5*(s+m)-(0. if blocked else star(sw,mw,smt,k,cc==1,te))
    return r/be[OFF+B0,OFF+B1]
big=np.maximum(abs(xs)[:,None],abs(xs)[None,:])>W; TAIL=2.5*be[big].sum()+2.5*C*math.pi/(OFF-1)**2; del big
E4=[(1,0),(-1,0),(0,1),(0,-1)]; EMPTY=(0,0,0,0,0)
def first(c):
    """[left side - right side of (C2)]/G_1 for the right context c"""
    vis={(0,0)}|({(c[1],c[2])} if c[0] else set())|({(c[1]+c[3],c[2]+c[4])} if c[0]==2 else set()); P=br(c[3],c[4]) if c[0]==2 else FAR
    GR=lambda e,X: 1. if c[0]==0 else gl(X,c[1]-e[0],c[2]-e[1],P)
    G1=GR((0,0),FAR); lam=np.array([0. if e in vis else GR(e,FAR) for e in E4]); n=sum(e in vis for e in E4); rhs=lam.sum()+(delta(lam) if n==0 else 0)+G1*s2*TAIL
    for p in range(-W,W+1):
        for q in range(-W,W+1):
            if (p,q) in vis: continue
            o=br(-p,-q); w=[s2*be[OFF+p,OFF+q]*gl(FAR,-i,-j,o)*GR((0,0),o) for i,j in E4 if (p+i,q+j) not in vis]; hop=(p,q) in E4; t=Q*lam[E4.index((p,q))] if hop else 0
            rhs+=star(sum(w),max(w,default=0),sum(max(v,t) for v in w),len(w),hop,t)
    return ((f-g/2*n+(PH[FAR,c[1]+1,c[2]+1,P] if c[0] else 0)-D)*G1-rhs)/G1
class Torus:
    def __init__(s,L,cut=40):
        s.L=L; s.cache={}; s.cT={}; s.cF={}; n=400//L; s.near={}; s.far={}; s.mfar={}; s.long={}; h=L//2; M=np.full_like(be,np.inf); M[1:-1,1:-1]=be[1:-1,1:-1]
        for a,b in E4: v=np.roll(be,(a,b),(0,1)); M=np.minimum(M,np.where(v>0,v,np.inf))
        s.rep=lambda A:((A[0]+h)%L-h,(A[1]+h)%L-h); s.mod=lambda x:(x[0]%L,x[1]%L); s.sorted={}
        for a in range(L):
            for b in range(L):
                R=s.rep((a,b)); i=OFF+R[0]+L*np.arange(-n,n+1); j=OFF+R[1]+L*np.arange(-n,n+1); X,Y=np.meshgrid(i-OFF,j-OFF,indexing='ij'); X,Y=X.ravel(),Y.ravel(); ok=(X!=0)|(Y!=0); X,Y=X[ok],Y[ok]
                N=np.maximum(abs(X),abs(Y)); v=be[OFF+X,OFF+Y]; m=M[OFF+X,OFF+Y]; k=N<=RB
                s.near[a,b]=[(int(p),int(q)) for p,q in zip(X[k],Y[k])]; s.far[a,b]=v[~k].sum(); s.mfar[a,b]=m[~k].sum(); s.long[a,b]=[(int(p),int(q)) for p,q in zip(X[N<=cut],Y[N<=cut])]
                o=np.argsort(X[~k]**2+Y[~k]**2); s.sorted[a,b]=((X[~k]**2+Y[~k]**2)[o],v[~k][o],np.append(np.cumsum(v[~k][o][::-1])[::-1],0.))
    def cls(s,a,b): return s.mod((a[0]-b[0],a[1]-b[1]))
    def step(s,B,mark=False):                # (state, weight) of the lifts of B; all far lifts together
        return [(br(*p),(mb(*p) if mark else be[OFF+p[0],OFF+p[1]])) for p in s.near[B]]+[(FAR,s.mfar[B] if mark else s.far[B])]
    def left(s,X,upto,mark=None):            # weights of the states [B_i] summed over the lifts of the first pairs; upto: number of sites used (odd)
        z={FAR:1.}
        for i in range(1,upto,2):
            A=s.rep(s.cls(X[i],X[i-1])); z={k:sum(x*gl(l,*A,k) for l,x in z.items())*w for k,w in s.step(s.cls(X[i+1],X[i]),i==mark)}
        return z
    def right(s,X,frm):                      # the same from the right: weights of the state of the pair that ends at site frm (even index), sum over the later pairs
        z={k:1. for k in range(FAR+1)}
        for i in range(len(X)-2,frm,-2):
            A=s.rep(s.cls(X[i],X[i-1])); st=s.step(s.cls(X[i+1],X[i])); z={k:sum(gl(k,*A,l)*w*z[l] for l,w in st) for k in range(FAR+1)}
        return z
    def r(s,X,mark=None): return sum(s.left(X,len(X),mark).values())
    def split(s,c,v,first):                  # sums over the lifts c~ of c, v~ of v of beta beta by states; first: |c~| <= |v~| , otherwise |c~| > |v~|
        key=(c,v,first)
        if key in s.cache: return s.cache[key]
        n2=lambda p:p[0]**2+p[1]**2; b=lambda p:be[OFF+p[0],OFF+p[1]]; (na,va,ca),(nv,vv,cv)=s.sorted[c],s.sorted[v]
        if not first: res=[(k,l,w) for l,k,w in s.split_strict(v,c)]
        else:
            res=[(br(*p),br(*q),b(p)*b(q)) for p in s.near[c] for q in s.near[v] if n2(p)<=n2(q)]+[(br(*p),FAR,b(p)*cv[np.searchsorted(nv,n2(p),'left')]) for p in s.near[c]]
            res+=[(FAR,br(*q),b(q)*(ca[0]-ca[np.searchsorted(na,n2(q),'right')])) for q in s.near[v]]+[(FAR,FAR,float((va*cv[np.searchsorted(nv,na,'left')]).sum()))]
        s.cache[key]=res; return res
    def split_strict(s,c,v):                 # |c~| < |v~|
        n2=lambda p:p[0]**2+p[1]**2; b=lambda p:be[OFF+p[0],OFF+p[1]]; (na,va,ca),(nv,vv,cv)=s.sorted[c],s.sorted[v]
        res=[(br(*p),br(*q),b(p)*b(q)) for p in s.near[c] for q in s.near[v] if n2(p)<n2(q)]+[(br(*p),FAR,b(p)*cv[np.searchsorted(nv,n2(p),'right')]) for p in s.near[c]]
        return res+[(FAR,br(*q),b(q)*(ca[0]-ca[np.searchsorted(na,n2(q),'left')])) for q in s.near[v]]+[(FAR,FAR,float((va*cv[np.searchsorted(nv,na,'right')]).sum()))]
    def cost(s,X):
        occ=set(X); r0=s.r(X); L=s.L; nbr=lambda x:[s.mod((x[0]+a,x[1]+b)) for a,b in E4]; c=f*len(X)-g*sum(y in occ for x in X for y in nbr(x))/2; stars={}
        for i in range(1,len(X),2):
            if X[i+1] in nbr(X[i]): c-=s2*s.r(X[:i]+X[i+2:])/r0
        free=[(i,j) for i in range(L) for j in range(L) if (i,j) not in occ]
        for j in range(0,len(X),2):          # insertion of (a,b) before X[j]
            z=X[j]; rt=s.right(X,j); lt=s.left(X,j-1) if j else None; AL=s.rep(s.cls(X[j-1],X[j-2])) if j else None
            GLs={k:sum(x*gl(l,*AL,k) for l,x in lt.items()) for k in range(FAR+1)} if j else None
            for a in free:
                for b in nbr(a):
                    if b in occ: continue
                    ab=s.rep(s.cls(b,a)); v=s.cls(z,b)
                    if j==0: w=sum(gl(FAR,*ab,k)*x*rt[k] for k,x in s.step(v)); parts=[((j,b),a,w)]
                    else:
                        ca=s.cls(a,X[j-1]); parts=[(key,leaf,sum(GLs[k]*gl(k,*ab,l)*x*rt[l] for k,l,x in s.split(ca,v,fi))) for key,leaf,fi in (((j-1,a),b,True),((j,b),a,False))]
                    for key,leaf,w in parts: q=stars.setdefault(key,{}); q[leaf]=q.get(leaf,0)+s2*w/r0
        for j,x in enumerate(X):
            l=[]
            for y in nbr(x):
                if y in occ: continue
                X1=X[:j]+(y,)+X[j+1:]; l.append(s.r(X1)/r0); t=Q*(s.r(X1,(j-1)//2*2+1) if j else s.r(X1))/r0; z=stars.pop((j,y),{}); w=[z.get(e,0.) for e in nbr(y) if e not in occ]
                c-=l[-1]+star(sum(w),max(w,default=0),sum(max(v,t) for v in w),len(w),True,t)
            if len(l)==4: c-=delta(np.array(l))
        return c-sum((sum(z.values())+max(z.values()))/2 for z in stars.values())
    def low(s,X):                             # low(X), and as a control the same without the stars outside the window
        def ctx(A,k): return EMPTY if max(abs(A[0]),abs(A[1]))!=1 else ((1,*A,0,0) if k==FAR else (2,*A,k//(2*RB+1)-RB,k%(2*RB+1)-RB))
        def fs(c):
            if c not in s.cF: s.cF[c]=first(c)
            return s.cF[c]
        r0=s.r(X); tot=np.zeros(2); m=len(X)//2; out=np.array([0.,s2*TAIL])
        A=[s.rep(s.cls(X[i],X[i-1])) for i in range(1,len(X),2)]+[(9,9)]
        if m==0: return D+fs(EMPTY)+out
        rt=s.right(X,2)
        def rlink(i): # {state of B_i+1: weight including the later pairs}
            return {FAR:1.} if i+1>=m else {k:w*s.right(X,2*i+4)[k] for k,w in s.step(s.cls(X[2*i+4],X[2*i+3]))}
        for k,w in s.step(s.cls(X[2],X[1])): tot+=gl(FAR,*A[0],k)*w*rt[k]*(fs(ctx(A[0],k))+out)
        for i in range(m):                   # pair i: sites X[2i+1], X[2i+2]
            lt=s.left(X,2*i+1); rl=rlink(i)
            for B in s.long[s.cls(X[2*i+2],X[2*i+1])]:
                n=max(abs(B[0]),abs(B[1])); bb=br(*B); key=tuple(sorted(map(abs,B)))
                if key not in s.cT: s.cT[key]=(Isum(*key,W,BOX),0 if n<=BM else T(*key))
                I,t=s.cT[key]
                for p,x in lt.items():
                    for q,y in rl.items():
                        c1,c2=ctx(A[i],p),ctx(A[i+1],q)
                        sl=np.array([pair(*B,c1,c2,W,x) for x in (I,0.)] if n<=BM else [t+X_(*B,True,c1)+X_(*B,False,c2)+x for x in (0,s2*I/be[OFF+B[0],OFF+B[1]])]); assert not np.isnan(sl).any()
                        tot+=x*gl(p,*A[i],bb)*be[OFF+B[0],OFF+B[1]]*gl(bb,*A[i+1],q)*y*sl
        return D+tot/r0
if __name__=='__main__':
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; scale=float(sys.argv[2]) if len(sys.argv)>2 else 1.; ok=True; import time; t0=time.time()
    ctxs=[EMPTY]+[(1,a,b,0,0) for a in (-1,0,1) for b in (-1,0,1) if (a,b)!=(0,0)]+[(2,a,b,p,q) for a in (-1,0,1) for b in (-1,0,1) if (a,b)!=(0,0) for p in range(-RB,RB+1) for q in range(-RB,RB+1) if (p,q)!=(0,0)]
    for L,num in ((4,600),(5,480),(6,300),(7,180),(10,36)):
        rng=np.random.default_rng([seed,L]); tr=Torus(L); lo={}; lc=9.; ll=9.; touch=0; ctl=9.
        for k in range(max(1,round(num*scale))):
            m=(1,2,3,1,2,0)[k%6]; X=[(0,0)]; st=1+k%3
            while len(X)<2*m+1:
                x=tr.mod((X[-1][0]+int(rng.integers(-st,st+1)),X[-1][1]+int(rng.integers(-st,st+1))))
                if x not in X: X.append(x)
            X=tuple(X); c,(l,l0)=tr.cost(X),tr.low(X); ctl=min(ctl,c-l0); touch+=any(sum(map(abs,tr.rep(tr.cls(X[i],X[j]))))==1 for i in range(len(X)) for j in range(i-1)); lc=min(lc,c); ll=min(ll,l)
            lo[2*m+1]=min(lo.get(2*m+1,9.),c-l)
        ok&=min(lo.values())>-1e-5
        print(f'A. torus L = {L}: {max(1,round(num*scale))} random chains with 1 to 7 sites ({touch} with neighbours that are not consecutive): smallest cost(X) - low(X) for 1, 3, 5, 7 sites = {', '.join(f'{lo[n]:.4f}' for n in sorted(lo))};  smallest cost {lc:.4f}, smallest low(X) {ll:.4f};  control, stars outside the window left out: smallest difference {ctl:.3f}  ({time.time()-t0:.0f} s)',flush=True)
    rng=np.random.default_rng([seed,99])
    for name,lo_,hi_ in (('window',1,BM),('inequality (2)',BM+1,60)):
        d=9.; mn=9.; both=9.; d0=9.; cnt=0
        while cnt<max(20,round(20000*scale)):
            p=int(rng.integers(lo_,(hi_ if cnt%2 else min(hi_,16))+1)); q=int(rng.integers(0,p+1)); I=Isum(p,q,W,BOX); I2=Isum(p,q,WB,BOX); t=T(p,q) if p>BM else 0
            for _ in range(200):
                L,R=(ctxs[i] for i in rng.integers(len(ctxs),size=2)); a=pair(p,q,L,R,WB,I2)
                if np.isnan(a): continue
                b=pair(p,q,L,R,W,I) if p<=BM else t+X_(p,q,True,L)+X_(p,q,False,R)
                b0=pair(p,q,L,R,W,0.) if p<=BM else b+s2*I/be[OFF+p,OFF+q]
                cnt+=1; d=min(d,a-b); mn=min(mn,b); d0=min(d0,a-b0); both=min(both,max(b,pair(p,q,R,L,W,I)) if p<=BM else b)      # exchanged contexts = second rule for the stars
        ok&=d>-1e-9 and both>0; print(f'B. {name}, {lo_} <= |B|_inf <= {hi_}: {cnt} random cases, smallest [direct slack - reduced slack] = {d:.3e}, smallest reduced slack {mn:.4f}, with the better of the two rules for the stars {both:.4f};  control, stars outside the window left out: smallest difference {d0:.3f}  ({time.time()-t0:.0f} s)',flush=True)
    for B in ((201,0),(201,100),(201,201),(400,10),(700,700)):
        x=T(*B); a=min(v for v in (X_(*B,True,c) for c in ctxs) if v==v); b=min(v for v in (X_(*B,False,c) for c in ctxs) if v==v); ok&=x+a+b>.1221
        print(f'C. B = {B}: T/beta = {x:.4f} (bound of check.py: -0.6594), with the smallest X_1, X_0: {x+a+b:.4f}',flush=True)
    print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
