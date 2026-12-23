#!/usr/bin/env python3
"""Independent floating-point check of the last step of check_ceiling.py: for a grid of mu the largest mean of F^2 over distributions of the
density with mean 7/8 is computed as a linear program on a fine grid of densities.  usage: test_average.py inputs.json lines.json"""
import sys,json,numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
w=json.load(open(sys.argv[1])); z=json.load(open(sys.argv[2])); eup=[(float(F(a)),float(F(b))) for a,b in w['e_upper']]; elo=float(F(w['e_lower'])); n0=.875
lo=max((elo-e)/(n0-n) for n,e in eup if n<n0); hi=min((e-elo)/(n-n0) for n,e in eup if n>n0); d=np.unique(np.concatenate([np.linspace(-n0,2-n0,1501),np.linspace(-.1,.1,801)])); best=0
for mu in np.linspace(lo,hi,81):
  g=np.full(len(d),9.)
  for f in z['families']:
    for m1,m2,lam,q in f:
      m1,m2,lam=float(F(m1)),float(F(m2)),float(F(lam))
      if m1<=mu<=m2:
        t=(mu-m1)/(m2-m1); b=np.array([(1-t)**2,2*t*(1-t),t*t])@np.array([[float(F(x)) for x in r] for r in q])
        for n,e in eup: g=np.minimum(g,(e-mu*(n-n0)+mu*d-b[0]-b[1]*d)/lam)
  k=g>=0; r=linprog(-g[k]**2,A_eq=np.vstack([np.ones(k.sum()),d[k]]),b_eq=[1,0],bounds=(0,None),method='highs'); a=(8*-r.fun)**.5 if r.status==0 else 0.; best=max(best,a); print(f'mu {mu:.4f}: A at density 7/8 {8**.5*np.interp(0,d,g):.5f}, largest average {a:.5f}, densities {np.round(d[k][r.x>1e-9]+n0,4) if r.status==0 else None}')
print('largest',best)
