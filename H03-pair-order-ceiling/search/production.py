# production by task list: production.py main|side fam:mu fam:mu1-mu2 ...    skips finished ones, warm start from the nearest finished end
from sets import *; import glob
GR=['0.25','0.75','1.25','1.5','1.75','2.25','3.15']; LAMP=str(Fr(23,10)*Fr(28284271,10**7)); DIR=os.environ.get('PDIR','cert_new'); HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(DIR,exist_ok=True)
NU=dict(l=dict(zip(GR,['1.25','1.5','2','2','2','2','1.25'])),r=dict(zip(GR,['5','5','4.25','4','3.75','3.25','3'])))
if __name__=='__main__':
  main=sys.argv[1]=='main'; kp=pruned([(os.path.join(HERE,'X1.pkl'),1.5e-5),(os.path.join(HERE,'W32.pkl'),3e-5)]); t0=time.time(); G_=Grid(f'{DIR}/a' if main else f'{DIR}/l',Y,LAMP,None if main else (lambda m:NU['l'][m]),Kset('H') if main else {},keep=kp,single=True,kkt=True); print('setup',time.time()-t0,flush=True)
  for t in sys.argv[2:]:
    fam,m=t.split(':'); G_.pre=f'{DIR}/{fam}'
    if not main: G_.nu=lambda x,f=fam:NU[f][x]
    if '-' in m: G_.middle(*m.split('-'),it=350,polish=((3.,90),)*4); continue
    if os.path.exists(f'{G_.pre}_{m}.sol.npz'): continue
    c=sorted((abs(float(f.split('_')[-1][:-8])-float(m)),f) for f in glob.glob(f'{G_.pre}_*.sol.npz')); G_.warm=G_.load(c[0][1])[:3] if c else None
    if G_.warm is None and fam=='r' and glob.glob(f'{DIR}/l_*.sol.npz'): G_.warm=G_.load(sorted(glob.glob(f'{DIR}/l_*.sol.npz'))[-1])[:3]
    G_.end(m,it=380,first=600,polish=((3.,90),)*4)
