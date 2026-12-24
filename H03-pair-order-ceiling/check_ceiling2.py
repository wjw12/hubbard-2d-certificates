#!/usr/bin/env python3
"""Check of a ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model
H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.  Certificates may hold blocks of plane waves.
usage: check_ceiling2.py inputs.json [--save lines.json]
         full check.  The last line is the verdict.  Exit code 0 only if every certificate is accepted and the family covers all mu.
       check_ceiling2.py --one certificate.npz
         one certificate (at one mu, not a middle one) and the lower bound that it gives.  No statement about A: exit code 2.
       check_ceiling2.py inputs.json --lines lines.json
         arithmetic with other energies, no certificate is read, never a check: exit code 2.
       --expand (with the first two): the linked entries of the plane-wave blocks are multiplied out as well, instead of being left out by
         the rule of Section 6; slower, same result.
inputs.json: U, e_upper = [[density, upper bound of e(density)], ...] including 7/8, e_lower = ["7/8", lower bound of e(7/8)], families = [{ends: files at increasing mu,
middles: one file per interval}, ...]; file names relative to inputs.json.  The energy bounds are assumptions here; they have their own proofs.
"proof.md" is the proof of the first version (local blocks, parts 1 to 3); "Section n" without a file name is a section of proof_waves.md.

What is exact and what is not: the operator identity, the window, all sums over orbits and the last step (part 3) use integers and rational
numbers.  Only the positivity of the matrices of plane waves and of the neutral block is decided in double precision, with a proved bound
of the rounding errors (Section 9).

phi = ONE translation-invariant state of the infinite lattice with density exactly 7/8, energy e(7/8) per site and pair field phi(Delta_0) >= A/2,
obtained from the ground states of the tori (Section 1).  So it minimises e - mu n for every mu in the subdifferential of e(n) at n = 7/8.
It is averaged over spin rotations, complex conjugation and the point group D4 in which the elements that exchange the axes are combined
with c -> i c; this keeps density, energy and pair field.  It need not have a definite particle number.  F = phi(c_{(0,0)u} c_{(1,0)d}) >= 0.
phi([H-mu N,A]) = 0 and phi(X+[H-mu N,X]) >= 0 for local A and X.  All commutators are those of H - mu N, without a pair field.
Part 1, one certificate (mu_c, lambda, operators O_i, multipliers l_A, blocks).  A block is one of
   local:  operators, group of point operations with a character, integer matrix R;  S = sum_ij (R^T R)_ij sum_g chi_j(g) O_i+ g(O_j),
           for blocks of kind 1 with g([H-mu_c N,O_j]) in place of g(O_j);
   waves:  operators O_a of one parity, charges may be mixed, entries (a,b,r;V) and their 16 images under the point group and the adjoint;
           S = sum_r sum_ab Y_ab(r) O_a+ T_r O_b, accepted if sum_r Y(r)/F(r) exp(-ikr) >= 0 at all points of an M x M grid (Section 4),
           F = overlap of two windows of side M - range.  Linked entries (odd operators with disjoint supports): Y_ab(r) and its partner under
           exchange of the two operators cancel in phi, the sign depends on the charges (Section 6); they enter the positivity only;
   centred waves: the same for even operators O_a - phi(O_a); with the matrix G = (unit, linear; linear^T, sum_r Y(r)) >= 0 the block gives
           S + unit + 2 sum_a linear_a O_a, with phi >= 0 (Section 4).
     e - lambda F - sum of all S - sum_A l_A [H - mu_c N, A]   =   r_1 + r_n n_up + sum_m r_m m      (normal ordering, symmetries of phi)
   |phi(m)| <= 1/2 for every monomial m = c+_P c_Q with P != Q, and <= 1 for P = Q.  Hence at mu = mu_c
   lambda F <= e(phi) - c - nu (n(phi)-7/8),   c = r_1 + r_n 7/16 - sum |r_m| b_m,  nu = r_n/2 (Section 7).
Part 2: write the expression of part 1 without squares of kind 0 as e - lambda F - H_c + mu_c C_c.  For mu = (1-t) mu_1 + t mu_2 the
   combination e - lambda F - [(1-t)H_1+t H_2] + mu [(1-t)C_1+t C_2] = (1-t)^2 E_1 + 2t(1-t) E_m + t^2 E_2 with
   E_m = e - lambda F - (H_1+H_2)/2 + (mu_2 C_1 + mu_1 C_2)/2, for which a middle certificate gives a third lower bound (Section 2).
   e(phi) <= e_up(n') + mu (n(phi) - n') for all n'.
Part 3: with n(phi) = 7/8, for every mu of the window and every n' of the list,  lambda F <= e_up(n') - mu (n'-7/8) - lower bound of part 1 or 2
   at n = 7/8 (the slopes nu are not used).  A <= sqrt(8) F, maximum over mu of the minimum over families and n'.  A piece of the window where
   this is negative is excluded: no mu there is a subgradient at 7/8 (Section 8).
Input rules: every number is checked for type and range before it is used, and magnitudes are added in floating point so that the program
stops before a 64-bit sum can reach 2^62.  Text from a file is printed only after everything but plain characters is taken out of it."""
import sys,os,re,json,time,math,builtins,warnings,numpy as np,numba as nb,mpmath
from fractions import Fraction as F
T0=time.time()
def print(*a,**k): builtins.print(*[re.sub('[^ -~]','?',str(x)) for x in a],**k)          # nothing but plain characters reaches the terminal: no line break, no control sequence
warnings.showwarning=lambda m,*a,**k: print('warning:',clean(m),file=sys.stderr)
def clean(s): return re.sub('(?i)verdict','v_rdict',re.sub('[^ -~]','?',str(s)))          # text from a file cannot start a new line or imitate the verdict
def fail(m): print('VERDICT: REJECTED:',clean(m),flush=True); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'VERDICT: REJECTED: malformed file or failed assertion ({t.__name__}: {clean(v)[:200]})',flush=True)
sys.excepthook=malformed
def integer(x,lo,hi,what):
  if type(x) is not int or not lo<=x<=hi: fail(f'{what} must be an integer in [{lo}, {hi}], got {str(x)[:40]}')
  return x
def rational(x,what):
  if type(x) is not str or not re.fullmatch(r'-?[0-9]{1,12}(/[0-9]{1,12}|\.[0-9]{1,12})?',x): fail(f'{what}: not a rational number')
  return F(x)
def keys(d):
  k=[a for a,_ in d]
  if len(set(k))<len(k): fail('repeated key in the file')
  return dict(d)
def noninteger(x): fail(f'non-integer number {x[:40]} in the file')
G=np.array([(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)],dtype=np.int64)
B1=lambda g: 1 if g<4 else -1                                  # sign of x^2-y^2 under g
def gmul(a,b): A,B=G[a].reshape(2,2),G[b].reshape(2,2); return next(i for i in range(8) if (G[i].reshape(2,2)==A@B).all())
# orbital = ((x+16)*32+(y+16))*2+spin ; a monomial is c+_{P[0]}..c+_{P[k-1]} c_{Q[0]}..c_{Q[l-1]}
def orb(s,x,y):
  if not(s in(0,1) and -15<=x<=15 and -15<=y<=15): fail('orbital outside the coded range')
  return ((x+16)*32+(y+16))*2+s
@nb.njit
def tr(o,G,g):
  s=o&1; y=((o>>1)&31)-16; x=(o>>6)-16; return ((G[g,0]*x+G[g,1]*y+16)*32+(G[g,2]*x+G[g,3]*y+16))*2+s
@nb.njit
def sort_sign(a,k):                                            # insertion sort; 0 if two entries agree
  s=1
  for i in range(1,k):
    j=i
    while j>0 and a[j]<a[j-1]: a[j],a[j-1]=a[j-1],a[j]; s=-s; j-=1
  for i in range(1,k):
    if a[i]==a[i-1]: return 0
  return s
@nb.njit
def encode(P,k,Q,l):                                           # translate to the corner; 9 bits per orbital (4+4+1), leading 1
  mx=99;my=99
  for i in range(k): mx=min(mx,P[i]>>6); my=min(my,(P[i]>>1)&31)
  for i in range(l): mx=min(mx,Q[i]>>6); my=min(my,(Q[i]>>1)&31)
  a=1;b=1
  for i in range(k):
    x=(P[i]>>6)-mx; y=((P[i]>>1)&31)-my
    if x>15 or y>15: return -1,-1
    a=(a<<9)|(x<<5)|(y<<1)|(P[i]&1)
  for i in range(l):
    x=(Q[i]>>6)-mx; y=((Q[i]>>1)&31)-my
    if x>15 or y>15: return -1,-1
    b=(b<<9)|(x<<5)|(y<<1)|(Q[i]&1)
  return a,b
@nb.njit
def add(tab,cnt,a,b,h,l):
  m=tab.shape[0]-1; i=((a*0x1E3779B97F4A7C15)^(b*0x3F58476D1CE4E5B9)); i=(i^(i>>29))&m
  while tab[i,0]!=0 and not(tab[i,0]==a and tab[i,1]==b): i=(i+1)&m
  if tab[i,0]==0: tab[i,0]=a;tab[i,1]=b;cnt[0]+=1
  tab[i,2]+=h; tab[i,3]+=l
@nb.njit
def mul(tab,cnt,P1,k1,Q1,l1,P2,k2,Q2,l2,h,l,first=0):
  """add (h 2^30 + l) * (c+_P1 c_Q1)(c+_P2 c_Q2), normal ordered by Wick's theorem: c_Q1 c+_P2 = sum over contracted common orbitals.
  first=1 leaves out the term without contractions: it is the same for A B and B A if one of them is even, so it cancels in commutators"""
  ia=np.zeros(8,np.int64); ib=np.zeros(8,np.int64); nc=0
  for i in range(l1):
    for j in range(k2):
      if Q1[i]==P2[j]: ia[nc]=i; ib[nc]=j; nc+=1
  P=np.zeros(16,np.int64); Q=np.zeros(16,np.int64); sq=np.zeros(16,np.int64)
  for mask in range(first,1<<nc):
    ca=0;cb=0;p=0
    for c in range(nc):
      if mask>>c&1: ca|=1<<ia[c]; cb|=1<<ib[c]; sq[p]=ia[c]; sq[p+1]=l1+ib[c]; p+=2    # target order: pairs, rest of c+, rest of c
    kp=0;kq=0
    for i in range(k1): P[kp]=P1[i];kp+=1
    for j in range(k2):
      if not cb>>j&1: sq[p]=l1+j;p+=1; P[kp]=P2[j];kp+=1
    for i in range(l1):
      if not ca>>i&1: sq[p]=i;p+=1; Q[kq]=Q1[i];kq+=1
    for i in range(l2): Q[kq]=Q2[i];kq+=1
    if kp>6 or kq>6: return 1                                  # code words hold at most six orbitals
    s=1
    for i in range(p):
      for j in range(i): 
        if sq[j]>sq[i]: s=-s
    s*=sort_sign(P,kp)
    if s==0: continue
    s*=sort_sign(Q,kq)
    if s==0: continue
    a,b=encode(P,kp,Q,kq)
    if a<0: return 1
    add(tab,cnt,a,b,s*h,s*l)
  return 0
@nb.njit
def block(tab,cnt,G,gs,ch,ptr,co,kk,PP,ll,QQ,ptr2,co2,kk2,PP2,ll2,QQ2,Xh,Xl,wt,sab):
  """add - sum_ij X_ij wt_j sum_g ch[j,g] O_i^+ g(O2_j);  ch[j,g] = character of operator j; X = Xh 2^30 + Xl"""
  n=len(ptr)-1; P1=np.zeros(8,np.int64);Q1=np.zeros(8,np.int64);P2=np.zeros(8,np.int64);Q2=np.zeros(8,np.int64)
  for i in range(n):
    for a in range(ptr[i],ptr[i+1]):
      k1=ll[a]; l1=kk[a]                                        # adjoint: c+_{Q reversed} c_{P reversed}
      for x in range(k1): P1[x]=QQ[a,k1-1-x]
      for x in range(l1): Q1[x]=PP[a,l1-1-x]
      for j in range(n):
        for b in range(ptr2[j],ptr2[j+1]):
          f=-co[a]*co2[b]*wt[j]                                 # |f| <= 2^10 * 2^20 * 2^3
          if f==0: continue
          sab+=abs(float(f))*(abs(float(Xh[i,j]))+2.**30)*len(gs)*64.
          if sab>=2.**62: return -3.
          for g in range(len(gs)):
            for x in range(kk2[b]): P2[x]=tr(PP2[b,x],G,gs[g])
            for x in range(ll2[b]): Q2[x]=tr(QQ2[b,x],G,gs[g])
            if mul(tab,cnt,P1,k1,Q1,l1,P2,kk2[b],Q2,ll2[b],f*ch[j,g]*Xh[i,j],f*ch[j,g]*Xl[i,j]): return -1.
      if cnt[0]*2>tab.shape[0]: return -2.
  return sab
@nb.njit
def decode(a,P):
  k=0
  while (a>>(9*(k+1)))>0: k+=1
  for i in range(k): v=(a>>(9*(k-1-i)))&511; P[i]=(((v>>5)&15)*32+((v>>1)&15))*2+(v&1)
  return k
@nb.njit
def canon(a,b,G):
  """smallest code among the 32 images under D4, spin flip and h.c.; sign 0 if the monomial is minus itself.
  Charge q = 2m: the spin flip has the sign (-1)^m and the point operation g the sign B1(g)^m (g<4: +1, g>=4: -1)."""
  P=np.zeros(16,np.int64);Q=np.zeros(16,np.int64);A=np.zeros(16,np.int64);B=np.zeros(16,np.int64)
  k=decode(a,P); l=decode(b,Q); ba=-1;bb=-1;bs=0;zero=False
  if (k-l)%2!=0: return a,b,0                                   # odd operators have expectation zero
  od=(abs(k-l)//2)%2==1
  for hc in range(2):
    for g in range(8):
      for f in range(2):
        if hc==0: k1,l1=k,l
        else: k1,l1=l,k
        for i in range(k1): A[i]=tr((P[i] if hc==0 else Q[l-1-i])+16*2*32+16*2,G,g)^f      # shift (0..15) -> centred 5-bit fields
        for i in range(l1): B[i]=tr((Q[i] if hc==0 else P[k-1-i])+16*2*32+16*2,G,g)^f
        s=sort_sign(A,k1)*sort_sign(B,l1); x,y=encode(A,k1,B,l1)
        if od:
          if f==1: s=-s
          if g>=4: s=-s
        if ba<0 or x<ba or (x==ba and y<bb): ba,bb,bs,zero=x,y,s,False
        elif x==ba and y==bb and s!=bs: zero=True
  return ba,bb,(0 if zero else bs)
@nb.njit
def canon_all(A,B,G):
  o=np.zeros((len(A),3),np.int64)
  for i in range(len(A)): o[i,0],o[i,1],o[i,2]=canon(A[i],B[i],G)
  return o
def arr(v):
  if len(v)>8: fail('operator too long')
  return np.array(list(v)+[0]*(8-len(v)),np.int64)
def monomial(m,most):                                         # [[0 creation / 1 annihilation, spin, x, y], ...], creation operators first
  if type(m) is not list or len(m)>most: fail('operator format')
  for o in m:
    if type(o) is not list or len(o)!=4: fail('operator format')
    integer(o[0],0,1,'operator type'); integer(o[1],0,1,'spin'); integer(o[2],-15,15,'coordinate'); integer(o[3],-15,15,'coordinate')
  if [o[0] for o in m]!=sorted(o[0] for o in m): fail('creation operators must come first')
  return [orb(o[1],o[2],o[3]) for o in m if o[0]==0],[orb(o[1],o[2],o[3]) for o in m if o[0]==1]
cc={}
def can(P,Q):
  """canonical representative (key,sign) of c+_P c_Q"""
  a,b=np.array(list(P)+[0],np.int64),np.array(list(Q)+[0],np.int64); s=sort_sign(a,len(P))*sort_sign(b,len(Q))
  if not s: return None,0
  k=encode(a,len(P),b,len(Q))
  if k[0]<0: fail('range')
  if k not in cc: cc[k]=canon(k[0],k[1],G)
  x,y,t=cc[k]; return (x,y),s*t
def hterms(sites):
  """hopping bonds (both directions, both spins) that touch the sites"""
  hb=set()
  for x,y in sites:
    for d in((1,0),(-1,0),(0,1),(0,-1)): w=(x+d[0],y+d[1]); hb|={((x,y),w),(w,(x,y))}
  return [(orb(s,*a),orb(s,*b)) for a,b in hb for s in(0,1)]
site=lambda o:((o>>6)-16,((o>>1)&31)-16)
def ssort(v):
  v=list(v); s=1
  for i in range(1,len(v)):
    j=i
    while j>0 and v[j]<v[j-1]: v[j],v[j-1]=v[j-1],v[j]; s=-s; j-=1
  return tuple(v),(0 if any(v[i]==v[i-1] for i in range(1,len(v))) else s)
def pmul(o,A,B,v):
  """o += v A B for A=(P1,Q1), B=(P2,Q2): move the creation operators of B to the left one by one (absolute positions kept)"""
  (P1,Q1),(P2,Q2)=A,B
  if not P2 or not Q1:
    P,s=ssort(P1+P2); Q,t=ssort(Q1+Q2)
    if s*t: o[P,Q]=o.get((P,Q),0)+s*t*v
    return
  q,p=Q1[-1],P2[0]                                              # c_q c+_p = delta - c+_p c_q
  if q==p: pmul(o,(P1,Q1[:-1]),(P2[1:],Q2),v)
  # - c+_P1 c_{Q1 without q} c+_p c_q c+_{P2 rest} c_Q2 : first move c+_p to the left through Q1, then c_q through P2 rest
  t={}; pmul(t,(P1,Q1[:-1]),((p,),()),1); u={}; pmul(u,((),(q,)),(P2[1:],Q2),1)
  for a,x in t.items():
    for b,y in u.items(): pmul(o,a,b,-v*x*y)
def comm(p,U):
  """[H,O] for a polynomial {(P,Q):coef}"""
  o={}
  for m,c in p.items():
    S={site(x) for x in m[0]+m[1]}
    for a,b in hterms(S): pmul(o,((a,),(b,)),m,-c); pmul(o,m,((a,),(b,)),c)
    for x in S: d=((orb(0,*x),orb(1,*x)),(orb(1,*x),orb(0,*x))); pmul(o,d,m,c*U); pmul(o,m,d,-c*U)
  return {k:v for k,v in o.items() if v}
# ---- blocks of plane waves (Sections 4 to 6)
@nb.njit
def wave_terms(tab,cnt,ptr,co,kk,PP,ll,QQ,E,V,sh,sab):
  """add - 16 V O_a^+ T_(x,y) O_b for every entry (a,b,x,y); V in units 2^-bits, sh = 2^(60-bits)"""
  P1=np.zeros(8,np.int64);Q1=np.zeros(8,np.int64);P2=np.zeros(8,np.int64);Q2=np.zeros(8,np.int64)
  for n in range(len(V)):
    a,b,d=E[n,0],E[n,1],(E[n,2]*32+E[n,3])*2
    for i in range(ptr[a],ptr[a+1]):
      k1=ll[i]; l1=kk[i]
      for x in range(k1): P1[x]=QQ[i,k1-1-x]
      for x in range(l1): Q1[x]=PP[i,l1-1-x]
      for j in range(ptr[b],ptr[b+1]):
        f=-16*co[i]*co[j]; g=abs(float(f))*abs(float(V[n]))
        if g>=2.**62: return -3.
        w=f*V[n]; h=w//((1<<30)//sh); l=(w-h*((1<<30)//sh))*sh               # w sh = h 2^30 + l
        sab+=(abs(float(h))+2.**30)*64.
        if sab>=2.**62: return -3.
        for x in range(kk[j]): P2[x]=PP[j,x]+d
        for x in range(ll[j]): Q2[x]=QQ[j,x]+d
        if mul(tab,cnt,P1,k1,Q1,l1,P2,kk[j],Q2,ll[j],h,l): return -1.
    if cnt[0]*2>tab.shape[0]: return -2.
  return sab
def normal(d):
  """polynomial translated to the corner, with positive first coefficient: (key, shift, sign)"""
  X=[site(o) for P,Q in d for o in P+Q]; a,b=min(x for x,_ in X),min(y for _,y in X); r={}
  for (P,Q),c in d.items(): (P,s),(Q,t)=ssort([o-(a*32+b)*2 for o in P]),ssort([o-(a*32+b)*2 for o in Q]); r[P,Q]=c*s*t
  it=sorted(r.items()); s=1 if it[0][1]>0 else -1; return tuple((m,s*c) for m,c in it),(a,b),s
def image(d,g,flip=False):
  """sites moved by g, or (flip) adjoint with the two spin labels exchanged"""
  r={}
  for (P,Q),c in d.items():
    if flip: P1,Q1=[o^1 for o in Q[::-1]],[o^1 for o in P[::-1]]                    # (c+_P c_Q)^+ = c+_(Q reversed) c_(P reversed)
    else: P1,Q1=[int(tr(o,G,g)) for o in P],[int(tr(o,G,g)) for o in Q]
    (P1,s),(Q1,t)=ssort(P1),ssort(Q1); r[P1,Q1]=r.get((P1,Q1),0)+c*s*t
  return r
def posdef(H,err,what):
  """H: stack of real symmetric matrices, err: bound of the 2-norm of the deviation from the exact ones.  Proof that the exact ones are positive (Section 9):
  for ANY triangular L, X >= c - |H - c - L L^T| - rounding - err.  L comes from the library, the residual is formed here and its rounding is bounded"""
  n=H.shape[1]; u=2.**-53; g=(n+4)*u/(1-(n+4)*u); d=np.einsum('kii->ki',H); t=abs(d).sum(1); c=2*(g/(1-g)*t*1.01+err)+1e-300
  if not np.isfinite(H).all() or not np.isfinite(c).all() or n>4000: fail(f'overflow: {what}')
  A=H-c[:,None,None]*np.eye(n)
  try: L=np.tril(np.linalg.cholesky(A))
  except np.linalg.LinAlgError: fail(f'not positive: {what}')
  R=A-np.matmul(L,L.transpose(0,2,1)); res=np.sqrt((R*R).sum((1,2)))*(1+1e-8); rnd=1.01*(g*(L*L).sum((1,2))+2*u*(np.sqrt((A*A).sum((1,2)))+abs(d).max(1)+c)); low=(c-res-rnd-err)/c
  if not np.isfinite(low).all() or not (low>1e-3).all(): fail(f'not positive: {what}')
def waves(z,meta,tab,cnt,sab,put,flat,where):
  """adds - S for all blocks of plane waves; checks their positivity"""
  M=integer(meta['grid'],3,2000,'grid'); R=integer(meta['range'],1,40,'range'); bits=integer(meta['bits'],30,50,'bits'); w=M-R; sh=1<<(60-bits); vt={}; fc={}; mpmath.mp.prec=120
  if not 2*R<M: fail('grid too coarse for the range')
  def v(t):                                                    # window: any real function that vanishes for |t| >= w/2 is allowed; t in sixths of the lattice constant
    if abs(t)*2>=6*w: return 0
    if t not in vt: vt[t]=int(mpmath.floor(mpmath.cos(mpmath.pi*abs(t)/(6*w))*2**30))
    return vt[t]
  def f(c,d):                                                  # sum over integers n of v(n+c) v(n+c+d), exact
    k=(c%6,d)
    if k not in fc: fc[k]=sum(v(6*n+k[0])*v(6*n+k[0]+d) for n in range(-w,w+1))
    return fc[k]
  cosi=np.array([float(mpmath.cos(2*mpmath.pi*j/M)) for j in range(M)]); sine=np.array([float(mpmath.sin(2*mpmath.pi*j/M)) for j in range(M)]); W0=[(i,j) for i in range(M//2+1) for j in range(i+1)]; tot=0
  for q,B in enumerate(meta['waves']):
    if type(B) is not dict or type(B['name']) is not str or type(B['centred']) is not bool: fail('format')
    if not re.fullmatch('[A-Za-z0-9_]{1,20}',B['name']): fail('name of a block: 1 to 20 letters, digits or _')
    types=B['types']; cen=B['centre6']; N=len(types); O=[]
    if type(types) is not list or type(cen) is not list or not 1<=N<=2000 or len(cen)!=N: fail('format')
    for c in cen:
      if type(c) is not list or len(c)!=2: fail('centres')
      [integer(x,-60,60,'centre') for x in c]
    for p in types:
      if type(p) is not list or not p: fail('operator format')
      d={}
      for t in p:
        if type(t) is not list or len(t)!=2: fail('operator format')
        integer(t[0],-1024,1024,'operator coefficient'); P,Q=monomial(t[1],6); (P,s),(Q,t_)=ssort(P),ssort(Q)
        if s*t_: d[P,Q]=d.get((P,Q),0)+s*t_*t[0]
      d={a:b for a,b in d.items() if b}
      if len({len(P)-len(Q) for P,Q in d})!=1 or max(map(abs,d.values()))>1024: fail('operator without a definite charge, zero, or too large')
      O.append(d)
    qs=[next(len(P)-len(Q) for P,Q in d) for d in O]; odd=qs[0]%2
    if len({x%2 for x in qs})!=1: fail('even and odd operators in one block')
    if B['centred'] and odd: fail('a centred block holds even operators')
    # the types must be closed under the point group (and, for linked entries, under adjoint with spin exchange) up to sign and translation
    form={}
    for i,d in enumerate(O):
      k,sf,s=normal(d)
      if k in form: fail('repeated type')
      form[k]=(i,sf,s)
    def index(d):
      k,sf,s=normal(d)
      if k not in form: fail('types not closed under the point group')
      j,sj,t=form[k]; return j,sf[0]-sj[0],sf[1]-sj[1],s*t        # d = sign T_shift O_j
    act=[[index(image(d,g)) for d in O] for g in range(8)]
    for g in range(8):
      for i,(j,tx,ty,_) in enumerate(act[g]):
        c=cen[i]; gc=(int(G[g,0])*c[0]+int(G[g,1])*c[1],int(G[g,2])*c[0]+int(G[g,3])*c[1])
        if gc!=(cen[j][0]+6*tx,cen[j][1]+6*ty): fail('centres are not covariant')
    def entries(a,b):
      E,V=z[a],z[b]
      if E.dtype!=np.int16 or V.dtype!=np.int64 or E.ndim!=2 or V.ndim!=1 or E.shape!=(len(V),4): fail('entries: type or shape')
      E=E.astype(np.int64)
      if len(V) and (E[:,:2].min()<0 or E[:,:2].max()>=N or abs(E[:,2:]).max()>R+20 or max(abs(int(V.min())),abs(int(V.max())))>=1<<56): fail('entries out of range')
      return E,V
    E,V=entries(f'E{q}',f'V{q}'); TE,TV=entries(f'TE{q}',f'TV{q}'); qa=np.array(qs); ce=np.array(cen,np.int64); L=R+int(np.ceil((ce.max(0)-ce.min(0)).max()/6)); nx=2*L+1; Y=np.zeros((N*N,nx*nx),np.int64); big=np.zeros(N*N); ext=np.array([max(max(map(abs,site(o))) for P,Q in d for o in P+Q) for d in O],np.int64)
    def add_images(E,V):
      a,b,x,y=E.T; m=(np.abs(qa[b]-qa[a])//2)%2
      for g in range(8):
        T=np.array(act[g],np.int64); s=T[a,3]*T[b,3]*np.where(m==1,B1(g),1); a2,b2=T[a,0],T[b,0]; X=G[g,0]*x+G[g,1]*y+T[b,1]-T[a,1]; Z=G[g,2]*x+G[g,3]*y+T[b,2]-T[a,2]
        for A2,B2,X2,Z2 in((a2,b2,X,Z),(b2,a2,-X,-Z)):              # adjoint: (a,b,r) -> (b,a,-r)
          dx=6*X2+ce[B2,0]-ce[A2,0]; dy=6*Z2+ce[B2,1]-ce[A2,1]
          if len(dx) and max(abs(dx).max(),abs(dy).max())>6*R: fail('entry outside the declared range')
          k=((X2+L)*nx+Z2+L); np.add.at(Y,(A2*N+B2,k),s*V); big[:]+=np.bincount(A2*N+B2,np.abs(V.astype(float)),N*N)       # big: bound of all partial sums of a pair (a,b)
    def coded(E):                                              # all sites of T_(x,y) O_b must fit the code of the orbitals
      if len(E) and (ext[E[:,1]]+np.abs(E[:,2:]).max(1)).max()>15: fail('range of the encoding')
    add_images(E,V); coded(E); A=flat(O)
    if E.size:
      sab=wave_terms(tab,cnt,*A,E,V,sh,sab)
      if sab==-1: fail('operator range too large for the encoding')
      if sab==-2: fail('hash table full')
      if sab==-3: fail('integer range')
    if len(TV):                                                # linked entries: with every image goes its partner, whose expectation value cancels it (Section 6)
      if B['centred'] or not odd: fail('linked entries need odd types')
      sup=[{site(o) for P,Q in d for o in P+Q} for d in O]
      fcm=np.array([index(image(d,0,True)) for d in O],np.int64); a,b,x,y=TE.T
      for i,j,u_,v_ in TE.tolist():
        if any((s[0]-u_,s[1]-v_) in sup[j] for s in sup[i]): fail('linked operators with overlapping supports')
      m=(np.abs(qa[b]-qa[a])//2)%2; s=np.where(m==1,-1,1)*fcm[a,3]*fcm[b,3]; PE=np.stack([fcm[b,0],fcm[a,0],fcm[a,1]-fcm[b,1]-x,fcm[a,2]-fcm[b,2]-y],1); add_images(TE,TV); add_images(PE,s*TV)
      if NO_SHORTCUT:                                                  # option --expand: the linked entries are expanded as well and must cancel
        coded(TE); coded(PE); sab=wave_terms(tab,cnt,*A,TE,TV,sh,sab); sab=wave_terms(tab,cnt,*A,PE,s*TV,sh,sab) if sab>=0 else sab
        if sab<0: fail('expansion of the linked entries: range')
    if big.max()>=2.**62: fail('integer range')
    # symbol X_ab(k) = sum_r Y_ab(r) / F_ab(r) e^{-ikr} on the wedge 0 <= k_y <= k_x <= pi of the grid; the other points follow by the point group
    use=np.nonzero(np.abs(Y).max(0))[0]; rs=np.stack([use//nx-L,use%nx-L],1); T=np.zeros((N*N,len(use))); f0=[f(c[0],0)*f(c[1],0) for c in cen]
    if min(f0)<=0: fail('window')
    sc=[2.**round(math.log2(x)/2) for x in f0]; sca=np.array(sc); step=max(1,int(1e6//max(1,len(use))))
    for p in range(0,N*N,step):                                # in portions of pairs (a,b), only to save memory
      Yp=Y[p:p+step,use]; I_,K_=np.nonzero(Yp); I_=I_+p; dd=np.stack([I_//N,I_%N],1); D=np.stack([ce[dd[:,0],0]%6,ce[dd[:,0],1]%6,6*rs[K_,0]+ce[dd[:,1],0]-ce[dd[:,0],0],6*rs[K_,1]+ce[dd[:,1],1]-ce[dd[:,0],1]],1); U_,inv=np.unique(D,axis=0,return_inverse=True); Fv=np.array([float(f(int(c0),int(d0))*f(int(c1),int(d1))) for c0,c1,d0,d1 in U_])
      if len(Fv) and Fv.min()<=0: fail('window vanishes inside the range')
      T[I_,K_]=Yp[I_-p,K_].astype(float)*2.**-bits/Fv[inv.ravel()]*sca[dd[:,0]]*sca[dd[:,1]]
    u=2.**-53; err=2.02*(len(use)+8)*u*np.abs(T).sum(1).reshape(N,N).sum(1).max(); chunk=max(1,int(4e6//(4*N*N)))
    for c in range(0,len(W0),chunk):
      ph=(np.array(W0[c:c+chunk])@rs.T)%M; Re=(T@cosi[ph].T).T.reshape(-1,N,N); Im=-(T@sine[ph].T).T.reshape(-1,N,N); H=np.block([[Re,-Im],[Im,Re]]); H=(H+H.transpose(0,2,1))/2; posdef(H,np.full(len(H),err),f"block {B['name']}, grid points from {W0[c]}")
    if B['centred']:                                           # Y (g - W) + (1, w(O)) G (1, w(O))^T with the lower part of G = sum_r Y(r): W cancels
      lin=B['linear']; un=integer(B['unit'],0,1<<56,'unit')
      if type(lin) is not list or len(lin)!=N: fail('neutral block')
      [integer(x,-(1<<56),1<<56,'linear') for x in lin]; low=Y.sum(1).reshape(N,N); Gm=np.zeros((N+1,N+1)); Gm[0,0]=un*2.**-bits; Gm[0,1:]=Gm[1:,0]=np.array(lin,float)*2.**-bits; Gm[1:,1:]=low.astype(float)*2.**-bits
      posdef(Gm[None],np.array([abs(Gm).sum(1).max()*4*u]),'neutral block'); put([],[],-F(un,1<<bits))
      for d,x in zip(O,lin):
        for (P,Q),c in d.items(): put(list(P),list(Q),-F(2*x*c,1<<bits))
    tot+=len(V); print(f"  {where} block {B['name']}: {N} types, {len(V)} + {len(TV)} linked orbits, positive on the {M} x {M} grid, t={time.time()-T0:.0f}s",flush=True)
  return sab,tot
NO_SHORTCUT=False
one=1<<60; N0=F(7,8)
def certificate(name,Uw,ends=None):
  """ends=None: certificate at one mu.  ends=(c1,c2): middle certificate for the interval between two of them (part 2)"""
  z=np.load(name,allow_pickle=False); t0=time.time()
  def text(k):
    a=z[k]
    if a.dtype!=np.uint8 or a.ndim!=1: fail(f'{k}: type or shape')
    return json.loads(a.tobytes().decode(),parse_float=noninteger,parse_constant=noninteger)
  meta=text('meta'); U=integer(meta['U'],0,64,'U'); mu=rational(meta['mu'],'mu'); lam=rational(meta['lam'],'lambda'); size=integer(meta['table'],10,25,'table size')
  if U!=Uw: fail('U differs from the input file')
  if not 0<=lam<=1000 or abs(mu)>100: fail('lambda or mu out of range')
  tab=np.zeros((1<<size,4),np.int64); cnt=np.zeros(1,np.int64); tabH=np.zeros((1<<size,4),np.int64); cntH=np.zeros(1,np.int64); res={}; C={}; H={}
  def put(P,Q,v):                                                # rational v, exact
    q,s=can(P,Q)
    if s: res[q]=res.get(q,0)+F(v)*one*s
  # e = 2 bonds x 2 spins x 2 directions of -c+_0u c_xu, plus U n_u n_d (c+_u c+_d c_d c_u = n_u n_d); F = <c_0u c_xd>
  put([orb(0,0,0)],[orb(0,1,0)],-8); put([orb(0,0,0),orb(1,0,0)],[orb(1,0,0),orb(0,0,0)],U); put([],[orb(0,0,0),orb(1,1,0)],-lam)
  ops=text('ops'); lams=text('lam'); sab=0.; nsq=0; tabN=None
  if type(ops) is not dict or type(lams) is not list or type(meta['blocks']) is not list or len(meta['blocks'])>1000: fail('format')
  wv=meta.get('waves',[]); lbits=integer(meta['bits'],30,50,'bits') if wv else 30
  if type(wv) is not list or len(wv)>100: fail('format')
  if sorted(z.files)!=sorted(['meta','ops','lam']+[f'R{q}' for q in range(len(meta['blocks']))]+[f'{k}{q}' for q in range(len(wv)) for k in('E','V','TE','TV')]): fail('arrays do not match the list of blocks')
  par={}
  for k,l in ops.items():
    if type(l) is not list: fail('operator format')
    par[k]=[]
    for p in l:
      if type(p) is not list or not p: fail('operator format')
      d={}
      for t in p:
        if type(t) is not list or len(t)!=2: fail('operator format')
        integer(t[0],-1024,1024,'operator coefficient'); P,Q=monomial(t[1],6); (P,s),(Q,t_)=ssort(P),ssort(Q)
        if s*t_: d[P,Q]=d.get((P,Q),0)+s*t_*t[0]
      d={a:b for a,b in d.items() if b}
      if len({len(P)-len(Q) for P,Q in d})!=1 or max(map(abs,d.values()))>1024: fail('operator without a definite charge, zero, or too large')
      par[k].append(d)
  I6=lambda v:np.array(v,np.int64)
  def flat(ps):
    ptr=[0];co=[];kk=[];PP=[];ll=[];QQ=[]
    for d in ps:
      for (P,Q),c in d.items(): co.append(c);kk.append(len(P));PP.append(arr(P));ll.append(len(Q));QQ.append(arr(Q))
      ptr.append(len(co))
    if max(map(abs,co))>=2**20: fail('operator coefficient')
    return tuple(I6(x) for x in(ptr,co,kk,PP,ll,QQ))
  for q,b in enumerate(meta['blocks']):
    if type(b['H']) is not list or type(b['ops']) is not list or type(b['sector']) is not str: fail('format')
    kind=integer(b['kind'],0,1 if ends is None else 0,'kind of the block')
    for t in b['H']:
      if type(t) is not list or len(t)!=2: fail('character')
      integer(t[0],0,7,'group element')
      if integer(t[1],-1,1,'character')==0: fail('character')
    gs=[g for g,c in b['H']]; ch={g:c for g,c in b['H']}
    if len(set(gs))!=len(gs) or 0 not in gs: fail('character')
    for g in gs:
      for h in gs:
        if gmul(g,h) not in ch or ch[gmul(g,h)]!=ch[g]*ch[h]: fail('not a group with a character')
    src=par[b['sector']]; ix=[integer(i,0,len(src)-1,'operator index') for i in b['ops']]
    if not ix or len(set(ix))!=len(ix): fail('empty block or repeated operator')
    O=[src[i] for i in ix]; qs=[len(P)-len(Q) for d in O for P,Q in list(d)[:1]]
    if len({q_%2 for q_ in qs})!=1: fail('even and odd operators in one block')
    chi=I6([[ch[g]*(B1(g) if ((q_-qs[0])//2)%2 else 1) for g in gs] for q_ in qs])        # chi_j = chi B1^((q_j-q_0)/2)
    R=z[f'R{q}']
    if R.dtype!=np.int32 or R.ndim!=2 or R.shape[1]!=len(O) or not 1<=R.shape[0]<=2**16: fail('R: type or shape')
    R=R.astype(np.int64); R1=R>>15; R0=R-(R1<<15); f=lambda A,B:(A.astype(float).T@B.astype(float))     # |R1|<=2^16, 0<=R0<2^15, at most 2^16 rows: all sums at most 2^48, exact
    mid=(f(R1,R0)+f(R0,R1)).astype(np.int64); low=f(R0,R0).astype(np.int64); hi=f(R1,R1).astype(np.int64)                 # R^T R = hi 2^30 + mid 2^15 + low
    t=low+((mid&32767)<<15); Xl=t&((1<<30)-1); Xh=hi+(mid>>15)+(t>>30); A=flat(O); n1=np.ones(len(O),np.int64)
    if kind==0: sab=block(tab,cnt,G,I6(gs),chi,*A,*A,Xh,Xl,n1,sab)
    else:
      O2=[comm(d,U) for d in O]; k_=[i for i,d in enumerate(O2) if not d]
      if k_: fail('operator that commutes with H')
      sab=block(tabH,cntH,G,I6(gs),chi,*A,*flat(O2),Xh,Xl,-n1,sab)          # H part of the ground-state condition
      if tabN is None: tabN=np.zeros((1<<size,4),np.int64); cntN=np.zeros(1,np.int64)
      if sab>=0: sab=block(tabN,cntN,G,I6(gs),chi,*A,*A,Xh,Xl,I6(qs),sab)               # minus the N part of C
    if sab==-1: fail('operator range too large for the encoding')
    if sab==-2: fail('hash table full')
    if sab==-3: fail('integer range')
    nsq+=R.shape[0]
  if wv: sab,nw=waves(z,meta,tab,cnt,sab,put,flat,f'mu={mu}' if ends is None else 'middle'); nsq+=nw
  ns=cnt[0]
  # stationarity: - l_A [H - mu N, A]; [N,A] = q_A A; only terms of H that touch A contribute
  def term(P1,Q1,P2,Q2,v):
    h,l=v>>30,v&((1<<30)-1)
    if mul(tabH,cntH,arr(P1),len(P1),arr(Q1),len(Q1),arr(P2),len(P2),arr(Q2),len(Q2),h,l,1): fail('range')
  for t in lams:
    if type(t) is not list or len(t)!=2: fail('operator format')
    m,v=t; P,Q=monomial(m,8); integer(v,-2**(14+lbits),2**(14+lbits),'multiplier')
    if not m or len(set(P))<len(P) or len(set(Q))<len(Q) or len(P)>5 or len(Q)>5 or (len(P)-len(Q))%2: fail('operator format')
    sab+=(abs(v)*2.**(30-lbits)+1)*(1+U)*2.**14; qA=len(P)-len(Q)                  # at most 32 hopping and 2 interaction products per site, 8 sites, at most 4 contraction patterns each
    if sab>=2.0**62: fail('integer range')
    if cntH[0]*2>tabH.shape[0]: fail('hash table full')
    if qA:
      if ends is not None: fail('charged multiplier in a middle certificate')
      k,s=can(P,Q)
      if s: C[k]=C.get(k,0)+s*qA*(v<<(60-lbits))                         # sum_A l_A q_A A in units 2^-60
    v<<=60-lbits; S={site(o) for o in P+Q}
    for a,b in hterms(S): term([a],[b],P,Q,-v); term(P,Q,[a],[b],v)                                  # l [ -c+_a c_b , A ]
    for x in S: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,v*U); term(P,Q,[p,q],[q,p],-v*U)
  def collect(tab,o,w):
    u=tab[tab[:,0]!=0]; c=canon_all(u[:,0],u[:,1],G)
    for (a,b,s),h,l in zip(c.tolist(),u[:,2].tolist(),u[:,3].tolist()):
      if s: o[a,b]=o.get((a,b),0)+w*s*((h<<30)+l)
  if tabN is not None: collect(tabN,C,-1); del tabN
  collect(tab,res,1); del tab; collect(tabH,H,1); del tabH          # H = sum l_A [H,A] + H part of the ground-state blocks
  parts=[(H,F(-1)),(C,mu)] if ends is None else [(H,F(-1)),(ends[0]['H'],F(-1,2)),(ends[1]['H'],F(-1,2)),(ends[0]['C'],ends[1]['mu']/2),(ends[1]['C'],ends[0]['mu']/2)]
  for o,w in parts:
    if w:
      for k,v in o.items(): res[k]=res.get(k,0)+w*v
  # spin rotations: phi([S+,A])=0, S+ = sum c+_u c_d ; [S+,c+_d]=c+_u, [S+,c_u]=-c_d
  rel=[];seen=set(); todo=list(res); known=set(todo); buf=np.zeros(16,np.int64)
  while todo:
    a,b=todo.pop(); k=decode(a,buf);P=buf[:k].tolist();l=decode(b,buf);Q=buf[:l].tolist()
    for i in range(k+l):
      P1,Q1=P[:],Q[:]
      if i<k:
        if P[i]&1: continue
        P1[i]^=1
      else:
        if not Q[i-k]&1: continue
        Q1[i-k]^=1
      x,y=np.array(P1+[0],np.int64),np.array(Q1+[0],np.int64)
      if not sort_sign(x,k)*sort_sign(y,l): continue
      e=encode(x,k,y,l)
      if e in seen: continue
      seen.add(e); r={}
      for j in range(k):
        if P1[j]&1: P2=P1[:];P2[j]^=1; q,s=can(P2,Q1); r[q]=r.get(q,0)+s
      for j in range(l):
        if not Q1[j]&1: Q2=Q1[:];Q2[j]^=1; q,s=can(P1,Q2); r[q]=r.get(q,0)-s
      r={q:v for q,v in r.items() if v and q is not None}
      for q in r:
        if q not in known: known.add(q); todo.append(q)
      if r: rel.append(r)
  piv={}
  def reduce(r):
    r={k:F(v) for k,v in r.items()}; o={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0)+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      elif f: o[k]=o.get(k,0)+f
    return o
  for r in rel:
    r=reduce(r)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  final={}
  for k,v in res.items():
    for a,b in reduce({k:v}).items(): final[a]=final.get(a,F(0))+b
  d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
  r1=F(final.pop((1,1),0))/one; nu=F(final.pop(en[0],0))/one/2; l1=sum(abs(v)*(1 if k[0]==k[1] else F(1,2)) for k,v in final.items())/one; c=r1-l1+nu*N0
  where=f'mu={mu}' if ends is None else f'middle of [{ends[0]["mu"]},{ends[1]["mu"]}]'
  print(f'certificate {clean(os.path.basename(name))}: {where} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|b_m={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
  return dict(mu=mu,lam=lam,c=c,nu=nu,C={k:v for k,v in C.items() if v},H={k:v for k,v in H.items() if v},name=name,reduced=(r1,2*nu,final))
def window(eup,elo,U):
  """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8), and |mu| <= 4+U because e has this Lipschitz constant"""
  return max([F(-4-U)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(4+U)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
def ceiling(fams,eup,elo,U,pieces=32,verbose=True):
  """fams: list of families, a family is a list of intervals (mu_1,mu_2,lambda,[(c_1,nu_1),(c_m,nu_m),(c_2,nu_2)]).  Returns an upper bound of F^2 for the state of Section 1, which has density 7/8, and the excluded pieces of mu; the slopes nu are not used"""
  lo,hi=window(eup,elo,U)
  if not lo<hi: fail('the window of chemical potentials is empty or a point: contradictory energy bounds')
  if verbose: print(f'window of chemical potentials [{float(lo):.4f},{float(hi):.4f}]')
  grid=sorted({lo,hi}|{m for f in fams for i in f for m in i[:2] if lo<m<hi}); worst=F(0); left=0; gone=[]
  for a0,b0 in zip(grid,grid[1:]):
    act=[i for f in fams for i in f if i[0]<=a0 and b0<=i[1]]; w0=F(0); out=0
    if not act: fail(f'incomplete family: no certificate covers mu in [{float(a0)},{float(b0)}]')
    for k in range(pieces):
      a,b=a0+(b0-a0)*F(k,pieces),a0+(b0-a0)*F(k+1,pieces)
      # mu(t) = (1-t) m1 + t m2.  lambda F <= eu - mu(t) (n'-7/8) - [(1-t)^2 c_1 + 2t(1-t) c_m + t^2 c_2] for every n' in the list.
      # On [a,b] this polynomial lies below the largest of its three Bernstein coefficients.
      best=[]
      for m1,m2,lam,q in act:
        t=lambda m:(m-m1)/(m2-m1); bl=lambda x,y:(1-x)*(1-y)*q[0][0]+(x*(1-y)+(1-x)*y)*q[1][0]+x*y*q[2][0]
        best+=[max((eu-(x+y)/2*(n-N0)-bl(t(x),t(y)))/lam for x,y in((a,a),(a,b),(b,b))) for n,eu in eup]
      g=min(best); w0=max(w0,g); out+=g<0; gone+=[(a,b)]*(g<0)                      # g < 0 contradicts F >= 0: no mu of this piece is a subgradient of e at 7/8
    if verbose: print(f'mu in [{float(a0):.4f},{float(b0):.4f}]: {len(act)} families; A <= {(8*float(w0)**2)**.5:.5f}'+(f'; {out} of {pieces} pieces excluded: no mu there belongs to e(7/8)' if out else ''))
    worst=max(worst,w0); left+=pieces-out
  if verbose: [print(f'excluded: mu in [{float(a):.5f},{float(b):.5f}]') for a,b in gone]
  if not left: fail('no mu is left: contradictory energy bounds')
  return worst*worst,gone
def dec(x):
  """a rational number as a decimal if it is one, else as a fraction"""
  k=next((k for k in range(13) if (x*10**k).denominator==1),None); return str(x) if k is None else f"{'-'*(x<0)}{abs(x)//1}"+(f".{int(abs(x)%1*10**k):0{k}d}" if k else '')
def upward(f2):
  """5-digit upper bound of sqrt(8 f2)"""
  A2=8*f2; A=F(-((-F(float(A2)**.5+1e-9)*10**5).__floor__()),10**5)
  if A*A<A2: fail('rounding')
  return A
if __name__=='__main__':
  arg=sys.argv[1:]
  if '--expand' in arg: arg.remove('--expand'); NO_SHORTCUT=True
  if len(arg)==2 and arg[0]=='--one': c=certificate(arg[1],8); print(f"ONE CERTIFICATE: mu {float(c['mu'])} lambda {float(c['lam']):.6f}: e - lambda F >= {float(c['c']):.8f} + {float(c['nu']):.6f} (n - 7/8)"); sys.exit(2)
  if not(len(arg)==1 or len(arg)==3 and arg[1] in('--save','--lines')): fail('usage: check_ceiling2.py inputs.json [--save lines.json | --lines lines.json] [--expand]  or  check_ceiling2.py --one certificate.npz [--expand]')
  w=json.load(open(arg[0]),parse_float=noninteger,parse_constant=noninteger,object_pairs_hook=keys)
  if type(w) is not dict or set(w)!={'U','e_upper','e_lower','families'} or any(type(g) is not dict or set(g)!={'ends','middles'} for g in w['families']): fail('inputs: exactly the keys U, e_upper, e_lower, families (ends, middles)')
  if type(w['e_lower']) is not list or len(w['e_lower'])!=2 or rational(w['e_lower'][0],'density')!=N0: fail('e_lower: ["7/8", lower bound]')
  eup=[(rational(a,'density'),rational(b,'energy')) for a,b in w['e_upper']]; elo=rational(w['e_lower'][1],'energy'); U=integer(w['U'],0,64,'U')
  if any(not 0<=n<=2 for n,e in eup) or len({n for n,e in eup})<len(eup): fail('density out of range or repeated')
  if N0 not in dict(eup): fail('an upper bound at density 7/8 is required')
  if elo>dict(eup)[N0]: fail('contradictory energy bounds at density 7/8')
  if len(arg)==3 and arg[1]=='--lines':                         # the lines of an earlier accepted run, exact rationals
    z=json.load(open(arg[2])); fams=[[(F(i[0]),F(i[1]),F(i[2]),[(F(a),F(b)) for a,b in i[3]]) for i in f] for f in z['families']]
    if z['U']!=U: fail('U differs')
    f2,gone=ceiling(fams,eup,elo,U); A=upward(f2); print(f'VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote {clean(arg[2])} (--save), these energies give A <= {float(A)}'); sys.exit(2)
  given=lambda gone:', '.join(f'e({a}) <= {dec(b)}' for a,b in eup)+f', e(7/8) >= {dec(elo)}; {len(gone)} pieces of mu excluded'
  fams=[]; path=lambda f:os.path.join(os.path.dirname(os.path.abspath(arg[0])),f)
  for g in w['families']:                                      # ends at increasing mu and one middle per interval
    cs=[certificate(path(f),U) for f in g['ends']]
    if len(cs)<2 or any(a['mu']>=b['mu'] for a,b in zip(cs,cs[1:])) or len(g['middles'])!=len(cs)-1: fail('family: ends in increasing order and one middle per interval')
    if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')
    f=[]
    for a,b,m in zip(cs,cs[1:],g['middles']):
      m=certificate(path(m),U,(a,b))
      if m['lam']!=a['lam']: fail('middle certificate with another lambda')
      [a.pop(k) for k in('H','C')]; f.append((a['mu'],b['mu'],a['lam'],[(x['c'],x['nu']) for x in(a,m,b)]))
    fams.append(f)
  if not fams: fail('no certificates')
  if len(arg)==3: json.dump(dict(U=U,families=[[[str(i[0]),str(i[1]),str(i[2]),[[str(a),str(b)] for a,b in i[3]]] for i in f] for f in fams]),open(arg[2],'w'))
  f2,gone=ceiling(fams,eup,elo,U); A=upward(f2)
  print(json.dumps(dict(U=U,density='7/8',A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
  print(f'VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}, if {given(gone)}',flush=True); sys.exit(0)
