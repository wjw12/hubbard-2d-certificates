# integer state for check_upper_exact.py from a file of export_mps.py:  make_exact.py in.npz bits out.npz
import sys,zipfile,io,numpy as np
f,b,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; z=np.load(f); body=z['body'].astype(np.int64); body[body==-128]=z['big']; ex=z['exps'].astype(int); o=[]; p=q=0
for i,nl,jl,ns,js,nr,jr,r,c in z['rec'].astype(int).tolist():       # 1/sqrt(2j+1) of the Clebsch-Gordan coefficient goes into the matrix; the rest is an integer factor
  M=np.ldexp(body[p:p+r*c].reshape(r,c).astype(float),ex[q:q+c]); p+=r*c; q+=c; o.append(np.rint(M*2.0**b/(np.sqrt(jl+1) if ns==1 else 1)).astype(np.int64).ravel())
o=np.concatenate(o); assert abs(o).max()<2**15
with zipfile.ZipFile(out,'w',zipfile.ZIP_LZMA) as w:
  for k,a in dict(Lx=z['Lx'].astype(np.int64),Ly=z['Ly'].astype(np.int64),N=z['N'].astype(np.int64),rec=z['rec'],body=o.astype(np.int16)).items(): t=io.BytesIO(); np.save(t,a); w.writestr(k+'.npy',t.getvalue())
print(len(o),'integers, largest',abs(o).max())
