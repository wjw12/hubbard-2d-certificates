# SU(2) DMRG for an open Lx x Ly Hubbard cluster at fixed N; exports the reduced tensors at chosen bond dimensions.
import sys,os,time,pickle,numpy as np
from pyblock2.driver.core import DMRGDriver,SymmetryTypes
Lx,Ly,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); Ms=[int(x) for x in sys.argv[4].split(',')]; nt=int(sys.argv[5]); sw=int(sys.argv[6]) if len(sys.argv)>6 else 6
d=DMRGDriver(scratch=os.environ['SCR'],symm_type=SymmetryTypes.SU2,n_threads=nt,stack_mem=int(float(os.environ.get('STACK','1.0e9'))))
L=Lx*Ly; d.initialize_system(n_sites=L,n_elec=N,spin=0)
b=d.expr_builder()
for x in range(Lx):
  for y in range(Ly):
    for X,Y in((x+1,y),(x,y+1)):
      if X<Lx and Y<Ly:
        i,j=x*Ly+y,X*Ly+Y
        b.add_term('(C+D)0',[i,j],-2**.5); b.add_term('(C+D)0',[j,i],-2**.5)
for i in range(L): b.add_term('((C+(C+D)0)1+D)0',[i]*4,8.0)
mpo=d.get_mpo(b.finalize(),iprint=0)
k=d.get_random_mps(tag='K',bond_dim=Ms[0],nroots=1,occs=[N/L]*L)
t0=time.time()
for a,m in enumerate(Ms):
  n1=[1e-3]*2+[1e-4]*(sw-4)+[1e-5] if a==0 else [1e-4]*2+[1e-5]*(sw-4)+[1e-6]
  e=d.dmrg(mpo,k,n_sweeps=sw,bond_dims=[m]*sw,noises=n1+[0],thrds=[1e-5]*(sw-1)+[1e-7],iprint=0,cutoff=1e-14)
  print(Lx,Ly,N,'m(SU2)',m,'E',e,'per site',e/L,'t',round(time.time()-t0),flush=True)
  k2=d.copy_mps(k,tag='C%d'%m)
