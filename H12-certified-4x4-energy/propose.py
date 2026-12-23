#!/usr/bin/env python3
"""Optional accelerator for verify.cpp (./verify -gpu "python propose.py" all). NOT TRUSTED.

It proposes approximate solutions of (M + diag) x = r by conjugate gradients in single precision on the GPU.
verify.cpp rounds every proposal to integers and computes its residual exactly on the CPU, so a wrong proposal
can only make the verification fail."""
import sys
import cupy as cp
import numpy as np

SRC = """
#define COLUMN int c=threadIdx.x; long b=blockIdx.x, end=min(n,(b+1)*H); double s=0,t=0;
extern "C" __global__ void spmm(int m,const unsigned*ptr,const unsigned*mid,const unsigned*col,const float*dg,const float*x,float*y){
  long i=blockIdx.x; int c=threadIdx.x; float s=dg[i]*x[i*m+c]; unsigned k=ptr[i];                      // y = A x
  for(;k<mid[i];k++) s+=x[(long)col[k]*m+c];
  for(;k<ptr[i+1];k++) s-=x[(long)col[k]*m+c];
  y[i*m+c]=s; }
extern "C" __global__ void start(long n,int m,const float*w,const float*dg,const float*r,float*x,float*p,double*o){
  COLUMN for(long i=b*H;i<end;i++){ float v=r[i*m+c],z=v/dg[i]; x[i*m+c]=0; p[i*m+c]=z; s+=(double)w[i]*v*z; } o[b*m+c]=s; }
extern "C" __global__ void dot(long n,int m,const float*w,const float*p,const float*q,double*o){
  COLUMN for(long i=b*H;i<end;i++) s+=(double)w[i]*p[i*m+c]*q[i*m+c]; o[b*m+c]=s; }
extern "C" __global__ void update(long n,int m,const float*w,const float*dg,const float*a,const float*p,const float*q,float*x,float*r,double*o,double*o2){
  COLUMN for(long i=b*H;i<end;i++){ x[i*m+c]+=a[c]*p[i*m+c]; float v=r[i*m+c]-=a[c]*q[i*m+c]; double g=(double)w[i]*v*v; s+=g; t+=g/dg[i]; } o[b*m+c]=s; o2[b*m+c]=t; }
extern "C" __global__ void direct(long n,int m,const float*dg,const float*a,const float*r,float*p){
  COLUMN for(long i=b*H;i<end;i++) p[i*m+c]=r[i*m+c]/dg[i]+a[c]*p[i*m+c]; }
"""
H = 512                                              # rows per partial sum
mod = cp.RawModule(code=f"#define H {H}L\n" + SRC)
K = {k: mod.get_function(k) for k in ("spmm", "start", "dot", "update", "direct")}


def run(name, *a):                                   # one thread per column, one block per H rows
    K[name]((-(-n // H),), (m,), (np.int64(n), np.int32(m), *a))


total = lambda o: o.sum(0).get()
single = lambda v: cp.asarray(v.astype(np.float32))

print("ready", flush=True)
for line in sys.stdin:
    cmd, *arg = line.split()
    if cmd == "matrix":                              # file: ptr, mid, col, om, diag, two slots of right-hand sides / solutions
        n, nnz, m = map(int, arg[1:])
        f = np.memmap(arg[0], np.uint32, "r+")
        cut = np.cumsum([0, n + 1, n, nnz, n, n, n * m, n * m])
        part = [f[a:b] for a, b in zip(cut, cut[1:])]
        A = None
        A = [cp.asarray(v) for v in part[:3]]
        om = cp.asarray(part[3].view(np.float32))
        slot = [np.asarray(v.view(np.float32)).reshape(n, m) for v in part[5:]]
        x = p = q = r = None
        o, o2 = (cp.empty((-(-n // H), m)) for _ in range(2))
        x, p, q, r = (cp.empty((n, m), cp.float32) for _ in range(4))
    elif cmd == "diag":
        dg = cp.asarray(part[4].view(np.float32))
    elif cmd == "solve":
        s, target = slot[int(arg[0])], np.array(arg[1:], float)
        r.set(s)
        run("start", om, dg, r, x, p, o)
        rz = total(o)
        for it in range(80):
            K["spmm"]((n,), (m,), (np.int32(m), *A, dg, p, q))
            run("dot", om, p, q, o)
            pq = total(o)
            run("update", om, dg, single(np.where(pq > 0, rz / np.where(pq > 0, pq, 1), 0)), p, q, x, r, o, o2)
            if (total(o) <= target).all():
                break
            new = total(o2)
            run("direct", dg, single(np.where(rz > 0, new / np.where(rz > 0, rz, 1), 0)), r, p)
            rz = new
        x.get(out=s)
        print(arg[0], it + 1, flush=True)
