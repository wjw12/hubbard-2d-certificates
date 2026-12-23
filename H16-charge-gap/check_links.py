"""Exact check of a certificate with link functions (Theorem 1, U_1 = 15), called by check.py; standard library, conv.c and ctx.c.

Certificate (JSON object, exactly these keys)
  "U", "D", "C", "Q" : strings "p" or "p/q" (positive rationals); U and D are U_1 and D_1 of Theorem 1, 0 < Q <= 1/2
  "R0", "den", "RB", "RA", "W", "BM" : positive integers       "beta" : as in check.py (R0 <= 80)
  "link" : {"P;A;P'": [n, k]}, P and P' = "x,y" or "far", A = "x,y":  G(P,A,P') = n/2^24, phi(P,A,P') = k/2^24, one entry per orbit of the
  square group and of the reversal (G symmetric, phi antisymmetric); without an entry G = 1, phi = 0.
Verified: (C1), (C2), (C3) of Section 7 of proof.md, by the finite list of inequalities of Section 8.
Python computes rational bounds of all constants and of beta and passes them as fixed-point integers to ctx.c, which rounds every product in the safe direction."""
import json, os, random, re, subprocess, tempfile
from fractions import Fraction as F
import check as base
from check import SH, CannotRun, die, sqrt_up, ceil_div, gain
N=200; Q60,Q58,Q24=1<<60,1<<58,1<<24
fl=lambda x,s:x.numerator*s//x.denominator
ce=lambda x,s:ceil_div(x.numerator*s,x.denominator)
def load(path):
    def pairs(p):
        d=dict(p)
        if len(d)!=len(p): die('duplicate key')
        return d
    c=json.load(open(path),object_pairs_hook=pairs)
    if type(c) is not dict or set(c)!={'U','D','C','Q','R0','den','RB','RA','W','BM','beta','link'}: die('wrong keys')
    def rat(s):
        if type(s) is not str or not re.fullmatch(r'[0-9]{1,30}(/[1-9][0-9]{0,29})?',s): die('bad rational')
        q=F(s)
        if q<=0: die('rational not positive')
        return q
    def integer(n,lo,hi):
        if type(n) is not int or not lo<=n<=hi: die('bad integer')
        return n
    U,D,C,Q=(rat(c[k]) for k in ('U','D','C','Q')); R0=integer(c['R0'],1,80); den=integer(c['den'],1,10**30)
    RB=integer(c['RB'],1,4); RA=integer(c['RA'],1,1); W=integer(c['W'],RB,8); BM=integer(c['BM'],RB+1,14)
    if not 8<U<=1000 or C>10 or Q>F(1,2): die('U, C or Q out of range')
    if not ((W+1)**2>2*RB*RB and BM*BM>8*RB*RB): die('W or BM too small')
    if type(c['beta']) is not dict or set(c['beta'])!={f'{i},{j}' for i in range(1,R0+1) for j in range(i+1)}: die('beta table incomplete or with extra entries')
    t={tuple(map(int,k.split(','))):F(integer(n,1,den),den) for k,n in c['beta'].items()}
    nb=(2*RB+1)**2+1; na=(2*RA+1)**2
    ib=lambda z:nb-1 if z=='far' else (z[0]+RB)*(2*RB+1)+z[1]+RB
    G=[Q24]*(nb*na*nb); P=[0]*(nb*na*nb); done={}
    def point(s,r):
        if not re.fullmatch(r'-?[0-9],-?[0-9]',s): die('bad vector')
        z=tuple(map(int,s.split(',')))
        if z==(0,0) or max(abs(z[0]),abs(z[1]))>r: die('vector out of range')
        return z
    if type(c['link']) is not dict: die('link')
    for k,v in c['link'].items():
        p=k.split(';')
        if len(p)!=3 or type(v) is not list or len(v)!=2: die('bad link entry')
        l,r=('far' if s=='far' else point(s,RB) for s in (p[0],p[2])); a=point(p[1],RA); g=integer(v[0],1,Q24); f=integer(v[1],-(1<<28),1<<28)
        for h in range(8):
            def act(z):
                if z=='far': return z
                x,y=z
                if h&4: x,y=y,x
                return (-x if h&1 else x,-y if h&2 else y)
            L,A,R=act(l),act(a),act(r); ia=(A[0]+RA)*(2*RA+1)+A[1]+RA
            for i,q in (((ib(L)*na+ia)*nb+ib(R),(g,f)),((ib(R)*na+ia)*nb+ib(L),(g,-f))):
                if done.setdefault(i,(k,q))!=(k,q): die('contradictory link entries')
                G[i],P[i]=q
    return U,D,C,Q,R0,RB,RA,W,BM,t,G,P
def check(path,ncross=3,out=print):
    U,D,C,Q,R0,RB,RA,W,BM,t,G,P=load(path); u=U/2; r2u=sqrt_up(2); g0,g0u=gain(u); f=u+g0; gu=g0u/4; K=max(40,R0); M=2*(N+R0+20)
    beta=lambda x,y:(lambda i,j: t[i,j] if i<=R0 else C/F(i*i+j*j)**2)(max(abs(x),abs(y)),min(abs(x),abs(y)))
    tab={(i,j):(beta(i,j) if i else F(0)) for i in range(M+1) for j in range(i+1)}
    mult=lambda i,j: (4 if j in(0,i) else 8) if i else 1
    tail=lambda k: 8*C*(F(1,k**3)+F(1,2*k*k))                   # >= sum_{|z|_inf>=k} C/|z|^4 for k>R0
    c0=M//2; assert c0-N>R0
    bu={k:ce(v,1<<SH) for k,v in tab.items()}; tot=sum(mult(*k)*v for k,v in bu.items()); bmax=max(bu.values())
    if not (5*bmax<2**64 and 10*bmax*tot<2**128 and tot<4<<SH): die('beta too large for the programs')
    S=F(5,2)*(F(tot,1<<SH)+tail(M+1))-2*beta(1,0)               # >= sum_b beta(b)(n_b+1)/2
    omit=F(5,2)*C/c0**4*(tail(c0+1)+tail(c0+1-N)); I=base.kernel(bu,M,N)
    rnd=random.SystemRandom(); pts=[(1,0)]
    for _ in range(ncross): i=rnd.randint(1,N); pts.append((i,rnd.randint(0,i)))
    for B in pts:
        if I[B]!=base.slow(bu,*B,M): die('kernel cross-check failed')
    # |B|_inf > N: lower bound of T(B)/beta(B), and bounds of beta(B-v)/beta(B) for |v| <= m and |v| = 1
    rho=F(N+1); lim=rho/2; assert N>=R0+1 and (lim-1)**2>2*R0*R0 and 2*K*K<=lim*lim and K>=R0
    x=(2*rho+1)/rho**2; hop=4-8/rho**2+3*(8*rho**2+4)/rho**4/(1-x)**4
    Gs=lambda q:((1+q*q)**2+4*q*q)/(1-q*q)**4; H=lambda q:(1/(1+q*q)**2+Gs(q))/2; near=F(0)
    for i in range(1,K+1):
        for j in range(i+1): w=sqrt_up(i*i+j*j,10**6); near+=mult(i,j)*tab[i,j]*(2*H((w+1)/rho)+H(w/rho)/2/(1-1/(rho-w))**4)
    near+=tail(K+1)*(2*H(F(1,2)+1/rho)+H(F(1,2))/2/(1-1/lim)**4)
    rest=40*4*C/(lim-F(1,2))**2                                 # 4C/(r-1/2)^2 >= sum_{|w|>r} C/|w|^4
    far=2*f-2*hop-r2u*2*(near+rest)
    m=sqrt_up(2)*W+1; assert rho-m>sqrt_up(2)*R0 and rho>2*m; rlo,rhi,slo,shi=1/(1+m/rho)**4,1/(1-m/rho)**4,1/(1+1/rho)**4,1/(1-1/rho)**4
    a=Q/(1+2*Q); b=Q/2/(1-Q); RG=N+W+4
    inp=[RB,RA,W,BM,N,fl(f,Q58),ce(gu/2,Q58),ce(D,Q58),ce(r2u,Q60),fl(2/r2u,Q60),ce(S,Q60),fl(rlo,Q60),ce(rhi,Q60),fl(slo,Q60),ce(shi,Q60),fl(far,Q58),
         ce(Q*r2u/2,Q60),fl(Q/r2u,Q60),ce((a+b)/3,Q60),fl(a,Q60)]
    for i in range(RG+1):
        for j in range(i+1): inp+=[ce(tab[i,j],Q60),fl(tab[i,j],Q60)]
    for i in range(1,N+1):
        for j in range(i+1): inp.append(ce(F(I[i,j],1<<(2*SH+1))+omit,Q60))
    if max(inp)>=1<<63 or min(inp)<=-(1<<62) or ce(D,Q58)>=1<<62 or fl(far,Q58)>=1<<62 or ce(max(tab.values()),Q60)>Q60: die('a number is out of the range of ctx.c')
    inp+=G+P; here=os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as d:
        try:
            subprocess.run(['gcc','-O3','-march=native','-w','-o',d+'/ctx',here+'/ctx.c'],check=True)
            o=subprocess.run([d+'/ctx'],input='\n'.join(map(str,inp)),capture_output=True,text=True,check=True).stdout.split('\n')
        except FileNotFoundError: raise CannotRun('gcc or the compiled program was not found')
        except (OSError,subprocess.CalledProcessError) as e: raise CannotRun(f'ctx.c could not be compiled or run: {e}')
    r=[l.split() for l in o if l]; assert [l[0] for l in r]==list('012345') and all(int(l[2])>0 for l in r)
    ok=all(l[1]=='0' for l in r)
    name=[f'(C1) |B|_inf <= {BM}, all pairs of contexts','(C2) all contexts',f'(C1) {BM} < |B|_inf <= {N}, inequality (2)',f'(C1) |B|_inf > {N}, inequality (2)']
    out(f'U_1 = {U}, D_1 = {D}, Q = {Q}, C = {C}, R0 = {R0}, RB = {RB}, RA = {RA}, W = {W}, BM = {BM}; N = {N}, M = {M}, K = {K}')
    out(f'kernel recomputed at B = {pts}; sqrt2 sum beta(b)(n_b+1)/2 <= {float(r2u*S):.6f}')
    for l,s in zip(r,name): out(f'{s}: {l[2]} inequalities, {l[1]} violated, smallest slack/beta = {l[3]} at ({l[4]},{l[5]})')
    out(f'      T(B)/beta(B) >= {float(far):.4f} for |B|_inf > {N}  (hop {float(hop):.5f}, near {float(near):.5f}, rest {float(rest):.5f})')
    out(f'(C3) {r[4][2]} hops, {r[4][1]} violated, smallest ratio to the needed value = {r[4][3]}')
    if r[5][1]!='0': out('a product in ctx.c is out of the 64-bit range')
    out('ACCEPT' if ok else 'REJECT')
    return dict(ok=ok,U=U,D1=D)
if __name__=='__main__':
    import sys
    sys.exit(0 if check(sys.argv[1])['ok'] else 1)
