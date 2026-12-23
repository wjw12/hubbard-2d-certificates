# certify the states at other densities and write ../bounds_density.json      usage: make_table.py   (from any directory)
import subprocess,sys,json,os
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rows=[]
def run(*a):
  r=subprocess.run([sys.executable,*a],capture_output=True,text=True,cwd=H); assert r.returncode==0,r.stdout+r.stderr; o=json.loads(r.stdout.strip().split('\n')[-1]); assert o['valid']; return o
for f,p in(('n1',18),('n15-16',18),('n13-16',17),('n3-4',16),('n1-2',14)):
  c=f'density/strip16x4_{f}.npz'; a=run('upper/check_upper.py',c); b=run('upper/check_upper_seam.py',c,str(p),'200'); assert a['n']==b['n']
  rows.append(dict(n=a['n'],e_upper=f"{a['e_upper_float']:.9f}",e_upper_rotated=f"{b['e_upper_float']:.9f}",tan_half_angle=f'{p}/200',cluster=a['cluster'],N=a['N'],certificate=c)); print(rows[-1],flush=True)
json.dump(dict(quantity="certified upper bounds on e(n), ground-state energy per site of the infinite square-lattice Hubbard model, t=1, U=8, t'=0, no chemical-potential term",checkers=dict(e_upper='python upper/check_upper.py <certificate>',e_upper_rotated='python upper/check_upper_seam.py <certificate> <p> <q>   with tan(phi/2)=p/q'),bounds=rows),open(f'{H}/bounds_density.json','w'),indent=1)
