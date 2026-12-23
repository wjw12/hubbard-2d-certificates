from sos import *
# ceiling for a minimiser of e - mu n at a given physical mu: free density, stationarity with charged monomials, optional K blocks
F=dict(s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2), s3=dict(R1=4,Ecs=((0,3),(1,2)),R2=3), m=dict(R1=5,Ecs=((0,4),(1,3)),R2=2), m2=dict(R1=5,Ecs=((0,4),(1,2),(2,1)),R2=3), l=dict(R1=5,Ecs=((0,5),(1,3),(2,2)),R2=3),
  sD=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),)), sE=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEs=((1,1),)), sDE=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),),EEs=((1,1),)), sT=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),),ED1s=((1,1),),EEs=((1,1),),TEs=((1,1),)),
  sq=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,quarts=((1,2),)), sc=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((1,2),)), s5=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEcs=((1,1),)), s2=dict(R1=4,Ecs=((0,3),(1,2),(2,1)),R2=2))
c_=[c1(z) for z in ball(1)]; on=[Ec(z,z,z) for z in ball(1)]; nn=[(1,0),(-1,0),(0,1),(0,-1)]; o=(0,0)
KS=dict(n={}, H=dict(h=[c1(z) for z in ball(2)]+[Ec(z,z,z) for z in ball(2)]), h=dict(h=c_+on), h2=dict(h=c_+[Ec(*t) for t in shifted(3,1,1)]), p=dict(s=[D0(o,d) for d in nn]+[E1(o,d) for d in nn]+[E1(d,o) for d in nn]), pv=dict(s=[D0(o,d) for d in nn]+[E1(o,d) for d in nn]+[E1(d,o) for d in nn],v=[D1(o,d) for d in nn]+[T1(o,d) for d in nn]+[T1(d,o) for d in nn]))
def Kset(k):
  return {s:l+([fc(p) for p in l if opch(p)] if s in 'hv' else [conj(p) for p in l if opch(p)]) for s,l in KS[k].items()}
EU=(-.683,-.70,-.72)
if __name__=='__main__':
  mu=float(sys.argv[4]) if len(sys.argv)>4 else 1.7; gpu=len(sys.argv)>5
  for w in sys.argv[1].split(','):
   for k in sys.argv[2].split(','):
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
    for lam in eval(sys.argv[3]):
      c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5,mu=mu)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); d,_=expand(P,B['Ex'],B['const'],{DENS:2.})
      r=S.run(c,c0,iters=it,verbose=0); it=500; print(f"{w} K {k} mu {mu} lam {lam} primal {r['primal']+.875*mu:.5f} lb {r['lb']+.875*mu:.5f} n {d@r['z']:.4f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-.875*mu-r["lb"])/lam if lam else 9:.4f}' for eu in EU)+f" pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
