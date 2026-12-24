#!/usr/bin/env python3
"""Exact check of a sum-of-squares lower bound on e(n), the ground-state energy per site of the infinite square-lattice
Hubbard model H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id at density n.     usage: check_sos.py cert.npz

omega = expectation in a ground state of a large L x L torus with N = n L^2, averaged over translations, the point group D4, spin
rotations, spin flip and complex conjugation.  For operators O_i, a group H of point operations with a character chi and an integer
matrix R the number sum_ij (R^T R)_ij sum_{g in H} chi(g) omega(O_i^+ g(O_j)) is >= 0.  The certificate lists the O_i, H, chi, R and
multipliers for the identities omega([H,A]) = 0.  The program expands
     h - sum_blocks sum_ij (R^T R)_ij sum_g chi(g) O_i^+ g(O_j) - sum_A lam_A [H,A]   =   r_1 + r_n n_up + sum_m r_m m
into normal ordered monomials m, one representative m per orbit of the symmetries, with integer arithmetic (units 2^-60), removes
monomials with the identities omega([S+,A]) = 0, and uses |omega(m)| <= n/2.   Result:  e(n) >= r_1 + r_n n/2 - (n/2) sum_m |r_m|.
Orders of all products are recomputed here with Wick's theorem; nothing of the search code is imported.

Input rules.  Every number in the file must be an integer of the stated type and range (functions integer, monomial, below); anything
else is rejected before it is used.  Every fixed-width sum is bounded in advance: the magnitudes are added in floating point from
range-checked factors, and the program stops before the total can reach 2^62.
"""
import builtins,warnings,sys,re,json,time,numpy as np,numba as nb
from fractions import Fraction as F
t0=time.time()
def print(*a,**k): builtins.print(*[re.sub('[^ -~]','?',str(x)) for x in a],**k)          # nothing but plain characters reaches the terminal: no line break, no control sequence
warnings.showwarning=lambda m,*a,**k: print('warning:',clean(m),file=sys.stderr)
def clean(s): return re.sub('(?i)accepted|verdict','_',re.sub('[^ -~]','?',str(s)))          # text from a file cannot start a new line or imitate the result
def fail(m): print('REJECTED:',clean(m)); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {clean(v)[:100]})')
sys.excepthook=malformed                                      # any exception ends the program with exit code 1
def integer(x,lo,hi,what):
  if type(x) is not int or not lo<=x<=hi: fail(f'{what} must be an integer in [{lo}, {hi}], got {str(x)[:40]}')
  return x
def monomial(m,most):                                         # [[0 creation / 1 annihilation, spin, x, y], ...], creation operators first
  if type(m) is not list or len(m)>most: fail('operator format')
  for o in m:
    if type(o) is not list or len(o)!=4: fail('operator format')
    integer(o[0],0,1,'operator type'); integer(o[1],0,1,'spin'); integer(o[2],-15,15,'coordinate'); integer(o[3],-15,15,'coordinate')
  if [o[0] for o in m]!=sorted(o[0] for o in m): fail('creation operators must come first')
  return m
def noninteger(x): fail(f'non-integer number {x[:40]} in the file')
z=np.load(sys.argv[1],allow_pickle=False)
def text(k):
  a=z[k]
  if a.dtype!=np.uint8 or a.ndim!=1: fail(f'{k}: type or shape')
  return json.loads(a.tobytes().decode(),parse_float=noninteger,parse_constant=noninteger)
meta=text('meta'); U=integer(meta['U'],0,64,'U')
if type(meta['n']) is not str or not re.fullmatch(r'[0-9]{1,3}(/[0-9]{1,3})?',meta['n']): fail('density')
n=F(meta['n'])
if not 0<n<2: fail('density')
S=30                                                          # R in units 2^-30, multipliers lam in units 2^-30
G=np.array([(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)],dtype=np.int64)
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
  if cnt[0]*2>tab.shape[0]: return False                        # at most half full, so the search below ends
  m=tab.shape[0]-1; i=((a*0x1E3779B97F4A7C15)^(b*0x3F58476D1CE4E5B9)); i=(i^(i>>29))&m
  while tab[i,0]!=0 and not(tab[i,0]==a and tab[i,1]==b): i=(i+1)&m
  if tab[i,0]==0: tab[i,0]=a;tab[i,1]=b;cnt[0]+=1
  tab[i,2]+=h; tab[i,3]+=l
  return True
@nb.njit
def mul(tab,cnt,P1,k1,Q1,l1,P2,k2,Q2,l2,h,l):
  """add (h 2^30 + l) * (c+_P1 c_Q1)(c+_P2 c_Q2), normal ordered by Wick's theorem: c_Q1 c+_P2 = sum over contracted common orbitals"""
  ia=np.zeros(8,np.int64); ib=np.zeros(8,np.int64); nc=0
  for i in range(l1):
    for j in range(k2):
      if Q1[i]==P2[j]: ia[nc]=i; ib[nc]=j; nc+=1
  P=np.zeros(16,np.int64); Q=np.zeros(16,np.int64); sq=np.zeros(16,np.int64)
  for mask in range(1<<nc):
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
    if not add(tab,cnt,a,b,s*h,s*l): return 2
  return 0
@nb.njit
def block(tab,cnt,G,gs,ch,ptr,co,kk,PP,ll,QQ,Xh,Xl,sab):
  n=len(ptr)-1; P1=np.zeros(8,np.int64);Q1=np.zeros(8,np.int64);P2=np.zeros(8,np.int64);Q2=np.zeros(8,np.int64)
  for i in range(n):
    for a in range(ptr[i],ptr[i+1]):
      k1=ll[a]; l1=kk[a]                                        # adjoint: c+_{Q reversed} c_{P reversed}
      for x in range(k1): P1[x]=QQ[a,k1-1-x]
      for x in range(l1): Q1[x]=PP[a,l1-1-x]
      for j in range(i,n):
        w=1 if i==j else 2
        for b in range(ptr[j],ptr[j+1]):
          for g in range(len(gs)):
            for x in range(kk[b]): P2[x]=tr(PP[b,x],G,gs[g])
            for x in range(ll[b]): Q2[x]=tr(QQ[b,x],G,gs[g])
            f=-w*ch[g]*co[a]*co[b]; sab+=abs(f)*(abs(float(Xh[i,j]))+2.**30)*64
            if sab>=2.**62: return -3.                       # tested before the integer products; |co|<=2^10, so f is exact
            e=mul(tab,cnt,P1,k1,Q1,l1,P2,kk[b],Q2,ll[b],f*Xh[i,j],f*Xl[i,j])
            if e: return -float(e)                             # 1 range, 2 table full
  return sab
@nb.njit
def decode(a,P):
  k=0
  while (a>>(9*(k+1)))>0: k+=1
  for i in range(k): v=(a>>(9*(k-1-i)))&511; P[i]=(((v>>5)&15)*32+((v>>1)&15))*2+(v&1)
  return k
@nb.njit
def canon(a,b,G):
  """smallest code among the 32 images under D4, spin flip and h.c.; sign 0 if the monomial is minus itself"""
  P=np.zeros(16,np.int64);Q=np.zeros(16,np.int64);A=np.zeros(16,np.int64);B=np.zeros(16,np.int64)
  k=decode(a,P); l=decode(b,Q); ba=-1;bb=-1;bs=0;zero=False
  for hc in range(2):
    for g in range(8):
      for f in range(2):
        if hc==0: k1,l1=k,l
        else: k1,l1=l,k
        for i in range(k1): A[i]=tr((P[i] if hc==0 else Q[l-1-i])+16*2*32+16*2,G,g)^f      # shift (0..15) -> centred 5-bit fields
        for i in range(l1): B[i]=tr((Q[i] if hc==0 else P[k-1-i])+16*2*32+16*2,G,g)^f
        s=sort_sign(A,k1)*sort_sign(B,l1); x,y=encode(A,k1,B,l1)
        if ba<0 or x<ba or (x==ba and y<bb): ba,bb,bs,zero=x,y,s,False
        elif x==ba and y==bb and s!=bs: zero=True
  return ba,bb,(0 if zero else bs)
@nb.njit
def canon_all(A,B,G):
  o=np.zeros((len(A),3),np.int64)
  for i in range(len(A)): o[i,0],o[i,1],o[i,2]=canon(A[i],B[i],G)
  return o
tab=np.zeros((1<<integer(meta.get('table',23),10,26,'table size'),4),np.int64); cnt=np.zeros(1,np.int64)
arr=lambda v:np.array(list(v)+[0]*(8-len(v)),np.int64)
def mono(m): return [orb(o[1],o[2],o[3]) for o in m if o[0]==0],[orb(o[1],o[2],o[3]) for o in m if o[0]==1]
# ---- energy per site: 2 bonds x 2 spins x 2 directions, all equal under omega
def put(P,Q,v):                                                # integer v in units 2^-60
  h,l=v>>30,v&((1<<30)-1); P,Q=list(P),list(Q); a,b=np.array(P+[0],np.int64),np.array(Q+[0],np.int64); s=sort_sign(a,len(P))*sort_sign(b,len(Q))
  if s:
    x,y=encode(a,len(P),b,len(Q))
    if not add(tab,cnt,x,y,s*h,s*l): fail('hash table full')
one=1<<60
put([orb(0,0,0)],[orb(0,1,0)],-8*one); put([orb(0,0,0),orb(1,0,0)],[orb(1,0,0),orb(0,0,0)],U*one)       # c+_u c+_d c_d c_u = n_u n_d
# ---- squares
ops=text('ops'); lam=text('lam'); sab=1e3*2.0**30*(8+U); nsq=0                # sab bounds the sums of |h| and of |l| in the table
if type(ops) is not dict or type(meta['blocks']) is not list or type(lam) is not list: fail('format')
for k,l in ops.items():
  if type(l) is not list: fail('operator format')
  for p in l:
    if type(p) is not list or not p: fail('operator format')
    for t in p:
      if type(t) is not list or len(t)!=2: fail('operator format')
      integer(t[0],-1024,1024,'operator coefficient'); monomial(t[1],6)
if len(meta['blocks'])>1000 or sorted(z.files)!=sorted(['meta','ops','lam']+[f'R{q}' for q in range(len(meta['blocks']))]): fail('arrays do not match the list of blocks')
for q,b in enumerate(meta['blocks']):
  if type(b['H']) is not list or type(b['ops']) is not list or type(b['sector']) is not str: fail('format')
  for t in b['H']:
    if type(t) is not list or len(t)!=2: fail('character')
    integer(t[0],0,7,'group element')
    if integer(t[1],-1,1,'character')==0: fail('character')
  gs=[g for g,c in b['H']]; ch={g:c for g,c in b['H']}
  if len(set(gs))!=len(gs) or 0 not in gs: fail('character')
  for g in gs:
    for h in gs:
      if gmul(g,h) not in ch or ch[gmul(g,h)]!=ch[g]*ch[h]: fail('not a group with a character')
  src=ops[b['sector']]; ix=[integer(i,0,len(src)-1,'operator index') for i in b['ops']]
  if not ix or len(set(ix))!=len(ix): fail('empty block or repeated operator')
  O=[src[i] for i in ix]; ptr=[0];co=[];kk=[];PP=[];ll=[];QQ=[]
  chg=set()
  for p in O:
    for c,m in p:
      P,Q=mono(m)
      if len(set(P))<len(P) or len(set(Q))<len(Q): continue                     # zero by the Pauli principle
      co.append(c);kk.append(len(P));PP.append(arr(P));ll.append(len(Q));QQ.append(arr(Q)); chg.add((sum(1-2*o[0] for o in m if o[1]==0),sum(1-2*o[0] for o in m if o[1]==1)))
    ptr.append(len(co))
  if len(chg)!=1: fail('operators of different charge in one block')
  R=z[f'R{q}']
  if R.dtype!=np.int32 or R.ndim!=2 or R.shape[1]!=len(O) or not 1<=R.shape[0]<=2**16: fail('R: type or shape')
  R=R.astype(np.int64); R1=R>>15; R0=R-(R1<<15); f=lambda A,B:(A.astype(float).T@B.astype(float))     # |R1|<=2^16, 0<=R0<2^15, at most 2^16 rows: all sums at most 2^48, exact
  mid=(f(R1,R0)+f(R0,R1)).astype(np.int64); low=f(R0,R0).astype(np.int64); hi=f(R1,R1).astype(np.int64)                 # R^T R = hi 2^30 + mid 2^15 + low
  t=low+((mid&32767)<<15); Xl=t&((1<<30)-1); Xh=hi+(mid>>15)+(t>>30)
  I6=lambda v:np.array(v,np.int64)
  sab=block(tab,cnt,G,I6(gs),I6([ch[g] for g in gs]),I6(ptr),I6(co),I6(kk),I6(PP),I6(ll),I6(QQ),Xh,Xl,sab)
  if sab==-1: fail('operator range too large for the encoding')
  if sab==-2: fail('hash table full')
  if sab==-3: fail('integer range')
  nsq+=R.shape[0]
print(f'{len(meta["blocks"])} blocks, {nsq} squares, {cnt[0]} monomials before symmetry, t={time.time()-t0:.0f}s',flush=True)
# ---- stationarity: - lam [H,A], only terms of H that touch A contribute
def term(P1,Q1,P2,Q2,v):
  h,l=v>>30,v&((1<<30)-1)
  e=mul(tab,cnt,arr(P1),len(P1),arr(Q1),len(Q1),arr(P2),len(P2),arr(Q2),len(Q2),h,l)
  if e: fail('range' if e==1 else 'hash table full')
for t in lam:
  if type(t) is not list or len(t)!=2: fail('operator format')
  m,v=t; monomial(m,6); integer(v,-2**44,2**44,'multiplier'); P,Q=mono(m)
  if not m or len(set(P))<len(P) or len(set(Q))<len(Q) or len(P)>5 or len(Q)>5: fail('operator format')
  sab+=abs(v)*(1+U)*2.**13                                    # at most 32 hopping and 2 interaction products per site, 6 sites, at most 4 contraction patterns each
  if sab>=2.0**62: fail('integer range')
  v=v<<30; sites={(o[2],o[3]) for o in m}; hb=set()
  for x,y in sites:
    for d in((1,0),(-1,0),(0,1),(0,-1)):
      w=(x+d[0],y+d[1]); hb|={((x,y),w),(w,(x,y))}
  for a,b in hb:
    for s in(0,1): term([orb(s,*a)],[orb(s,*b)],P,Q,v); term(P,Q,[orb(s,*a)],[orb(s,*b)],-v)                                  # -lam [ -c+_a c_b , A ]
  for x in sites: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,-v*U); term(P,Q,[p,q],[q,p],v*U)
# ---- symmetry orbits
u=tab[tab[:,0]!=0]; del tab; c=canon_all(u[:,0],u[:,1],G); res={}
for (a,b,s),h,l in zip(c.tolist(),u[:,2].tolist(),u[:,3].tolist()):
  if s: res[a,b]=res.get((a,b),0)+s*((h<<30)+l)
print(len(res),'monomials up to symmetry',f't={time.time()-t0:.0f}s',flush=True)
# ---- spin rotations: omega([S+,A])=0, S+ = sum c+_u c_d ; [S+,c+_d]=c+_u, [S+,c_u]=-c_d
cc={}
def can(P,Q):
  a,b=np.array(P+[0],np.int64),np.array(Q+[0],np.int64); s=sort_sign(a,len(P))*sort_sign(b,len(Q))
  if not s: return None,0
  k=encode(a,len(P),b,len(Q))
  if k not in cc: cc[k]=canon(k[0],k[1],G)
  x,y,t=cc[k]; return (x,y),s*t
rel=[];seen=set(); todo=list(res); known=set(todo)
buf=np.zeros(16,np.int64)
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
# eliminate: every relation removes one monomial from the residual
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
i1=(1,1); d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
r1=F(final.pop(i1,0))/one; rn=F(final.pop(en[0],0))/one; l1=sum(abs(v) for v in final.values())/one; hb=n/2
e=r1+rn*hb-hb*l1; eb=F((e*10**8).__floor__(),10**8)
print(f'{len(rel)} spin relations; r_1 = {float(r1):.9f}, r_n = {float(rn):.9f} (chemical potential {float(rn)/2:.6f}), sum |r_m| = {float(l1):.3e} over {len(final)} monomials, t={time.time()-t0:.0f}s')
print(f'ACCEPTED: e({n}) >= {float(eb):.8f} at U={U}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_lower=str(eb),e_lower_float=float(eb))))
