# independent check of check_upper_exact.py.  (1) 4x2 cluster: <psi|psi> and <psi|H|psi> from the Fock-space vector, all digits.
# (2) 2x3 cluster: energy change by the rotations from an explicit vector of two clusters (12 sites), in double precision.
import os,sys,subprocess,json,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
def vector(f):                                                     # exact integers; configuration code in base 4, site 0 leading
  z=np.load(f); L=int(z['Lx'])*int(z['Ly']); vec={(0,0,0):np.ones((1,1),object)}; p=0; rec=z['rec'].astype(int).tolist(); body=z['body'].astype(int)
  for i in range(L):
    new={}
    for r in rec:
      if r[0]!=i: continue
      _,nl,jl,ns,js,nr,jr,a,b=r; M=body[p:p+a*b].reshape(a,b).astype(object); p+=a*b
      for ml in range(-jl,jl+1,2):
        for code,ms in {0:((0,0),),2:((3,0),),1:((1,1),(2,-1))}[ns]:
          if abs(ml+ms)>jr or (nl,jl,ml) not in vec: continue
          c=1 if ns!=1 or jr>jl else {1:-(jl-ml),-1:jl+ml}[ms]//2
          t=new.setdefault((nr,jr,ml+ms),np.zeros((4**(i+1),b),object)); t[code::4]+=c*vec[nl,jl,ml].dot(M)
    vec=new
  (v,)=vec.values(); return z,L,v[:,0]
dig=lambda k,i,n:(k>>2*(n-1-i))&3
def ann(i,s,n,w):                                                  # c_is on (codes, values)
  k,x=w; m=(dig(k,i,n)>>s&1)==1; k,x=k[m],x[m]; t=(dig(k,i,n)&1)*s
  for j in range(i): d=dig(k,j,n); t=t+(d&1)+(d>>1)
  return k-((s+1)<<2*(n-1-i)),x*(1-2*(t&1))
def cre(i,s,n,w):
  k,x=w; m=(dig(k,i,n)>>s&1)==0; k,x=k[m],x[m]; t=(dig(k,i,n)&1)*s
  for j in range(i): d=dig(k,j,n); t=t+(d&1)+(d>>1)
  return k+((s+1)<<2*(n-1-i)),x*(1-2*(t&1))
def num(i,s,n,w,e): k,x=w; m=(dig(k,i,n)>>s&1)==e; return k[m],x[m]
def dot(v,w): o=np.argsort(v[0]); k=v[0][o]; q=np.minimum(np.searchsorted(k,w[0]),len(k)-1); m=k[q]==w[0]; return (v[1][o][q[m]]*w[1][m]).sum()
def energy(v,n,bonds,sites): return 8*sum((lambda w:(w[1]*w[1]).sum())(num(i,0,n,num(i,1,n,v,1),1)) for i in sites)-2*sum(dot(ann(i,s,n,v),ann(j,s,n,v)) for i,j in bonds for s in(0,1))
def run(*a): return json.loads(subprocess.run([sys.executable,H+'check_upper_exact.py',*a],capture_output=True,text=True).stdout.strip().split('\n')[-1])
inner=lambda Lx,Ly,o=0:[(o+x*Ly+y,o+X*Ly+Y) for x in range(Lx) for y in range(Ly) for X,Y in((x+1,y),(x,y+1)) if X<Lx and Y<Ly]
f=H+'m42_int.npz'; z,L,psi=vector(f); k=np.nonzero(psi)[0]; v=(k,psi[k]); j=run(f); nu=(v[1]*v[1]).sum(); h=energy(v,L,inner(int(z['Lx']),int(z['Ly'])),range(L))
print(f'4x2 cluster: <psi|psi> = {nu}\n             <psi|H|psi> = {h}\n  checker: {"both numbers agree in all digits" if (str(nu),str(h))==(j["norm"],j["energy"]) else "DIFFERENT"}'); assert (str(nu),str(h))==(j['norm'],j['energy'])
f=H+'m23_int.npz'; z,L,psi=vector(f); Lx,Ly=int(z['Lx']),int(z['Ly']); k=np.nonzero(psi)[0]; x=psi[k].astype(float); x/=np.sqrt(x@x); n=2*L; v0=((k[:,None]*4**L+k[None]).ravel(),(x[:,None]*x[None]).ravel())
seam=[(X*Ly+Ly-1,L+X*Ly) for X in range(Lx)]; bonds=inner(Lx,Ly)+inner(Lx,Ly,L)+seam
def add(*t): k=np.concatenate([w[0] for c,w in t]); x=np.concatenate([c*w[1] for c,w in t]); q,i=np.unique(k,return_inverse=True); return q,np.bincount(i,x,len(q))
def T(a,b,w):                                                      # (M - M^+)/2, M = sum n_a,-s c+_as c_bs (1-n_b,-s) + (a <-> b)
  r=[]
  for i,j in((a,b),(b,a)):
    for s in(0,1): r+=[(.5,num(i,1-s,n,cre(i,s,n,ann(j,s,n,num(j,1-s,n,w,0))),1)),(-.5,num(j,1-s,n,cre(j,s,n,ann(i,s,n,num(i,1-s,n,w,1))),0))]
  return add(*r)
for p,q in((9,100),(-31,100)):
  v=v0; den=p*p+q*q
  for a,b in seam: t=T(a,b,v); v=add((1,v),(2*p*q/den,t),(2*p*p/den,T(a,b,t)))
  j0,j=run(f),run(f,str(p),str(q)); e=energy(v,n,bonds,range(n))-energy(v0,n,bonds,range(n)); c=L*(j['e_upper_float']-j0['e_upper_float'])
  print(f'2x3 cluster, tan(phi/2) = {p}/{q}: energy change per cluster {e:.9f}, checker {c:.9f} (bounds rounded up to 1e-9 per site)'); assert abs(e-c)<1.3e-8
