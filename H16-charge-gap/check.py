r"""Exact checker for Theorem 1 (standard library, conv.c and ctx.c; integers and fractions only).

usage:  python3 check.py cert_a.json cert_b.json cert_c.json      checks Theorem 1
        python3 check.py --other FILE [FILE ...]       checks other certificates; this does not prove Theorem 1
needs:  Python 3.8 or later (standard library only) and gcc, which compiles conv.c and ctx.c

The last line of the output is the verdict.  Exit status:
  0  Theorem 1 is certified: exactly three files were given, all are accepted, and they are pair certificates with
     (U_0, S_0) = (15.8, 3.2968) and (19.3, 1.5544) and a link certificate with (U_1, D_1) = (15, 7/10)
  1  a certificate was rejected, or the accepted files are not the three required ones
  2  wrong usage
  3  the check could not be run (gcc missing, compilation failed, python -O); nothing is said about the certificates
  4  --other: all files accepted; Theorem 1 is not proved by this run

A file with the key "link" is a link certificate and is checked by check_links.py (format and conditions are described there).
Everything below is about pair certificates.

Pair certificate (JSON object, exactly these keys)
  "U", "S0", "C" : strings "p" or "p/q" (positive rationals); U is the U_0 of Theorem 1     "R0", "den" : positive integers
  "beta" : {"i,j": n}  for all 1<=i<=R0, 0<=j<=i, n a positive integer;  beta(i,j) = n/den, extended by the square group;
  beta(B) = C/|B|^4 for |B|_inf > R0 (|.| = Euclidean norm).
Verified, with u=U/2, g=G/4, G=(sqrt(kappa^2+16)-kappa)/2, kappa=2u+sqrt6:
 (P) [2(u+G)-g 1(|B|=1)] beta(B) >= 2 sum_{e:B+e!=0} beta(B+e) + sqrt2 1(|B|=1) + sqrt2 I(B)   for every B != 0
     I(B) = 1/2 sum_{c!=0,B} { beta(c)[sum+max]_{b in N(c)\{0,B},|c|<=|B-b|} beta(B-b) + beta(B-c)[sum+max]_{a in N(c)\{0,B},|a|>|B-c|} beta(a) }
 (S) S <= S0 and u+G-4-S0 > 0,  S = sqrt2 sum_{b!=0} beta(b)(n_b+1)/2,  n_b=3 if |b|=1, else 4
 (R) beta(B+e) >= (g/2) beta(B)  whenever B, B+e != 0.
Every quantity is a Fraction or an integer; irrational numbers are replaced by rational bounds that are themselves
checked (squares of integers).  Region 1: |B|_inf <= N = 125 with the sums cut at |c|_inf <= M/2, M = 360, and an explicit
bound for the rest; the sums come from the C program conv.c and are recomputed in Python at random points B.  Region 2: |B|_inf > N, bounds that decrease in rho = |B| and are evaluated at rho = N+1.
If all files are accepted, the program prints lower bounds, rounded down, of
  D(U) = max over the certificates with U_0 <= U (or U_1 <= U) of
         f(U/2) - 4 - S0 (2f(U_0/2)-g(U_0/2))/(2f(U/2)-g(U/2))   and of   D_1 + f(U/2) - f(U_1/2),     f = u+G,
and of the older bound sqrt((U/2-4)^2-32) for comparison.
"""
import json, os, random, re, subprocess, sys, tempfile
from fractions import Fraction as F
from math import isqrt
M,N,K=360,125,40
SH=62                                                   # kernel scale 2^62
ORB=[(1,0),(-1,0),(0,1),(0,-1)]
REQUIRED={('pair',F('15.8'),F('3.2968')),('pair',F('19.3'),F('1.5544')),('link',F('15'),F('7/10'))}
class CannotRun(Exception): pass
def die(msg): raise ValueError(msg)
def load(path):
    def pairs(p):
        d=dict(p)
        if len(d)!=len(p): die('duplicate key')
        return d
    c=json.load(open(path),object_pairs_hook=pairs)
    if type(c) is not dict or set(c)!={'U','S0','C','R0','den','beta'}: die('wrong keys')
    def rat(s):
        if type(s) is not str or not re.fullmatch(r'[0-9]{1,30}(/[0-9]{1,30})?',s): die('bad rational')
        q=s.split('/')
        if len(q)==2 and int(q[1])==0: die('zero denominator')
        v=F(s)
        if v<=0: die('rational not positive')
        return v
    def pint(n,hi):
        if type(n) is not int or not 0<n<=hi: die('bad integer')
        return n
    U,S0,C=rat(c['U']),rat(c['S0']),rat(c['C']); R0=pint(c['R0'],40); den=pint(c['den'],10**30)
    if not 8<U<=1000 or C>10: die('U or C out of range')
    if type(c['beta']) is not dict: die('beta')
    keys={f'{i},{j}' for i in range(1,R0+1) for j in range(i+1)}
    if set(c['beta'])!=keys: die('beta table incomplete or with extra entries')
    t={}
    for k,n in c['beta'].items(): i,j=map(int,k.split(',')); t[i,j]=F(pint(n,den),den)
    return U,S0,C,R0,t
def sqrt_up(x,s=10**15):                                # rational >= sqrt(x)
    x=F(x); r=F(isqrt(x.numerator*s*s//x.denominator)+1,s); assert r*r>=x; return r
def sqrt_dn(x,s=10**15):
    x=F(x); r=F(isqrt(x.numerator*s*s//x.denominator),s); assert r*r<=x; return r
def ceil_div(a,b): return -((-a)//b)
def kernel(bu,M=M,N=N):
    """exact 2*2^(2 SH)*I_trunc from the scaled integers bu[i,j] (upper bounds of beta)"""
    here=os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as d:
        s=f'{M} {N}\n'+'\n'.join(str(bu[i,j]) for i in range(M+1) for j in range(i+1))
        try:
            subprocess.run(['gcc','-O3','-march=native','-o',d+'/conv',here+'/conv.c'],check=True)
            out=subprocess.run([d+'/conv'],input=s,capture_output=True,text=True,check=True).stdout.split('\n')
        except FileNotFoundError: raise CannotRun('gcc or the compiled program was not found')
        except (OSError,subprocess.CalledProcessError) as e: raise CannotRun(f'conv.c could not be compiled or run: {e}')
    r={}
    for l in out:
        if l: i,j,h,lo=map(int,l.split()); r[i,j]=(h<<64)+lo
    assert set(r)=={(i,j) for i in range(1,N+1) for j in range(i+1)}
    return r
def slow(bu,p,q,M=M):                                       # the same sum in Python, used to cross-check the kernel
    b=lambda x,y:bu[max(abs(x),abs(y)),min(abs(x),abs(y))]; t=0; R=M//2
    for ci in range(-R,R+1):
        for cj in range(-R,R+1):
            if (ci,cj) in((0,0),(p,q)): continue
            nb=[(ci+e,cj+f) for e,f in ORB if (ci+e,cj+f) not in((0,0),(p,q))]
            l1=[b(p-x,q-y) for x,y in nb if ci*ci+cj*cj<=(p-x)**2+(q-y)**2]
            l2=[b(x,y) for x,y in nb if x*x+y*y>(p-ci)**2+(q-cj)**2]
            t+=b(ci,cj)*(sum(l1)+max(l1,default=0))+b(p-ci,q-cj)*(sum(l2)+max(l2,default=0))
    return t
def gain(u):                                            # rational bounds G_dn <= G(u) <= G_up
    h_up=2*u+sqrt_up(6); h_dn=2*u+sqrt_dn(6)
    G=(sqrt_dn(h_up**2+16)-h_up)/2                      # sqrt(h^2+16)-h decreases in h
    Gu=(sqrt_up(h_dn**2+16)-h_dn)/2
    assert 0<G<=Gu and G*G+G*h_up<=4 and Gu*Gu+Gu*h_dn>=4   # G solves G^2+Gh=4
    return G,Gu
def D_lower(U,kind,U0,S0):                              # lower bound of the bound D(U) given by one certificate, U >= U0
    a,au=gain(U0/2); b,bu=gain(U/2)
    if kind=='link': return S0+(U-U0)/2+b-au if U>U0 else S0            # S0 stands for D_1
    return U/2+b-4-S0*(U0+2*au-a/4)/(U+2*b-bu/4)
def check(path,ncross=5,out=print):
    U,S0,C,R0,t=load(path); u=U/2
    r2u=sqrt_up(2); G,Gu=gain(u); g_up=Gu/4
    beta=lambda x,y:(lambda i,j: t[i,j] if i<=R0 else C/F(i*i+j*j)**2)(max(abs(x),abs(y)),min(abs(x),abs(y)))
    tab={(i,j):(beta(i,j) if i else F(0)) for i in range(M+1) for j in range(i+1)}
    mult=lambda i,j: (4 if j in(0,i) else 8) if i else 1
    tail=lambda k: 8*C*(F(1,k**3)+F(1,2*k*k))           # >= sum_{|z|_inf>=k} C/|z|^4 for k>R0
    assert M//2-N>R0
    bu={k:ceil_div(v.numerator<<SH,v.denominator) for k,v in tab.items()}
    tot=sum(mult(*k)*v for k,v in bu.items()); bmax=max(bu.values())
    if not (5*bmax<2**64 and 10*bmax*tot<2**128): die('beta too large for the kernel')
    res={}
    # (S)
    sb=F(tot,1<<SH)+tail(M+1)                           # >= sum of beta
    S=r2u*(F(5,2)*sb-4*F(1,2)*beta(1,0)); res['S']=S; margin=u+G-4-S0; ok=S<=S0 and margin>0
    # (P) region 1
    c0=M//2; omit=F(5,2)*C/c0**4*(tail(c0+1)+tail(c0+1-N))
    I=kernel(bu)
    rnd=random.SystemRandom(); pts=[(1,0)]
    for _ in range(ncross): i=rnd.randint(1,N); pts.append((i,rnd.randint(0,i)))
    for B in pts:
        if I[B]!=slow(bu,*B): die('kernel cross-check failed')
    worst=None
    for i in range(1,N+1):
        for j in range(i+1):
            adj=(i+j==1); b=tab[i,j]
            H=sum(beta(i+e,j+f) for e,f in ORB if (i+e,j+f)!=(0,0))
            d=(2*(u+G)-(g_up if adj else 0))*b-2*H-(r2u if adj else 0)-r2u*(F(I[i,j],1<<(2*SH+1))+omit)
            if d<0: ok=False
            q=float(d/b)
            if worst is None or q<worst[0]: worst=(q,(i,j))
    # (P) region 2
    rho=F(N+1); lim=rho/2
    assert N>=R0+1 and (lim-1)**2>2*R0*R0 and 2*K*K<=lim*lim
    x=(2*rho+1)/rho**2; hop=4-8/rho**2+3*(8*rho**2+4)/rho**4/(1-x)**4
    Gs=lambda q:((1+q*q)**2+4*q*q)/(1-q*q)**4
    near=F(0)
    for i in range(1,K+1):
        for j in range(i+1):
            w=sqrt_up(i*i+j*j,10**6); near+=mult(i,j)*tab[i,j]*(2*Gs((w+1)/rho)+Gs(w/rho)/2/(1-1/(rho-w))**4)
    near+=tail(K+1)*(2*Gs(F(1,2)+1/rho)+Gs(F(1,2))/2/(1-1/lim)**4) if K>=R0 else die('K<R0')
    k0=isqrt(int(rho*rho/8)); assert k0>R0              # |w|>rho/2  =>  |w|_inf>rho/sqrt8>=k0
    rest=40*tail(k0)
    far=2*(u+G)-2*hop-r2u*2*(near+rest); ok&=far>=0
    # (R)
    rr=min(beta(i+e,j+f)/tab[i,j] for i in range(1,N+2) for j in range(i+1) for e,f in ORB if (i+e,j+f)!=(0,0))
    rr=min(rr,1/(1+1/rho)**4); ok&=rr>=g_up/2
    res.update(margin=margin,ok=ok,U=U,S0=S0,cmp=S0*(U+2*Gu-G/4))
    out(f'U_0 = {U}, S0 = {S0}, R0 = {R0}, C = {C}; N = {N}, M = {M}, K = {K}')
    out(f'kernel recomputed at B = {pts}')
    out(f'(S) S <= {float(S):.9f} {"<=" if S<=S0 else ">"} S0; D(U_0) = u+G-4-S0 >= {float(margin):.9f}; S0(2f-g) <= {float(S0*(U+2*Gu-G/4)):.4f}')
    out(f'(P) |B|_inf <= {N}: smallest slack/beta = {worst[0]:.3e} at B = {worst[1]}')
    out(f'(P) |B|_inf >  {N}: slack/beta >= {float(far):.6f}  (hop {float(hop):.5f}, near {float(near):.5f}, rest {float(rest):.5f})')
    out(f'(R) smallest neighbour ratio >= {float(rr):.5f}, needed {float(g_up/2):.5f}')
    out('ACCEPT' if ok else 'REJECT')
    return res
def down(x,k=1000): return f'{x.numerator*k//x.denominator/k:.3f}'
def is_link(path):
    with open(path) as f: c=json.load(f)
    return type(c) is dict and 'link' in c
def main(args):
    other=args[:1]==['--other']; paths=args[1:] if other else args
    if not paths or any(p.startswith('-') for p in paths): print(__doc__.split('\n\n')[1]); return 2
    if not __debug__: print('VERDICT: NOT CHECKED (run without python -O)'); return 3
    acc=[]; bad=0
    for p in paths:
        print('==',p)
        try:
            if is_link(p): import check_links; r=check_links.check(p); key=('link',r['U'],r['D1'])
            else: r=check(p); key=('pair',r['U'],r['S0'])
        except CannotRun as e: print(e); print('VERDICT: NOT CHECKED (the program could not be run)'); return 3
        except (ValueError,AssertionError,KeyError,OSError,RecursionError) as e: print('REJECT (invalid certificate or failed precondition):',repr(e)); bad+=1; continue
        if r['ok']: acc.append(key)
        else: bad+=1
    if bad: print(f'VERDICT: REJECTED ({bad} of {len(paths)} files)'); return 1
    print('== D(U), rounded down; in brackets the bound sqrt((U/2-4)^2-32) of arXiv:2612.19847, rounded down')
    for U in ('15','15.2','15.5','15.8','16','17','18','19.32','20','24','32','40'):
        U=F(U); d=[D_lower(U,*k) for k in acc if U>=k[1]]; x=(U/2-4)**2-32
        if d: print(f'U = {float(U):6.2f}  D >= {down(max(d)):>6}   ['+(down(sqrt_dn(x)) if x>0 and U>8 else '-')+']')
    if other: print('VERDICT: files accepted, but this run (--other) does not prove Theorem 1'); return 4
    if len(paths)==3 and set(acc)==REQUIRED: print('VERDICT: THEOREM 1 CERTIFIED'); return 0
    print('VERDICT: files accepted, but they are not the three certificates required by Theorem 1'); return 1
if __name__=='__main__':
    sys.modules['check']=sys.modules['__main__']               # check_links.py uses the functions and exceptions of this file
    sys.exit(main(sys.argv[1:]))
