# start DMRG of a long strip from the product of nt optimised shorter strips.  tile_init.py srcscratch tag Lx0 Ly N0 nt Ms sweeps nthreads
import sys,os,time,numpy as np
from pyblock2.driver.core import DMRGDriver,SymmetryTypes
from pyblock2.algebra.io import MPSTools
from pyblock2.algebra.core import SubTensor,Tensor,MPS
src,tag,Lx0,Ly,N0,nt=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); Ms=[int(x) for x in sys.argv[7].split(',')]; sws=[int(x) for x in sys.argv[8].split(',')]; th=int(sys.argv[9])
L0=Lx0*Ly; L=L0*nt; Lx=Lx0*nt; N=N0*nt
d=DMRGDriver(scratch=src,clean_scratch=False,symm_type=SymmetryTypes.SU2,n_threads=th,stack_mem=int(5e8)); d.initialize_system(n_sites=L0,n_elec=N0,spin=0)
k=d.load_mps(tag=tag); k=d.copy_mps(k,tag='EXP'); k,_=d.adjust_mps(k,dot=1); d.align_mps_center(k,ref=L0-1); T=MPSTools.from_block2(k).tensors
rec=[]
for i,t in enumerate(T):
  o=[]
  for b in t.blocks:
    q=[(x.n,x.twos) for x in b.q_labels]; m=np.array(b.reduced)
    if i==0: ql,qs,qr=(0,0),q[0],q[-1]; m=m.reshape(1,-1)
    elif len(q)==2: ql,qs,qr=q[0],q[1],(N0,0); m=m.reshape(-1,1)
    else: ql,qs,qr=q; m=m.reshape(m.shape[0],m.shape[-1])
    o.append((ql,qs,qr,m))
  rec.append(o)
d=DMRGDriver(scratch=os.environ['SCR'],symm_type=SymmetryTypes.SU2,n_threads=th,stack_mem=int(float(os.environ.get('STACK','1.2e9')))); d.initialize_system(n_sites=L,n_elec=N,spin=0)
S=d.bw.SX if hasattr(d.bw,'SX') else d.bw.b.SU2; mk=lambda q:S(q[0],q[1],0)
ts=[]
for c in range(nt):
  for i,o in enumerate(rec):
    B=[]; g=c*L0+i
    for ql,qs,qr,m in o:
      a,b=(ql[0]+c*N0,ql[1]),(qr[0]+c*N0,qr[1])
      if g==0: B.append(SubTensor(reduced=m.reshape(1,-1).copy(),q_labels=(mk(qs),mk(b))))
      elif g==L-1: B.append(SubTensor(reduced=m.reshape(-1,1).copy(),q_labels=(mk(a),mk(qs))))
      else: B.append(SubTensor(reduced=m[:,None,:].copy(),q_labels=(mk(a),mk(qs),mk(b))))
    ts.append(Tensor(blocks=B))
basis=[{mk((0,0)):1,mk((1,1)):1,mk((2,0)):1} for _ in range(L)]
k=MPSTools.to_block2(MPS(tensors=ts),basis,center=L-1,tag='K')
b=d.expr_builder()
for x in range(Lx):
  for y in range(Ly):
    for X,Y in((x+1,y),(x,y+1)):
      if X<Lx and Y<Ly:
        i,j=x*Ly+y,X*Ly+Y; b.add_term('(C+D)0',[i,j],-2**.5); b.add_term('(C+D)0',[j,i],-2**.5)
for i in range(L): b.add_term('((C+(C+D)0)1+D)0',[i]*4,8.0)
mpo=d.get_mpo(b.finalize(),iprint=0); t0=time.time()
print('start energy per site',d.expectation(k,mpo,k)/L,flush=True)
k,_=d.adjust_mps(k,dot=2)
for m,sw in zip(Ms,sws):
  nz=[1e-4]*(sw//2)+[1e-5]*(sw-sw//2-1)+[0]
  e=d.dmrg(mpo,k,n_sweeps=sw,bond_dims=[m]*sw,noises=nz,thrds=[1e-5]*(sw-1)+[1e-6],iprint=0,cutoff=1e-14); d.copy_mps(k,tag='C%d'%m)
  print(Lx,Ly,N,'m(SU2)',m,'E',e,'per site',e/L,'t',round(time.time()-t0),flush=True)
