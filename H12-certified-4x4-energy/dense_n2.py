# independent path for tests: full-space matrix from second quantization on 32 spin orbitals (bit strings), torus coordinates
import numpy as np, itertools, sys
n=int(sys.argv[1]); U=8
site=lambda x,y:(x%4)+4*(y%4)
hops=[(site(x,y),site(x+a,y+b)) for x in range(4) for y in range(4) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
occ=[sum(1<<i for i in c) for c in itertools.combinations(range(16),n)]
st=[(d<<16)|u for u in occ for d in occ]; ix={s:i for i,s in enumerate(st)}
H=np.zeros((len(st),)*2)
par=lambda s,i:bin(s&((1<<i)-1)).count('1')&1
for a,s in enumerate(st):
    H[a,a]=U*bin(s&(s>>16)&0xffff).count('1')
    for sp in(0,16):
        for i,j in hops:   # -c+_j c_i
            i1,j1=i+sp,j+sp
            if s>>i1&1 and not s>>j1&1:
                t=s^(1<<i1); r=t|(1<<j1)
                H[ix[r],a]-=(-1)**(par(s,i1)+par(t,j1))
assert (H==H.T).all(); print(len(st),"built",flush=True)
import cupy as cp
w=cp.linalg.eigvalsh(cp.asarray(H)).get(); np.save(sys.argv[2],w); print(w[:12])
