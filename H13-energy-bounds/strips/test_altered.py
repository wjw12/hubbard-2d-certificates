"""Altered certificates of the upper bound: each must be rejected with a message, or give a bound that is not below the one of the unaltered file (tolerance 2e-6).   test_altered.py certificate.npz

An altered file may be a valid certificate of its own, because the state is defined by the numbers in the file and the program computes its energy."""
import sys,os,subprocess,tempfile,numpy as np
src=sys.argv[1]; Z={k:v.astype(float) if v.dtype.kind=='f' or k=='data' else v for k,v in np.load(src,allow_pickle=False).items()}; here=os.path.dirname(os.path.abspath(__file__)); d=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(src))); f=f'{d}/t.npz'; bad=0; cp=lambda:{k:v.copy() for k,v in Z.items()}
def run(z,name,want='',core=None,raw=None):                             # want: R rejected, '' rejected or a bound not below the true one
  global bad
  if raw is None: np.savez(f,**z)
  else: open(f,'wb').write(raw)
  r=subprocess.run([sys.executable,f'{here}/check_strips.py',f],capture_output=True,text=True,env=dict(os.environ,**({'OPENBLAS_CORETYPE':core} if core else {}))); l=[x for x in r.stdout.splitlines() if x.startswith(('PROVED','REJECTED'))]; l=l[-1] if l else ''
  v=float(l.split('<=')[1].split()[0]) if l.startswith('PROVED') else None; last=r.stdout.strip().split('\n')[-1]; ok=bool(l) and last==l and r.returncode==(0 if v is not None else 1) and (v is None or (want=='' and v>=true-2e-6)); bad+=not ok; print(f"{'' if ok else 'UNEXPECTED '}{name}: {l or 'no verdict: '+r.stderr.strip()[-160:]}",flush=True); return v
true=-9.; true=run(Z,'unchanged'); rh=[k for k in Z if k.startswith('rho')]; q=max(rh,key=lambda k:len(Z[k]))
def alt(name,want='',core=None,**k):
  z=cp()
  for a,g in k.items():
    a=q if a=='rho' else a
    if callable(g): h=g(z[a]); z[a]=z[a] if h is None else h
    else: z[a]=np.array(g)
  run(z,name,want,core)
def at(*i,v=None,add=None):
  def g(x):
    if add is not None: x[i]+=add
    else: x[i]=v
  return g
def huge(a):                                                            # a forged gate that an earlier version of the checker accepted with one matrix kernel: two huge columns in the kernel of the hopping in the one-electron sector
  def g(x):
    k=[int(np.ravel_multi_index(p,(4,)*4)) for p in((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))]; B=np.zeros((4,4)); B[:,0]=a*np.array([1,1,-1,-1]); B[:,1]=a*np.array([1,-1,1,-1]); x[0][np.ix_(k,k)]=B
  return g
for c in(None,'Nehalem','Haswell'): alt(f'forged gate with entries 1e160, kernel {c or "default"}','R',c,gates=huge(1e160))
alt('forged gate with entries 1e3','R',gates=huge(1e3)); alt('gate times 1+1e-6','R',gates=lambda x:x*(1+1e-6)); alt('gate times 1e200','R',gates=lambda x:x*1e200); alt('gate element that changes N','R',gates=at(0,0,1,v=1e-3)); alt('NaN in a gate','R',gates=at(0,17,17,v=np.nan)); alt('infinite number in a gate','R',gates=at(0,17,17,v=np.inf)); alt('gate with a zero column','R',gates=at(1,slice(None),0,v=0.)); alt('gate with changed signs',gates=lambda x:x*np.where(np.arange(256)%7==0,-1.,1.))
alt('spin label changed','R',keys=at(5,6,add=1)); alt('N changed on the right','R',keys=at(5,5,add=1)); alt('charge of the site changed','R',keys=at(5,3,add=1)); alt('site state that does not exist','R',keys=at(5,4,v=5)); alt('negative block size','R',keys=at(5,7,v=-1)); alt('pointer outside the data','R',ptr=at(5,v=10**12)); alt('labels as real numbers','R',keys=lambda x:x.astype(float)); alt('site number outside the cell','R',keys=at(5,0,v=10**6))
if 'scale' in Z: alt('one scale times 1.01','R',scale=at(5,v=float(Z['scale'][5])*1.01)); alt('scale negative','R',scale=at(5,v=-1.)); alt('scale infinite','R',scale=at(5,v=np.inf)); alt('one scale missing','R',scale=lambda x:x[:-1])
sc=1/float(Z['scale'].max()) if 'scale' in Z else 1.                          # 1 in units of the stored data (largest scale)
alt('tensor element + 1e-3 or more','R',data=at(1000,add=1e-3*sc if sc>1 else 1e-3)); alt('one unit of the last digit',data=at(1000,add=1. if sc>1 else 1e-7)); alt('NaN in a tensor','R',data=at(77,v=np.nan)); alt('tensor element 1e200','R',data=at(77,v=1e200)); alt('data one short','R',data=lambda x:x[:-1])
alt('one block of rho times 1.001',rho=lambda x:x*1.001); alt('rho indefinite','R',rho=lambda x:x-1e-3*np.eye(len(x))); alt('NaN in rho','R',rho=at(0,0,v=np.nan)); alt('rho with entries 1e308',rho=lambda x:x*0+1e308); alt('rho of wrong size','R',rho=lambda x:x[:-1,:-1])
z=cp(); [z.__setitem__(k,-z[k]) for k in rh]; run(z,'all of rho negative'); z=cp(); [z.__setitem__(k,np.eye(len(z[k]))) for k in rh]; run(z,'rho = unit matrix','R'); z=cp(); del z[q]; run(z,'a block of rho missing','R')
alt('one electron more','R',nc=int(Z['nc'])+1); alt('odd shift','R',shift=1); alt('shift by two columns',shift=2); alt('spins not exchanged',flip=0); alt('flip = 2','R',flip=2); alt('W = 3','R',W=3); alt('W = 5','R',W=5); alt('W is a word','R',W='4'); alt('more than 32 columns','R',n=int(Z['n'])*9,nc=int(Z['nc'])*9); alt('text array added','R',note='abc'); run(None,'not a certificate file','R',raw=b'not a certificate')
os.remove(f); os.rmdir(d); print('all as expected' if not bad else f'{bad} UNEXPECTED'); sys.exit(bool(bad))
