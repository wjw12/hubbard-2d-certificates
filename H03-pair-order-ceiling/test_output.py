"""test_output.py small.npz: text in the input must not imitate a result.  Forged verdict lines are put at every place where the programs read text: file names,
names of arrays and blocks, keys, numbers, arguments.  Expected: exit code not 0, nothing but plain characters and the program's own line breaks on both outputs, no line that starts like an acceptance."""
import sys,os,re,json,shutil,subprocess,tempfile,numpy as np
W=os.path.dirname(os.path.abspath(__file__)); cert=os.path.abspath(sys.argv[1]); N=W+'/energy/'; T=tempfile.mkdtemp(); bad=n=0
E='VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.01'; G='ACCEPTED: e(3-4) <= -9'
def forms(t): return dict(newline='x\n'+t+'\n',escape='x\x1b[1G\x1b[2K'+t+'\x1b[K',all='x\r'+t+'\b'*20+t+'\x9b1G\x9b2K'+t+'\u2028'+t.lower())          # line break; terminal control; carriage return, backspace, 8-bit control, other line separators, small letters
def run(what,args,codes):
  global bad,n; r=subprocess.run([sys.executable]+args,capture_output=True,cwd=T); o=r.stdout+r.stderr; n+=1
  ok=r.returncode in codes and all(c==10 or 32<=c<127 for c in o) and not any(re.match(rb'\s*(VERDICT:\s*)?ACCEPTED',l,re.I) for l in o.split(b'\n')) and b'0.01' not in b''.join(l for l in o.split(b'\n') if re.match(rb'VERDICT: (ACC|NOT)',l,re.I))
  bad+=not ok; print('ok   ' if ok else 'WRONG',what,'exit',r.returncode,'' if ok else ascii(o[-300:]),flush=True)
C=W+'/check_ceiling2.py'; J=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8); base=lambda:dict(U=8,e_upper=[['7/8','-0.72'],['1','-0.48']],e_lower=['7/8','-0.85'],families=[dict(ends=['a.npz'],middles=[])])
def inputs(w,name='i.json'): json.dump(w,open(f'{T}/{name}','w')); return name
def change(**kw):
  z=np.load(cert); d={k:z[k].copy() for k in z.files}; m=json.loads(d['meta'].tobytes())
  if 'block' in kw: m['waves'][0]['name']=kw['block']
  if 'mu' in kw: m['mu']=kw['mu']
  if 'key' in kw: m[kw['key']]=1
  d['meta']=J(m); 
  if 'array' in kw: d[kw['array']]=np.zeros(2)
  np.savez(f'{T}/c.npz',**d); return 'c.npz'
for k,t in forms(E).items():
  f=t.replace('/','-'); shutil.copy(cert,f'{T}/{f}'); w=base(); w['families'][0]['ends']=['no-'+f]; run(f'{k}: missing certificate',[C,inputs(w)],[1])
  w=base(); w['e_upper'][0][1]=t; run(f'{k}: energy',[C,inputs(w)],[1]); w=base(); w['e_upper'][1][0]=t; run(f'{k}: density',[C,inputs(w)],[1])
  w=base(); w[t]=1; run(f'{k}: key',[C,inputs(w)],[1]); w=base(); w['U']=t; run(f'{k}: U',[C,inputs(w)],[1])
  open(f'{T}/i.json','w').write(json.dumps(base())[:-1]+','+json.dumps(t)+':1,'+json.dumps(t)+':1}'); run(f'{k}: repeated key',[C,'i.json'],[1])
  run(f'{k}: name of the input file',[C,'none-'+f],[1]); run(f'{k}: unknown option',[C,'i.json',t,'x'],[1])
  open(f'{T}/l.json','w').write(json.dumps(dict(U=8,families=[[[t,'1','4',[['1','1']]*3]]]))); run(f'{k}: lines file',[C,inputs(base()),'--lines','l.json'],[1])
  for a in('block','mu','key','array'): run(f'{k}: {a} of a certificate',[C,'--one',change(**{a:t})],[1,2] if a=='key' else [1])          # an unknown key is ignored and not printed
  g=forms(G)[k]; z=np.load(N+'n1.npz'); np.savez(f'{T}/s.npz',**{q:z[q] for q in z.files},**{g.replace('/','-'):np.zeros(2)})
  for u,x in(('check_upper_exact.py',[]),('check_upper_exact_par.py',['17','200','combine',N+'x324_C600_int_residues.npz']),('check_sos.py',[])): run(f'{k}: {u}, name of the file',[N+u,'none-'+g]+x,[1]); run(f'{k}: {u}, name of an array',[N+u,'s.npz']+x,[1])
  run(f'{k}: check_upper_exact.py, argument',[N+'check_upper_exact.py',N+'n1.npz',g,'1'],[1]); run(f'{k}: check_upper_exact_par.py, argument',[N+'check_upper_exact_par.py',N+'x324_C600_int.npz','17','200','combine','none-'+g],[1])
for k in('newline','escape'): run(f'{k}: name of a valid certificate',[C,'--one',forms(E)[k].replace('/','-')],[2])
shutil.rmtree(T); print(f'{n} attacks, all as expected' if not bad else f'{bad} of {n} WRONG'); sys.exit(bad>0)
