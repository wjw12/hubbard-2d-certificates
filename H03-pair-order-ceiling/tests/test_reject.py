#!/usr/bin/env python3
"""Damaged and forged certificates.  usage: test_reject.py end1.npz end2.npz middle.npz   (small ones; interval [mu_1,mu_2])
Every damaged file must be rejected.  Files with a changed but well-formed matrix or multiplier are legal: they must give a lower (weaker) constant."""
import sys,json,copy,os,tempfile,numpy as np
from fractions import Fraction as F
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import check_ceiling as cc
f=sys.argv[1:4]; tmp=tempfile.mkdtemp(); J=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8)
def load(n): z=np.load(n); return {k:(json.loads(z[k].tobytes()) if k in('meta','ops','lam') else z[k].copy()) for k in z.files}
def run(d,ends=None,raw=None):
  p=f'{tmp}/x.npz'; o={k:(J(v) if k in('meta','ops','lam') else v) for k,v in d.items()}; o.update(raw or {}); np.savez(p,**o)
  try: return cc.certificate(p,8,ends)
  except SystemExit: return None
  except Exception as e: print('REJECTED by',type(e).__name__,str(e)[:80]); return None
bad=0
def expect(name,ok):
  global bad; bad+=not ok; print(('ok   ' if ok else 'WRONG'),name,flush=True)
D=load(f[0]); c1=cc.certificate(f[0],8); c2=cc.certificate(f[1],8)
def case(name,change,ends=None,base=None,raw=None): d=copy.deepcopy(base or D); change(d); expect('rejects: '+name,run(d,ends,raw) is None)
s0=D['meta']['blocks'][0]['sector']; op=lambda d:d['ops'][s0][0][0]
case('coefficient 1.5',lambda d:op(d).__setitem__(0,1.5))
case('coefficient 2^40',lambda d:op(d).__setitem__(0,2**40))
case('coordinate 0.5',lambda d:op(d)[1][0].__setitem__(2,.5))
case('coordinate 40',lambda d:op(d)[1][0].__setitem__(2,40))
case('spin 2',lambda d:op(d)[1][0].__setitem__(1,2))
case('boolean operator type',lambda d:op(d)[1][0].__setitem__(0,True))
case('creation operator after an annihilation operator',lambda d:op(d).__setitem__(1,[[1,0,0,0],[0,0,1,0],[1,1,2,0]]))
case('operator without definite charge',lambda d:d['ops'][s0][0].append([1,[[0,0,0,0]]]) if len(op(d)[1])==1 and op(d)[1][0][0]==1 else d['ops'][s0][0].append([1,[[1,0,0,0]]]))
case('multiplier 2^50',lambda d:d['lam'][0].__setitem__(1,2**50))
case('multiplier 0.25',lambda d:d['lam'][0].__setitem__(1,.25))
case('odd multiplier',lambda d:d['lam'][0].__setitem__(0,[[1,0,0,0]]))
case('multiplier on a monomial with a repeated orbital',lambda d:d['lam'][0].__setitem__(0,[[1,0,0,0],[1,0,0,0]]))
case('sign list that is not a character',lambda d:d['meta']['blocks'][0]['H'][1].__setitem__(1,-d['meta']['blocks'][0]['H'][1][1]))
case('group not closed',lambda d:d['meta']['blocks'][0]['H'].pop())
case('repeated group element',lambda d:d['meta']['blocks'][0]['H'].append(d['meta']['blocks'][0]['H'][0]))
case('repeated operator in a block',lambda d:d['meta']['blocks'][0]['ops'].__setitem__(1,d['meta']['blocks'][0]['ops'][0]))
case('negative operator index',lambda d:d['meta']['blocks'][0]['ops'].__setitem__(1,-1))
case('unknown kind of block',lambda d:d['meta']['blocks'][0].__setitem__('kind',2))
def mix(d): a=[b for b in d['meta']['blocks'] if b['sector']!=s0][0]['sector']; d['ops'][s0].append(d['ops'][a][-1]); d['meta']['blocks'][0]['ops'][0]=len(d['ops'][s0])-1
case('even and odd operators in one block',mix)
case('U = 7',lambda d:d['meta'].__setitem__('U',7))
case('mu = nan',lambda d:d['meta'].__setitem__('mu','nan'))
case('lambda negative',lambda d:d['meta'].__setitem__('lam','-1'))
case('matrix of floating-point numbers',lambda d:d.__setitem__('R0',d['R0']*1.5))
case('matrix of 64-bit integers',lambda d:d.__setitem__('R0',d['R0'].astype(np.int64)*2**20))
case('matrix of wrong shape',lambda d:d.__setitem__('R0',d['R0'][:,:-1]))
case('missing matrix',lambda d:d.pop('R0'))
case('additional array',lambda d:d.__setitem__('R999',d['R0']))
def big(d): d['R0'][:]=2**31-1; [t.__setitem__(0,1000) for p in d['ops'][s0] for t in p]; d['lam']=[]
case('entries that would overflow 64-bit sums',big)
M=load(f[2]); ch=[t for t in D['lam'] if sum(1-2*o[0] for o in t[0])][0]
case('charged multiplier in a middle certificate',lambda d:d['lam'].append(copy.deepcopy(ch)),(c1,c2),M)
K=[b for b in D['meta']['blocks'] if b['kind']==1]
if K:
  def kb(d): i=D['meta']['blocks'].index(K[0]); q=len(d['meta']['blocks']); n=len(d['ops'].setdefault('new',[])); d['ops']['new']=[D['ops'][K[0]['sector']][k] for k in K[0]['ops']]; d['meta']['blocks'].append(dict(K[0],sector='new',ops=list(range(len(K[0]['ops']))))); d[f'R{q}']=D[f'R{i}']
  case('ground-state block in a middle certificate',kb,(c1,c2),M)
# legal but wrong numbers
def weaker(name,change):
  d=copy.deepcopy(D); change(d); c=run(d); expect(f'weaker:  {name}: {float(c["c"]):.6f} < {float(c1["c"]):.6f}',c is not None and c['c']<c1['c'])
weaker('one matrix scaled by 0.9',lambda d:d.__setitem__('R0',(d['R0']*.9).astype(np.int32)))
weaker('one entry changed by 2^-6',lambda d:d['R0'].__setitem__((0,0),d['R0'][0,0]+2**24))
weaker('one multiplier with the wrong sign',lambda d:max(d['lam'],key=lambda t:abs(t[1])).__setitem__(1,-max(d['lam'],key=lambda t:abs(t[1]))[1]))
weaker('blocks removed',lambda d:(d['meta']['blocks'].pop(),d.pop(f"R{len(d['meta']['blocks'])}")))
d=copy.deepcopy(D); d['meta']['mu']=str(F(d['meta']['mu'])+F(1,10)); c=run(d); expect(f'weaker:  certificate used at another mu: {float(c["c"]):.6f} < {float(c1["c"]):.6f}',c['c']<c1['c'])
# window and list of lines
m=cc.certificate(f[2],8,(c1,c2)); fam=[[(c1['mu'],c2['mu'],c1['lam'],[(x['c'],x['nu']) for x in(c1,m,c2)])]]; eup=[(F(7,8),F('-0.685484795')),(F(1),F('-0.461356589')),(F(1,2),F('-0.962545650'))]
try: cc.ceiling(fam,eup,F('-0.85250429'),8,verbose=False); expect('rejects: window not covered',False)
except SystemExit: expect('rejects: window not covered',True)
import shutil; shutil.rmtree(tmp); print('PASS' if not bad else f'FAIL {bad}'); sys.exit(bad>0)
