"""Floating-point search for a pair function beta (table for |B|_inf <= R0, tail C/|B|^4) by iterating condition (P) as an equality.
usage: python3 search_beta.py U S0 C R0 RT inflation out.json       (numpy, numba; one thread)
  RT: range of the sums;  inflation: every value is multiplied by 1+inflation in each step, to leave a margin
Runs that give accepted certificates for Theorem 1 (about 1 minute and a few seconds; the values agree with cert_a.json and cert_b.json
to better than 1e-3 relative):
  python3 search_beta.py 79/5 4121/1250 1/2 40 66 3e-4 a.json      python3 search_beta.py 193/10 1943/1250 1/250 12 40 1e-5 b.json
Nothing here has to be trusted; check.py decides."""
import os
os.environ['OMP_NUM_THREADS']='1'
from fractions import Fraction
import numpy as np, numba as nb, json, sys
@nb.njit(cache=True)
def step(b,R,R0,ueff,gam,infl):                         # R: size of the array b and range of the sums
    s2=2**.5; new=b.copy()
    E=((1,0),(-1,0),(0,1),(0,-1))
    def B(i,j):
        return b[i+R,j+R] if abs(i)<=R and abs(j)<=R else 0.0
    for bi in range(1,R0+1):
        for bj in range(0,bi+1):
            v=0.0
            for e in E: v+=2*B(bi+e[0],bj+e[1])
            if bi+bj==1: v+=s2
            ins=0.0
            W=R-2
            for ai in range(-W,W+1):
                for aj in range(-W,W+1):
                    # a-centred stars: |a|<=|B-b|
                    if (ai==0 and aj==0) or (ai==bi and aj==bj): continue
                    da=ai*ai+aj*aj; ss=0.;mm=0.
                    db0=(bi-ai)**2+(bj-aj)**2; s1=0.;m1=0.
                    for e in E:
                        ci,cj=ai+e[0],aj+e[1]
                        if (ci==0 and cj==0) or (ci==bi and cj==bj): continue
                        if da<=(bi-ci)**2+(bj-cj)**2:
                            q=B(bi-ci,bj-cj); ss+=q; mm=max(mm,q)
                        # b-centred star with centre (ai,aj), leaf (ci,cj)=a: need |a|>|B-b|
                        if ci*ci+cj*cj>db0:
                            q=B(ci,cj); s1+=q; m1=max(m1,q)
                    ins+=.5*(ss+mm)*B(ai,aj)+.5*(s1+m1)*B(bi-ai,bj-aj)
            v+=s2*ins
            x=v/(2*ueff-(gam if bi+bj==1 else 0))*infl
            for (p,q) in ((bi,bj),(bj,bi)):
                for sx in(1,-1):
                    for sy in(1,-1): new[sx*p+R,sy*q+R]=x
    return new
def gain(u):
    h=2*u+6**.5; return ((h*h+16)**.5-h)/2
if __name__=='__main__':
    U,S0,Cs=sys.argv[1:4]; R0,R=int(sys.argv[4]),int(sys.argv[5]); infl=1+float(sys.argv[6]); u=float(Fraction(U))/2; C=float(Fraction(Cs)); G=gain(u)
    ii=np.arange(-R,R+1); r2=(ii[:,None]**2+ii[None,:]**2).astype(float); r2[R,R]=1
    b=C/r2**2; b[R-R0:R+R0+1,R-R0:R+R0+1]=0
    for t in range(200):
        n=step(b,R,R0,u+G,G/4,infl); q=n/np.maximum(b,1e-300); q[R,R]=1; d=abs(q-1).max(); b=n
        if d<1e-9 or b.max()>1: break
    S=2**.5*sum(b[R+i,R+j]*(2. if abs(i)+abs(j)==1 else 2.5) for i in ii for j in ii if (i,j)!=(0,0))
    print('steps',t+1,'last relative change %.1e'%d,'S',S,'u+G-4-S',u+G-4-S,'diverged' if b.max()>1 else '')
    den=10**18; json.dump({'U':U,'S0':S0,'C':Cs,'R0':R0,'den':den,'beta':{f'{i},{j}':round(Fraction(float(b[R+i,R+j]))*den) for i in range(1,R0+1) for j in range(i+1)}},open(sys.argv[7],'w'),indent=0)
