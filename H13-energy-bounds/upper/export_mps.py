# block2 SU(2) MPS -> left-canonical reduced tensors, quantised.  export_mps.py scratch tag Lx Ly N step out.npz
import sys,numpy as np
from pyblock2.driver.core import DMRGDriver,SymmetryTypes
from pyblock2.algebra.io import MPSTools
scr,tag,Lx,Ly,N,step,out=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]),float(sys.argv[6]),sys.argv[7]
d=DMRGDriver(scratch=scr,clean_scratch=False,symm_type=SymmetryTypes.SU2,n_threads=1,stack_mem=int(5e8)); L=Lx*Ly
d.initialize_system(n_sites=L,n_elec=N,spin=0)
k=d.load_mps(tag=tag); k=d.copy_mps(k,tag='EXP'); k,_=d.adjust_mps(k,dot=1); d.align_mps_center(k,ref=L-1)
T=MPSTools.from_block2(k).tensors
sec=[{(0,0):1}]; blocks=[]
for i,t in enumerate(T):
  bl={}
  for b in t.blocks:
    q=[(x.n,x.twos) for x in b.q_labels]; m=np.asarray(b.reduced)
    if i==0: ql,qs,qr=(0,0),q[0],q[-1] if len(q)>1 else None; m=m.reshape(1,-1) if len(q)>1 else m
    elif len(q)==2: ql,qs,qr=q[0],q[1],(N,0); m=m.reshape(-1,1)
    else: ql,qs,qr=q; m=m.reshape(m.shape[0],m.shape[-1])
    bl[ql,qs,qr]=m
  blocks.append(bl)
# check isometry of the reduced tensors and build Schmidt weights from the right
def rdims(bl): return {qr:m.shape[1] for (ql,qs,qr),m in bl.items()}
g=0
for bl in blocks[:-1]:
  G={}
  for (ql,qs,qr),m in bl.items(): G[qr]=G.get(qr,0)+m.T@m
  g=max(g,max(abs(v-np.eye(len(v))).max() for v in G.values()))
print('left-canonical defect',g,'last tensor norm2',sum((m**2).sum() for m in blocks[-1].values()))
# right environments of the full (multiplet) norm, conditional per multiplet state: rho_j a,a' with weight (2j'+1)/(2j+1)
R={(N,0):np.ones((1,1))}; lam=[None]*L
for i in range(L-1,-1,-1):
  lam[i]={q:np.sqrt(np.maximum(np.diag(v),1e-14)) for q,v in R.items()}; Rn={}
  for (ql,qs,qr),m in blocks[i].items(): Rn[ql]=Rn.get(ql,0)+m@R[qr]@m.T*(qr[1]+1)/(ql[1]+1)
  R=Rn
print('norm',R)
rec=[];data=[];nz=0
for i,bl in enumerate(blocks):
  for (ql,qs,qr),m in sorted(bl.items()):
    # weight of an entry error in column b: rho_bb(per state) * (2j+1); column step is a power of two
    e=np.clip(np.floor(np.log2(step/(lam[i][qr]*np.sqrt(qr[1]+1)))),-40,-3).astype(int); q=np.rint(m/2.0**e).astype(np.int64)
    rec.append([i,*ql,*qs,*qr,*m.shape]); data.append((q,e)); nz+=q.size
ints=np.concatenate([q.ravel() for q,e in data]); exps=np.concatenate([e for q,e in data]).astype(np.int8)
assert abs(ints).max()<2**31
lo=(ints&0xff).astype(np.uint8); z=np.where(np.abs(ints)<128); 
small=np.abs(ints)<=127; body=np.where(small,ints,-128).astype(np.int8); big=ints[~small].astype(np.int32)
import zipfile,lzma  # npz container with LZMA members (about 10 % smaller than deflate); np.load reads it
with zipfile.ZipFile(out,'w',zipfile.ZIP_LZMA) as f:
  for k,v in dict(Lx=np.array(Lx),Ly=np.array(Ly),N=np.array(N),rec=np.array(rec,dtype=np.int16),body=body,big=big,exps=exps).items():
    with f.open(k+'.npy','w') as g_: np.lib.format.write_array(g_,v)
import os; print('entries',nz,'big',len(big),'file bytes',os.path.getsize(out))
