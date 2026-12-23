"""Tests of Lemma 9 in cases where the term Delta is not 0 (floating point, not part of the proof).   usage: python3 test_delta.py [seed] [scale]   (numpy; scale multiplies the number of cases)

Tested statement. Let L_off be the hops, cups and caps of the chain operator (Section 1), omega = sqrt(l/r), and let sub(Y) be the sum of all subtracted terms of cost(Y)
in Lemma 9. The proof of Lemma 9 gives, for every function r > 0 on chains, all numbers Q(X,x) in [0,Q] and every distribution of the inserted pairs over the stars,

    M := Re(omega L_off omega^-1) + sum_Y (1/2)( sub(Y) + sub(Y^rev) ) P_Y >= 0.

This does not contain u, g and the energies, so nothing hides an error in Delta. M is computed on the vectors with all other sites singly occupied and with chains in a finite
set (a principal submatrix, so it must be >= 0 too); sub(Y) contains all moves on the whole graph. r = 1e-7 (times a random number) outside the set, so little is lost by the cut.
Only |T| enters the proof, so the phases of the blocks are free; they are all 1 (the worst case for hops) or random.
Printed: slack = smallest eigenvalue of S^-1/2 M S^-1/2, S the diagonal part of M (it must be >= 0), and the same number without the term Delta (it may be negative:
then the case needs Delta). share = the smallest c such that M with c*Delta instead of Delta is still >= 0 (it must be <= 1)."""
import os,sys,itertools
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
s2=2**.5
def Delta(l,Q):
    a,b=Q/(1+2*Q),Q/2/(1-Q); s=sum(l); c=[abs(l[0]+l[k]-(s-l[0]-l[k])) for k in (1,2,3)]
    return max(0,(a+b)/3*(s+sum(c)-min(c))-a*s)
def torus(L): return {(i,j):sorted({((i+1)%L,j),((i-1)%L,j),(i,(j+1)%L),(i,(j-1)%L)}) for i in range(L) for j in range(L)}
def tree(edges):
    n={}
    for a,b in edges: n.setdefault(a,[]).append(b); n.setdefault(b,[]).append(a)
    return n
star4=tree([(0,k) for k in (1,2,3,4)]); double=tree([(0,k) for k in (1,2,3,4)]+[(1,k) for k in (5,6,7)])
octa={a:[b for b in range(6) if b!=a and b!=a^1] for a in range(6)}                       # octahedron: 4 neighbours each, with triangles
k44={a:[b for b in range(8) if (a<4)!=(b<4)] for a in range(8)}                           # K_{4,4}: many common neighbours (the torus L = 4 is the 4-cube)
def moves(X,nbr):
    """(kind, X', data): hop (j, x'), rem: pair (x_2i,x_2i+1) removed, ins: (a,b) inserted before an odd place (0-based even index j), dn: cup, (b,a) inserted after an odd place"""
    occ=set(X); out=[]
    for j,x in enumerate(X):
        for y in nbr[x]:
            if y not in occ: out.append(('hop',X[:j]+(y,)+X[j+1:],(j,y)))
    for j in range(1,len(X)-1,2):
        if X[j+1] in nbr[X[j]]: out.append(('rem',X[:j]+X[j+2:],j))
    for j in range(0,len(X),2):
        for a in nbr:
            if a in occ: continue
            for b in nbr[a]:
                if b not in occ: out.append(('ins',X[:j]+(a,b)+X[j:],(j,a,b)))
    return out
class Case:
    def __init__(s,nbr,chains,rng,phases):
        s.nbr=nbr; s.rng=rng; s.C=sorted(set(chains)|{X[::-1] for X in chains},key=lambda X:(len(X),X)); s.i={X:k for k,X in enumerate(s.C)}; s.mv={X:moves(X,nbr) for X in s.C}
        s.out={}; s.assign={}                                                             # values of r outside the set, choices of the centre
        act=sorted(set().union(*map(set,s.C))-set.intersection(*map(set,s.C))); bit={x:1<<k for k,x in enumerate(act)}; s.nact=len(act)
        # basis: chain and set of down spins on the empty active sites; the sector with total S^z = 0 or 1/2 contains every total spin
        st={}; 
        for X in s.C:
            free=[bit[x] for x in act if x not in X]; n=len(free)
            for d in itertools.combinations(free,n//2): st[X,sum(d)]=len(st)
        s.dim=len(st); s.own=np.array([s.i[X] for X,_ in st]); R,Co,V,Lk=[],[],[],[]; s.links=[]
        for X in s.C:
            for kind,Y,d in s.mv[X]:
                if Y not in s.i: continue
                if kind=='hop' and s.i[Y]>s.i[X]:
                    k=len(s.links); ph=phases(); s.links.append((s.i[Y],s.i[X],0)); x,y=bit[X[d[0]]],bit[d[1]]
                    for (Z,m),n in st.items():
                        if Z==X: R.append(st[Y,(m&~y)|(x if m&y else 0)]); Co.append(n); V.append(ph); Lk.append(k)          # the spin of y moves to x
                if kind=='ins':                                                           # cap Y -> X, and by reversal the cup X^rev -> Y^rev
                    a,b=bit[d[1]],bit[d[2]]
                    for P,Pp,cap in ((X,Y,1),(X[::-1],Y[::-1],2)):
                        k=len(s.links); ph=phases(); s.links.append((s.i[Pp],s.i[P],cap))
                        for (Z,m),n in st.items():
                            if Z==P and bool(m&a)!=bool(m&b): R.append(st[Pp,m&~a&~b]); Co.append(n); V.append(ph*(1 if m&a else -1)); Lk.append(k)     # sqrt2 <s_ab| = <du| - <ud|
        s.R,s.Co,s.V,s.Lk=np.array(R,int),np.array(Co,int),np.array(V),np.array(Lk,int); s.links=np.array(s.links).reshape(-1,3)
    def rr(s,X,r):
        if X in s.i: return r[s.i[X]]
        if X not in s.out: s.out[X]=1e-7*np.exp(s.rng.normal())
        return s.out[X]
    def sub(s,X,r,q,Q):
        """subtracted terms of cost(X) without Delta, and the sum of the Delta; q: numbers Q(X,x)"""
        nbr=s.nbr; occ=set(X); r0=s.rr(X,r); c=0; D=0; stars={}; lam={}
        for kind,Y,d in s.mv[X]:
            w=s.rr(Y,r)/r0
            if kind=='hop': lam[d]=w; c+=w
            elif kind=='rem': c+=s2*w
            else:
                j,a,b=d; opt=[((j-1,a),b)]*(j>0 and a in nbr[X[j-1]])+[((j,b),a)]*(b in nbr[X[j]])      # hop stars of x_{2i} (centre a) and x_{2i+1} (centre b)
                opt+=[((k,a),b) for k in range(len(X)) if k!=j-1 and a in nbr[X[k]]]+[((k,b),a) for k in range(len(X)) if k!=j and b in nbr[X[k]]]+[(('a',j,a),b),(('b',j,b),a)]
                key,leaf=s.assign.setdefault((X,d),opt[int(s.rng.random()**3*len(opt))]); st=stars.setdefault(key,{}); st[leaf]=st.get(leaf,0)+s2*w
        for (j,y),l in lam.items():
            z=stars.pop((j,y),{}); lv=[z.get(e,0.) for e in nbr[y] if e not in occ]; X1=X[:j]+(y,)+X[j+1:]; t=q.get((X1,y),0.)*l
            c+=(sum(max(v,t) for v in lv)+max(max(lv)-t,0))/2 if len(lv)==3 else (sum(lv)+max(lv,default=0))/2
        for j,x in enumerate(X):
            l=[lam[j,y] for y in nbr[x] if (j,y) in lam]
            if len(l)==4: D+=Delta(l,Q)
        return c+sum((sum(z.values())+max(z.values()))/2 for z in stars.values()),D
    def slack(s,r,q,Q,full=False):
        rev=np.array([s.i[X[::-1]] for X in s.C]); om=np.sqrt(r[rev]/r); A=np.array([s.sub(X,r,q,Q) for X in s.C]); S0=(A[:,0]+A[rev,0])/2; D=(A[:,1]+A[rev,1])/2
        a,b,k=s.links.T; f=np.where(k==0,(om[a]/om[b]+om[b]/om[a])/2,np.where(k==1,om[b]/om[a],om[a]/om[b])/2)
        K=np.zeros((s.dim,s.dim),s.V.dtype); np.add.at(K,(s.R,s.Co),s.V*f[s.Lk]); K=K+K.conj().T
        def low(c): d=(S0+c*D)[s.own]**-.5; return 1-np.linalg.eigvalsh(d[:,None]*K*d[None,:])[-1]
        x0=low(0.)
        if full is None: return low(1.) if x0<0 else 1+x0
        x=low(1.); lo,hi=0.,1.
        if x0>=0: hi=0.
        else:
            while hi-lo>1e-4: m=(lo+hi)/2; lo,hi=(m,hi) if low(m)<0 else (lo,m)
        return x,x0,hi,(D/(S0+D)).max(),int((D>1e-9*S0).sum())
def star_places(X,nbr): return [j for j,x in enumerate(X) if len(nbr[x])==4 and not set(nbr[x])&set(X)]        # Delta occurs at these sites
def worst(nbr,base,rng,steps):
    """hops base = X_0 -> X_1 -> ... from sites with four free neighbours, each with the insertions of X_k in the hop star around the old site: list of (k, chains)"""
    out=[]; X=base
    for k in range(steps):
        p=star_places(X,nbr)
        if not p: break
        j=p[rng.integers(len(p))]; x=X[j]; y=nbr[x][rng.integers(4)]; X1=X[:j]+(y,)+X[j+1:]; leaves=[c for c in nbr[x] if c!=y]
        out.append((X,X1,[X1[:j]+(c,x)+X1[j:] if j%2==0 else X1[:j+1]+(x,c)+X1[j+1:] for c in leaves]+[X1[:j+1]+(x,c)+X1[j+1:] if j%2==0 else X1[:j]+(c,x)+X1[j:] for c in leaves])); X=X1
    return out
def grow(nbr,base,rng,maxact,maxdim,steps):
    """a set of chains around base: worst(), the other hops of its sites, then random moves (mostly insertions)"""
    from math import comb
    def ok(S):
        act=set().union(*map(set,S))-set.intersection(*map(set,S)); return len(act)<=maxact and sum(comb(n,n//2) for n in (len(act-set(X)) for X in S))<=maxdim
    W=worst(nbr,base,rng,steps); C={base}|{Z for X,X1,I in W for Z in [X1]+I}; C|={X[::-1] for X in C}
    for j in star_places(base,nbr):
        N=C|{Y for y in nbr[base[j]] for Y in (base[:j]+(y,)+base[j+1:],)}; N|={X[::-1] for X in N}
        if ok(N): C=N
    first=sorted(C,key=lambda X:(len(X),X)); fail=0
    while fail<25:
        X=first[rng.integers(len(first))] if rng.random()<.8 else sorted(C)[rng.integers(len(C))]; mv=[Y for k,Y,d in moves(X,nbr) if (k=='ins')==(rng.random()<.9) and len(Y)<=7]
        if not mv: fail+=1; continue
        u=set().union(*map(set,C)); near=[Y for Y in mv if set(Y)<=u]; mv=near if near and rng.random()<.9 else mv; Y=mv[rng.integers(len(mv))]; N=C|{Y,Y[::-1]}
        if len(N)>len(C) and ok(N): C=N; fail=0
        else: fail+=1
    return C,W
def base_chain(nbr,m,rng,touch):
    """random chain with 2m+1 sites; some site has four neighbours outside the chain; touch: two sites that are not consecutive are neighbours"""
    V=sorted(nbr)
    for _ in range(4000):
        X=[V[rng.integers(len(V))]]
        while len(X)<2*m+1:
            y=nbr[X[rng.integers(len(X))]] if rng.random()<.7 else V; y=y[rng.integers(len(y))]
            if y not in X: X.append(y)
            elif rng.random()<.05: break
        if len(X)<2*m+1: continue
        if touch and not any(X[j] in nbr[X[i]] for i in range(len(X)) for j in range(i+2,len(X))): continue
        if star_places(X,nbr): return tuple(X)
    return None
def search(c,W,Q,rng,steps):
    """random descent in log r and in the numbers Q(X,x): first until the case needs Delta, then to the smallest slack"""
    n=len(c.C); lr=rng.normal(0,rng.choice([.3,1.,2.]),n); keys=[(X,x) for X in c.C for x in X]; q={k:Q*(rng.random()<.7) for k in keys}; rev=np.array([c.i[X[::-1]] for X in c.C])
    if rng.random()<.85:                                                                  # start near the worst case: large hop ratios and equal weights in the hop stars
        lr=np.array([-6.-len(X) for X in c.C])+rng.normal(0,rng.choice([.05,.3,1]),n); q={k:0. for k in keys}; h=0.; lr[c.i[W[0][0]]]=lr[c.i[W[0][0][::-1]]]=0
        for X,X1,I in W:
            for Z in (X,X[::-1]): q.update({(Z,x):Q for x in X})
            for Z in I: lr[c.i[Z]]=lr[c.i[Z[::-1]]]=h+np.log(Q/s2)
            x=(set(X)-set(X1)).pop(); y=(set(X1)-set(X)).pop()
            for Z in (X1,X1[::-1]):                                                       # give the pairs with the old site x to the hop star around x
                for kind,Y,d in c.mv[Z]:
                    if kind=='ins' and d[2]==x and Z[d[0]]==y: c.assign[Z,d]=((d[0],x),d[1])
                    if kind=='ins' and d[1]==x and d[0]>0 and Z[d[0]-1]==y: c.assign[Z,d]=((d[0]-1,x),d[2])
            h+=np.log(10**rng.uniform(.5,5)); lr[c.i[X1]]=lr[c.i[X1[::-1]]]=h
    best=c.slack(np.exp(lr),q,Q,None)
    for k in range(steps):
        l2=lr.copy(); q2=dict(q); sel=rng.random(n)<rng.choice([1.5/n,.1,.5]); l2[sel]+=rng.normal(0,rng.choice([.1,.4,1.5]),sel.sum())
        if rng.random()<.5: l2=np.where(sel,(l2+l2[rev])/2,l2)
        if rng.random()<.3: q2[keys[rng.integers(len(keys))]]=Q*rng.choice([0,1,rng.random()])
        l2=np.clip(l2,-25,25); v=c.slack(np.exp(l2),q2,Q,None)
        if v<best: best,lr,q=v,l2,q2
    return lr,q
if __name__=='__main__':
    import time
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; scale=float(sys.argv[2]) if len(sys.argv)>2 else 1.; ok=True; tot=np.zeros(3,int); allmin=9; share=0
    fam=[('star K_{1,4}',star4,0,60),('double star (8 sites)',double,0,40),('double star (8 sites)',double,1,40),('octahedron',octa,0,30),('K_{4,4}',k44,1,30)]
    fam+=[(f'torus L = {L}',torus(L),m,n) for L,ns in ((4,(40,60,40)),(5,(30,50,30))) for m,n in enumerate(ns)]
    for f,(name,nbr,m,num) in enumerate(fam):
        rng=np.random.default_rng([seed,f]); touch=m>0 and name[0]=='t'; lo=nd=need=9; lo=lo0=9.; nd=need=done=0; sh=0.; dm=0.; t0=time.time(); two=0; dims=0
        for k in range(max(1,round(num*scale))):
            b=base_chain(nbr,m,rng,touch); Q=[.14,.14,.05,.3,.5][k%5]; C,W=grow(nbr,b,rng,9,400,1+k%2)
            ph=(lambda:1.) if k%3 else (lambda:np.exp(2j*np.pi*rng.random())); c=Case(nbr,C,rng,ph); r,q=search(c,W,Q,rng,40); x,x0,s,d,nD=c.slack(np.exp(r),q,Q,True)
            done+=1; nd+=nD>0; two+=nD>2; need+=x0<0; lo=min(lo,x); sh=max(sh,s); dm=max(dm,d); dims=max(dims,c.dim)
            if x0<0: lo0=min(lo0,x)
        ok&=lo>-1e-9; tot+=[done,nd,need]; allmin=min(allmin,lo); share=max(share,sh)
        print(f'{name}, chains around one with {2*m+1} sites{" that touches itself" if touch else ""}: {done} cases, Delta > 0 in {nd} (for more than two chains in {two}), {need} need Delta;  smallest slack {lo:.2e}'
              f' ({lo0:.2e} where Delta is needed), largest share {sh:.4f}, largest Delta/(diagonal) {dm:.3f}  (dimension <= {dims}, {time.time()-t0:.0f} s)',flush=True)
    print(f'total: {tot[0]} cases, Delta > 0 in {tot[1]}, needed in {tot[2]}; smallest slack {allmin:.2e}, largest share {share:.4f}'); print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
