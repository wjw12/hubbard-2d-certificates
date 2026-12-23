#!/usr/bin/env python3
"""Forged and damaged certificates.   usage: test_reject.py [other_directory_with_checkers]
Malformed files (first group of each checker) must be rejected.  Well-formed files with altered content (second group) describe another
trial state or another operator identity; they must be rejected or give a weaker bound than the undamaged file.
Stored residues (last group): a damaged file must be rejected, and no stored residue may lead to the verdict of a certified bound."""
import sys,json,subprocess,os,tempfile,copy,shutil,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); D=tempfile.mkdtemp(dir=H); rng=np.random.default_rng(1); CK=sys.argv[1] if len(sys.argv)>1 else None; bad=[]
def run(prog,*a):
  p=f'{CK}/{os.path.basename(prog)}' if CK else f'{H}/{prog}'; r=subprocess.run([sys.executable,p,*a],capture_output=True,text=True); o=[l for l in r.stdout.strip().split('\n') if l]
  if r.returncode==0 and o and o[-1].startswith('{'): return json.loads(o[-1]),''
  return None,(o[-1] if o else r.stderr.strip().split('\n')[-1])
J=lambda a:json.loads(bytes(a).decode()); B=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8)
def report(name,r,o,key,ref,strict,better):
  if r is None: print(f'  {name}: {o[:120]}'); return
  ok=not strict and not better(r[key],ref); print(f'  {name}: bound {r[key]}'+('' if ok else '   *** NOT REJECTED ***'))
  if not ok: bad.append(name)
cases_n={'malformed':0,'altered':0}
def table(prog,ref,key,better,write,cases,strict,*args):
  cases_n['malformed' if strict else 'altered']+=len(cases)
  for name,f in cases:
    p=write(f); r,o=run(prog,p,*args); report(name,r,o,key,ref,strict,better)
# ------------------------------------------------------------------ sums of squares
src=f'{H}/lower/sos_small_cert.npz'; z0=dict(np.load(src)); ref=run('lower/check_sos.py',src)[0]['e_lower_float']; print('check_sos.py, undamaged bound',ref)
def npz(z0):
  def w(f):
    z={k:v.copy() for k,v in z0.items()}; z=f(z) or z; np.savez(f'{D}/t.npz',**z); return f'{D}/t.npz'
  return w
def js(k,f):                                                           # edit one of the JSON parts
  def g(z): o=J(z[k]); o=f(o) or o; z[k]=B(o)
  return g
def setR(f): return lambda z:z.update(R0=f(z['R0']))
def square_root():                                                    # c with c^2 = -7 mod 2^64
  c=1
  for k in range(3,66):
    if (c*c+7)%(1<<k): c+=1<<(k-2)
  c%=1<<64; return min((x-(1<<64) if x>=1<<63 else x for x in(c,(1<<64)-c,(c+(1<<63))%(1<<64),((1<<64)-c+(1<<63))%(1<<64))),key=abs)
def wrap(z):
  z.clear(); bl=[dict(sector='n',irrep='A1',H=[[0,1]],ops=[0]) for _ in range(3)]
  z.update(meta=B(dict(U=8,n='7/8',blocks=bl,table=16)),ops=B(dict(n=[[[square_root(),[[0,0,0,0],[1,0,0,0]]]]])),lam=B([]),**{f'R{i}':np.array([[2**31-1]],np.int32) for i in range(3)})
def halves(z): z.clear(); z.update(meta=B(dict(U=8,n='7/8',blocks=[],table=16)),ops=B({}),lam=B([[[[0,0,0,.5],[0,1,0,.5],[1,0,1,.5],[1,1,0,.5]],1<<20]]))
def full(z):                                                           # one operator with 1800 terms and a table of 2^10 entries
  M=[[1,[[0,0,x,y],[0,1,a,b],[1,0,0,0]]] for x in range(-3,4) for y in range(-3,4) for a in range(-3,4) for b in range(-3,3)][:1800]
  z.clear(); z.update(meta=B(dict(U=8,n='7/8',blocks=[dict(sector='n',irrep='A1',H=[[0,1]],ops=[0])],table=10)),ops=B(dict(n=[M])),lam=B([]),R0=np.array([[1]],np.int32))
op=lambda f:js('ops',lambda o:f(o[max(o,key=lambda k:len(o[k]))][5][0]))              # f acts on one term [coefficient, monomial]
H8=lambda m:next(b for b in m['blocks'] if len(b['H'])==8)
strict=[('operator coefficient c with c^2 = -7 mod 2^64',wrap),('coordinates 1/2 in a commutator',halves),('1800 terms and a table of 2^10 entries',full),
 ('operator coefficient 2^40',op(lambda t:t.__setitem__(0,2**40))),('operator coefficient 1.0',op(lambda t:t.__setitem__(0,1.0))),('operator coefficient true',op(lambda t:t.__setitem__(0,True))),
 ('coordinate 0.5',op(lambda t:t[1][0].__setitem__(2,.5))),('coordinate 32',op(lambda t:t[1][0].__setitem__(2,32))),('coordinate NaN',op(lambda t:t[1][0].__setitem__(3,float('nan')))),
 ('spin label 2',op(lambda t:t[1][0].__setitem__(1,2))),('annihilation before creation',js('ops',lambda o:next(p[0][1] for l in o.values() for p in l if len(p[0][1])==3).reverse())),('operator with a term of another charge',js('ops',lambda o:o[max(o,key=lambda k:len(o[k]))][5].append([1,[]]))),
 ('character 1.0',js('meta',lambda m:H8(m)['H'][3].__setitem__(1,1.0))),('character 3',js('meta',lambda m:H8(m)['H'][0].__setitem__(1,3))),('one character value changed',js('meta',lambda m:H8(m)['H'][3].__setitem__(1,-H8(m)['H'][3][1]))),
 ('five of eight group elements',js('meta',lambda m:H8(m).__setitem__('H',H8(m)['H'][:5]))),('repeated group element',js('meta',lambda m:H8(m)['H'].append(H8(m)['H'][0]))),('group element 8',js('meta',lambda m:H8(m)['H'][1].__setitem__(0,8))),
 ('operator index -1',js('meta',lambda m:m['blocks'][0]['ops'].__setitem__(0,-1))),('repeated operator index',js('meta',lambda m:m['blocks'][0]['ops'].__setitem__(0,m['blocks'][0]['ops'][1]))),
 ('U = 8.0',js('meta',lambda m:m.update(U=8.0))),('density 0.875',js('meta',lambda m:m.update(n=.875))),('density "nan"',js('meta',lambda m:m.update(n='nan'))),('table size 2^60',js('meta',lambda m:m.update(table=60))),
 ('multiplier 2^62',js('lam',lambda l:l[0].__setitem__(1,2**62))),('multiplier 0.5',js('lam',lambda l:l[0].__setitem__(1,.5))),('multiplier infinite',js('lam',lambda l:l[0].__setitem__(1,float('inf')))),
 ('R in floating point',setR(lambda R:R.astype(float))),('R with NaN',setR(lambda R:R*float('nan'))),('R in 64-bit integers',setR(lambda R:R.astype(np.int64)<<20)),('R with one column too many',setR(lambda R:np.hstack([R,R[:,:1]]))),('R with three indices',setR(lambda R:R[None])),
 ('R missing',lambda z:{k:v for k,v in z.items() if k!='R0'}),('additional array',lambda z:z.update(R999=z['R0']))]
soft=[('all R times 0.99',lambda z:z.update({k:np.rint(v*.99).astype(np.int32) for k,v in z.items() if k[0]=='R'})),
 ('sign of the largest entry of one R changed',setR(lambda R:np.where(abs(R)==abs(R).max(),-R,R).astype(np.int32))),('all entries of R near the 32-bit limit',setR(lambda R:np.where(R<0,-2**31+1,2**31-1).astype(np.int32))),
 ('multipliers with the opposite sign',js('lam',lambda l:[[m,-v] for m,v in l])),('multiplier 2^44',js('lam',lambda l:l[0].__setitem__(1,2**44))),
 ('another character for one block',js('meta',lambda m:max((b for b in m['blocks'] if len(b['H'])==8 and any(c<0 for g,c in b['H'])),key=lambda b:len(b['ops'])).update(H=[[g,1] for g in range(8)]))),
 ('sign in one operator changed',op(lambda t:t.__setitem__(0,-t[0]))),('coefficient 1024 in one operator',op(lambda t:t.__setitem__(0,1024)))]
for c,s in((strict,1),(soft,0)): table('lower/check_sos.py',ref,'e_lower_float',lambda a,b:a>b,npz(z0),c,s)
# ------------------------------------------------------------------ cluster
c0=json.load(open(f'{H}/lower/c23.json')); ref=run('lower/check_lower.py',f'{H}/lower/c23.json')[0]['e_lower_float']; print('check_lower.py, undamaged bound',ref)
def cj(f): c=copy.deepcopy(c0); f(c); json.dump(c,open(f'{D}/c.json','w')); return f'{D}/c.json'
S=lambda *k:(lambda v:(lambda c:(c[k[0]] if len(k)==1 else c[k[0]] if len(k)==2 else c[k[0]][k[1]]).__setitem__(k[-1],v)) if len(k)>1 else (lambda c:c.__setitem__(k[0],v)))
strict=[('bond weight one unit too large',S('w',0,2)(c0['w'][0][2]+1)),('bond weight as floating-point number',S('w',0,2)(float(c0['w'][0][2]))),('bond weight 2^62',S('w',0,2)(2**62)),('bond listed twice',lambda c:c['w'].__setitem__(1,c['w'][0])),('bond label 0.0',S('w',0,0)(0.0)),
 ('interaction weights do not sum to 1',S('u',0)(c0['u'][0]-9)),('density weights do not cancel',S('v',0,2)(c0['v'][0][2]+1)),('one mu missing',lambda c:c['mu'].pop()),('mu NaN',S('mu',0)(float('nan'))),
 ('constant 2^63',S('Lam')(2**63)),('constant above the lowest eigenvalue',lambda c:c.update(json.load(open(f'{H}/lower/bad23.json')))),('constant infinite',S('Lam')(float('inf'))),('delta NaN',S('delta')(float('nan'))),('delta negative',S('delta')(-1.0)),
 ('Lx = 2.0',S('Lx')(2.0)),('Ly = -3',S('Ly')(-3)),('denominator 1',S('denominator')(1)),('U = "8"',S('U')('8')),('density 0/1',S('n')('0/1')),('rounding exponent 60',S('s')(60)),('unknown entry',S('x')(1))]
soft=[('mu one unit larger on one site',S('mu',0)(c0['mu'][0]+1)),('constant lower',S('Lam')(c0['Lam']-1000))]
table('lower/check_lower.py',ref,'e_lower_float',lambda a,b:a>b,cj,strict,1); table('lower/check_lower.py',ref,'e_lower_float',lambda a,b:a>b+1/8/2**20*2,cj,soft,0)
# ------------------------------------------------------------------ matrix product states
src=f'{H}/upper/m42.npz'; z0=dict(np.load(src))
for prog,args in(('upper/check_upper.py',()),('upper/check_upper_seam.py',('9','100'))):
  if CK and not os.path.exists(f'{CK}/{os.path.basename(prog)}'): continue
  if prog.endswith('seam.py'): src=f'{H}/upper/m23.npz'; z0=dict(np.load(src))
  ref=run(prog,src,*args)[0]['e_upper_float']; print(os.path.basename(prog)+', undamaged bound',ref); A=np.array; Lx,Ly,N=(int(z0[k]) for k in('Lx','Ly','N'))
  def site0(z): r=z['rec']; s=np.concatenate([[0],np.cumsum(r[:,7].astype(int)*r[:,8])]); m=np.repeat(r[:,0]==3,np.diff(s)); e=z['body']==-128; z['big']=np.where(m[e],0,z['big']).astype(np.int32); z['body']=np.where(m&~e,0,z['body']).astype(np.int8)
  def rec(i,j,v): return lambda z:z['rec'].__setitem__((i,j),v)
  def dup(z): z['rec']=np.vstack([z['rec'],z['rec'][-1:]]); a,b=map(int,z['rec'][-1,7:]); t=z['body'][-a*b:]; z['body']=np.append(z['body'],t); e=int((t==-128).sum()); z['big']=np.append(z['big'],z['big'][len(z['big'])-e:]); z['exps']=np.append(z['exps'],z['exps'][-b:])
  strict=[('all entries zero',lambda z:z.update(body=np.where(z['body']==-128,-128,0).astype(np.int8),big=0*z['big'])),('all matrices of one site zero',site0),('electron number two larger',lambda z:z.update(N=A(N+2))),('electron number as floating-point number',lambda z:z.update(N=A(N+.5))),('electron number zero',lambda z:z.update(N=A(0))),('Lx not an integer',lambda z:z.update(Lx=A(Lx+.5))),('Lx and Ly negative',lambda z:z.update(Lx=A(-Lx),Ly=A(-Ly))),
   ('Lx as a list',lambda z:z.update(Lx=A([Lx]))),('one more column of sites',lambda z:z.update(Lx=A(Lx+1))),('entries NaN',lambda z:z.update(body=z['body']*float('nan'))),('escape list NaN',lambda z:z.update(big=np.full(len(z['big']),np.nan))),('escape list too long',lambda z:z.update(big=np.append(z['big'],z['big'][:1]))),
   ('exponents 127',lambda z:z.update(exps=np.full_like(z['exps'],127))),('exponents in floating point',lambda z:z.update(exps=z['exps']+.5)),('site label -1',rec(0,0,-1)),('charge label changed',rec(len(z0['rec'])//2,5,z0['rec'][len(z0['rec'])//2,5]+1)),('block size negative',rec(3,7,-1)),('repeated block',dup),
   ('data truncated',lambda z:z.update(body=z['body'][:-3])),('additional data',lambda z:z.update(body=np.append(z['body'],z['body'][:4]))),('array missing',lambda z:{k:v for k,v in z.items() if k!='exps'})]
  def flip(z): i=rng.integers(len(z['body']),size=20); v=z['body'][i]; z['body'][i]=np.where(v==-128,v,-v)
  def order(z):
    r=z['rec']; s=(r[:,7].astype(int)*r[:,8]); p=np.concatenate([[0],np.cumsum(s)]); q=np.concatenate([[0],np.cumsum(r[:,8].astype(int))]); o=rng.permutation(len(r)); e=z['body']==-128; c=np.concatenate([[0],np.cumsum(e)])
    z.update(rec=r[o],body=np.concatenate([z['body'][p[i]:p[i+1]] for i in o]),exps=np.concatenate([z['exps'][q[i]:q[i+1]] for i in o]),big=np.concatenate([z['big'][c[p[i]]:c[p[i+1]]] for i in o]))
  soft=[('20 entries with the opposite sign',flip),('blocks listed in another order (same state)',order),('one entry 2^31-1',lambda z:z['big'].__setitem__(0,2**31-1))]
  table(prog,ref,'e_upper_float',lambda a,b:a<b,npz(z0),strict,1,*args); table(prog,ref,'e_upper_float',lambda a,b:a<b-1e-8,npz(z0),soft,0,*args)
# ------------------------------------------------------------------ integer matrix product state
src=f'{H}/upper/m42_int.npz'
if not CK or os.path.exists(f'{CK}/check_upper_exact.py'):
  z0=dict(np.load(src)); ref=run('upper/check_upper_exact.py',src)[0]['e_upper_float']; print('check_upper_exact.py, undamaged bound',ref); A=np.array; Lx,Ly,N=(int(z0[k]) for k in('Lx','Ly','N')); c=len(z0['rec'])//2
  def rec(i,j,v): return lambda z:z['rec'].__setitem__((i,j),v)
  def last(z): a,b=map(int,z['rec'][-1,7:]); z.update(rec=np.vstack([z['rec'],z['rec'][-1:]]),body=np.append(z['body'],z['body'][-a*b:]))
  def site0(z): r=z['rec']; z['body']=np.where(np.repeat(r[:,0]==3,r[:,7].astype(int)*r[:,8]),0,z['body']).astype(np.int16)
  strict=[('all entries zero',lambda z:z.update(body=0*z['body'])),('all matrices of one site zero',site0),('entries in floating point',lambda z:z.update(body=z['body'].astype(float))),('entries NaN',lambda z:z.update(body=z['body']*float('nan'))),
   ('entries in 64-bit integers',lambda z:z.update(body=z['body'].astype(np.int64)<<40)),('electron number two larger',lambda z:z.update(N=A(N+2))),('electron number two smaller',lambda z:z.update(N=A(N-2))),('electron number zero',lambda z:z.update(N=A(0))),
   ('electron number as floating-point number',lambda z:z.update(N=A(float(N)))),('Lx and Ly negative',lambda z:z.update(Lx=A(-Lx),Ly=A(-Ly))),('one more column of sites',lambda z:z.update(Lx=A(Lx+1))),('one column of sites less',lambda z:z.update(Lx=A(Lx-1))),
   ('site label -1',rec(0,0,-1)),('charge label changed',rec(c,5,z0['rec'][c,5]+1)),('spin label changed',rec(c,6,z0['rec'][c,6]+2)),('block size negative',rec(c,7,-1)),('repeated block',last),('data truncated',lambda z:z.update(body=z['body'][:-3])),
   ('additional data',lambda z:z.update(body=np.append(z['body'],z['body'][:4]))),('array missing',lambda z:{k:v for k,v in z.items() if k!='rec'}),('additional array',lambda z:z.update(exps=z['body']))]
  def flip(z): i=rng.integers(len(z['body']),size=20); z['body'][i]=-z['body'][i]
  soft=[('20 entries with the opposite sign',flip),('all entries doubled (same state)',lambda z:z.update(body=2*z['body'])),('one entry 32767',lambda z:z['body'].__setitem__(5,32767))]
  table('upper/check_upper_exact.py',ref,'e_upper_float',lambda a,b:a<b,npz(z0),strict,1); table('upper/check_upper_exact.py',ref,'e_upper_float',lambda a,b:a<b-1e-8,npz(z0),soft,0)
# ------------------------------------------------------------------ stored residues of check_upper_exact_par.py
par=f'{CK or H+"/upper"}/check_upper_exact_par.py'
if os.path.exists(par):
  st=f'{H}/upper/m23_int.npz'; T=f'{D}/r.npz'; A=np.array; n=0
  def prog(*a,opt=()): r=subprocess.run([sys.executable,*opt,par,*map(str,a)],capture_output=True,text=True); return r.returncode,r.stdout
  def expect(name,code,got):                                             # exit code 0 and the word ACCEPTED belong together; so do 1 and REJECTED; 3 has neither and is not valid
    global n
    c,o=got; n+=1; l=[x for x in o.strip().split('\n') if x]; ok=c==code and ('ACCEPTED' in o)==('"valid": true' in o)==(c==0) and ('REJECTED' in o)==(c==1) and (c!=3 or 'STORED RESIDUES' in o and '"valid": false' in o)
    print(f'  {name}: exit code {c}, '+(l[-1][:120] if c==1 and l else next((x[:170] for x in l if 'STORED RESIDUES' in x or 'ACCEPTED' in x),''))+('' if ok else '   *** WRONG VERDICT ***'))
    if not ok: bad.append(name)
  c,o=prog(st,9,100,'all',2,T); e=json.loads(o.strip().split('\n')[-1])['e_upper']; one=run('upper/check_upper_exact.py',st,'9','100')[0]['e_upper']; print('check_upper_exact_par.py, undamaged bound',e)
  if e!=one: bad.append('several processes and one process differ')
  z0=dict(np.load(T)); ps=[int(p) for p in z0['primes']]; M=1
  for p in ps: M*=p
  expect('all primes computed in this run',0,(c,o)); expect('the same, the residue file exists already',1,prog(st,9,100,'all',2,T)); expect('undamaged file, combined',3,prog(st,9,100,'combine',T))
  expect('undamaged file, two random primes recomputed',3,prog(st,9,100,'verify',T,1,'random:2')); expect('undamaged file, all primes recomputed',3,prog(st,9,100,'verify',T,2,','.join(map(str,ps))))
  def shift(k,v,rows=(0,)):                                             # add v(p) to residue k for the primes number rows
    def g(z):
      for i in rows: z['residues'][i,k]=(int(z['residues'][i,k])+v(ps[i]))%ps[i]
    return g
  def scale(rows,k=slice(None),c=2): return lambda z:z['residues'].__setitem__((rows,k),z['residues'][rows,k].astype(np.int64)*c%z['primes'][rows][:,None] if k==slice(None) else z['residues'][rows,k].astype(np.int64)*c%z['primes'][rows])
  def tg(f):
    def g(z): t=J(z['tag']); f(t); z['tag']=B(t)
    return g
  W=npz(z0); q=ps[-1]; every=range(len(ps)); x=np.load(st); body=x['body'].copy(); body[0]+=1; np.savez(f'{D}/s.npz',**{**dict(x),'body':body})
  strict=[('energy residue of one prime wrong by 1',shift(1,lambda p:1)),('energy residue of the last prime wrong by 1',shift(1,lambda p:1,[-1])),('energy residue changed so that h becomes h - P/p',shift(1,lambda p:-(M//p),[-1])),('energy residue of two primes doubled',scale([0,1],1)),
   ('norm residue of one prime wrong by 1',shift(0,lambda p:1)),('norm residue changed so that nu becomes nu + P/p',shift(0,lambda p:M//p,[-1])),('first two-site residue of one prime wrong by 1',shift(2,lambda p:1)),('last two-site residue of one prime wrong by 1',shift(-1,lambda p:1)),('a two-site residue wrong for every prime by the same integer',shift(2,lambda p:1,every)),
   ('all residues of one prime doubled',scale([0])),('all residues of two primes doubled',scale([0,-1])),('all residues of one prime zero',scale([0],c=0)),
   ('one prime missing',lambda z:z.update(primes=z['primes'][1:],residues=z['residues'][1:])),('one prime missing in the list only',lambda z:z.update(primes=z['primes'][1:])),('one prime twice',lambda z:z.update(primes=np.append(z['primes'],q).astype(np.int32),residues=np.vstack([z['residues'],z['residues'][-1:]]))),
   ('residues of two primes exchanged',lambda z:z.update(residues=z['residues'][[1,0,*every[2:]]])),('another prime in the list',lambda z:z['primes'].__setitem__(0,4190011)),('one integer less',lambda z:z.update(residues=z['residues'][:,:-1])),
   ('residue plus p',lambda z:z['residues'].__setitem__((0,5),z['residues'][0,5]+ps[0])),('residue negative',lambda z:z['residues'].__setitem__((0,5),z['residues'][0,5]-ps[0])),('residues in floating point',lambda z:z.update(residues=z['residues'].astype(float))),('residues NaN',lambda z:z.update(residues=z['residues']*float('nan'))),
   ('tag of another angle',tg(lambda t:t.update(rotation=[8,100]))),('tag with the angle 9.0/100',tg(lambda t:t.update(rotation=[9.0,100]))),('tag of another state',tg(lambda t:t.update(state_sha256='0'*64))),('no state in the tag',tg(lambda t:t.pop('state_sha256'))),('no angle in the tag',tg(lambda t:t.pop('rotation'))),
   ('another version of the arithmetic',tg(lambda t:t.update(arithmetic=t['arithmetic'].replace('version 1','version 0')))),('no version in the tag',tg(lambda t:t.pop('arithmetic'))),('tag is not JSON',lambda z:z.update(tag=z['tag'][3:])),('no tag',lambda z:{k:v for k,v in z.items() if k!='tag'}),('additional array',lambda z:z.update(extra=z['primes']))]
  for name,g in strict: expect(name,1,prog(st,9,100,'combine',W(g)))
  expect('another angle on the command line',1,prog(st,9,101,'combine',T)); expect('residues of another state',1,prog(f'{D}/s.npz',9,100,'combine',T)); expect('prime not in the list',1,prog(st,9,100,'verify',T,1,'4190011')); expect('no prime recomputed',1,prog(st,9,100,'verify',T,1,'random:0'))
  for a in(('all',1),('combine',T),('verify',T,1,'random:1')): expect(f'python -O, {a[0]}',1,prog(st,9,100,*a,opt=('-O',)))
  forged=W(scale(list(every),1)); expect('energy residue doubled for every prime, combined',3,prog(st,9,100,'combine',forged)); expect('the same, one random prime recomputed',1,prog(st,9,100,'verify',forged,1,'random:1'))
  forged=W(lambda z:z['residues'].__setitem__((slice(None),1),(z['residues'][:,1].astype(np.int64)-z['residues'][:,0])%z['primes'])); expect('h - nu instead of h for every prime, combined',3,prog(st,9,100,'combine',forged)); expect('the same, one random prime recomputed',1,prog(st,9,100,'verify',forged,1,'random:1'))
  z0=dict(np.load(f'{H}/upper/x324_C600_int_residues.npz')); st=f'{H}/upper/x324_C600_int.npz'; ps=[int(p) for p in z0['primes']]; W=npz(z0)
  expect('32x4 state, energy residue doubled for every prime, combined',3,prog(st,17,200,'combine',W(scale(list(range(len(ps))),1)))); expect('32x4 state, energy residue of one prime wrong by 1',1,prog(st,17,200,'combine',W(shift(1,lambda p:1)))); expect('32x4 state, one prime missing',1,prog(st,17,200,'combine',W(strict[12][1])))
  cases_n['stored residues']=n
shutil.rmtree(D); print('cases:',cases_n); print('FAILED: '+'; '.join(bad) if bad else 'every malformed file was rejected; every altered file was rejected or gave a weaker bound; stored residues never gave a certified bound'); sys.exit(bool(bad))
