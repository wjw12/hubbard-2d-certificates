# independent check of check_upper_seam.py: two 2x3 clusters stacked in y as one explicit 12-site vector, gates and energy by fermion operators
import os,sys,subprocess,json,numpy as np,runpy,io,contextlib
H=os.path.dirname(os.path.abspath(__file__))+'/'; f,p,q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
sys.argv=['test_upper.py',f]; src=open(H+'test_upper.py').read(); src=src[:src.index('au=np.array')]; g={}; exec(src,g); psi=g['psi']; Lx,Ly,L=g['Lx'],g['Ly'],g['L']
psi=psi/np.sqrt(psi@psi); n=2*L; v=np.kron(psi,psi)                                 # sites of the lower cluster first
w0=np.nonzero(v)[0]; v=(w0,v[w0]); occ=lambda i,s,k:((k//4**(n-1-i))%4>>s)&1               # vectors as (codes, values); local code 0 empty, 1 up, 2 down, 3 both
def sgn(i,s,k):                                                                     # (-1)^(electrons before mode (i,s)); order up before down on a site
  b=k//4**(n-1-i)//4; t=np.zeros(len(k),np.int64)
  while b.any(): t+=(b&1)+(b>>1&1); b=b//4
  return 1-2*((t+(occ(i,0,k) if s else 0))&1)
def c(i,s,w):                                                                       # c_{i s} w
  k,x=w; m=occ(i,s,k)==1; k=k[m]; return k-(s+1)*4**(n-1-i),sgn(i,s,k)*x[m]
def cd(i,s,w):
  k,x=w; m=occ(i,s,k)==0; k=k[m]; return k+(s+1)*4**(n-1-i),sgn(i,s,k)*x[m]
def nn(i,s,w,e=1): k,x=w; m=occ(i,s,k)==e; return k[m],x[m]                          # e=1: n w ; e=0: (1-n) w
def add(*t):                                                                        # sum of f*w
  k=np.concatenate([w[0] for f,w in t]); x=np.concatenate([f*w[1] for f,w in t]); q_,i=np.unique(k,return_inverse=True); return q_,np.bincount(i,x,len(q_))
def dot(a,b): _,i,j=np.intersect1d(a[0],b[0],assume_unique=True,return_indices=True); return float(a[1][i]@b[1][j])
def T(a,b,w):                                                                       # (M - M^+)/2, M = sum n_a,-s c+_as c_bs (1-n_b,-s) + (a<->b)
  r=[]
  for i,j in((a,b),(b,a)):
    for s in(0,1): r.append((.5,nn(i,1-s,cd(i,s,c(j,s,nn(j,1-s,w,0)))))); r.append((-.5,nn(j,1-s,cd(j,s,c(i,s,nn(i,1-s,w))),0)))
  return add(*r)
def energy(v,bonds,sites):
  e=8*sum(dot(v,nn(i,0,nn(i,1,v))) for i in sites)
  for i,j in bonds:
    for s in(0,1): e-=2*dot(v,cd(i,s,c(j,s,v)))
  return e
site=lambda t,x,y:t*L+x*Ly+y
bonds=[(site(t,x,y),site(t,X,Y)) for t in(0,1) for x in range(Lx) for y in range(Ly) for X,Y in((x+1,y),(x,y+1)) if X<Lx and Y<Ly]; seam=[(site(0,x,Ly-1),site(1,x,0)) for x in range(Lx)]
e0=energy(v,bonds+seam,range(n)); den=p*p+q*q
for a,b in seam: t=T(a,b,v); v=add((1,v),(2*p*q/den,t),(2*p*p/den,T(a,b,t)))
print('norm after the gates',dot(v,v)); e1=energy(v,bonds+seam,range(n))
o=[json.loads(subprocess.run([sys.executable,H+'check_upper_seam.py',f,*a],capture_output=True,text=True).stdout.strip().split('\n')[-1])['e_upper_float'] for a in([],[str(p),str(q)])]
print('two clusters: energy without gates',e0,'change',e1-e0,'| checker: energy',2*L*o[0],'change',L*(o[1]-o[0])); assert abs(e1-e0-L*(o[1]-o[0]))<1e-7 and abs(e0-2*L*o[0])<1e-7
