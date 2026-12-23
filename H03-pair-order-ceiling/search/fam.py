from sos import *
from stability import Kset
# operator-family comparison at fixed density 7/8, mu 1.7, lambda 2.5 (floating point).   fam.py "[(name,dict(...),K),...]"
def one_(name,kw,k='n',mu=1.7,lam=2.5,it=600,gpu=False,n=7/8,ret=False):
  t0=time.time(); import io,contextlib
  with contextlib.redirect_stdout(io.StringIO()) as g:
    P=make(family(**kw),'f_'+name,Kset(k) if isinstance(k,str) else k); B=assemble(P,n=n,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250,kkt=True,single=True)
    c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); r=S.run(c,c0,iters=it,verbose=0,polish=((3.,100),(3.,150)))
  print(f"{name} {kw} K {k if isinstance(k,str) else 0} mu {mu} lam {lam} lb {r['lb']:.5f} dual {r['dual']:.5f} primal {r['primal']:.5f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-r["lb"])/lam:.4f}' for eu in(-.6855,-.70,-.72))+f" | dual {(-.6855-r['dual'])/lam:.4f} maxblock {max(b[2] for b in B['blocks'])} mom {S.nz} rel {len(mo)} pr {r['pr']:.1e} dr {r['dr']:.1e} t {time.time()-t0:.0f}",flush=True)
  if ret: return P,B,S,r,mo
if __name__=='__main__':
  for a in eval(sys.argv[1]): one_(*a)
