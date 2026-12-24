#!/usr/bin/env python3
"""Altered certificates with plane-wave blocks.  usage: test_waves.py certificate.npz
Damaged files must be rejected.  Well-formed changes are legal and must give a lower constant (they are still valid proofs of that lower constant)."""
import sys,json,copy,os,tempfile,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import check_ceiling2 as cc
f=sys.argv[1]; tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(f))); J=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8); bad=0
z=np.load(f); D={k:(json.loads(z[k].tobytes()) if k in('meta','ops','lam') else z[k].copy()) for k in z.files}
def run(d):
  p=f'{tmp}/x.npz'; np.savez(p,**{k:(J(v) if k in('meta','ops','lam') else v) for k,v in d.items()})
  try: return cc.certificate(p,8)
  except SystemExit: return None
  except Exception as e: print('REJECTED by',type(e).__name__,cc.clean(e)[:100]); return None
def expect(name,ok):
  global bad; bad+=not ok; print(('ok   ' if ok else 'WRONG'),name,flush=True)
def case(name,change): d=copy.deepcopy(D); change(d); expect('rejects: '+name,run(d) is None)
def weaker(name,change):
  d=copy.deepcopy(D); change(d); c=run(d); expect(f'weaker:  {name}: '+(f'{float(c["c"]):.6f} < {float(c1["c"]):.6f}' if c else 'rejected'),c is not None and c['c']<c1['c'])
c1=cc.certificate(f,8); W=D['meta']['waves']; h=next(i for i,b in enumerate(W) if b['name']=='h'); s=next(i for i,b in enumerate(W) if b['centred']); one=1<<D['meta']['bits']
# rules of the symmetrised state
o=cc.orb; k0,s0=cc.can([],[o(0,0,0),o(1,1,0)]); expect('pair moment c_0u c_xd is not zero by symmetry',s0!=0); k1,s1=cc.can([],[o(1,0,0),o(0,1,0)]); expect('spin exchange changes its sign',k1==k0 and s1==-s0); k2,s2=cc.can([],[o(0,0,0),o(1,0,1)]); expect('quarter turn changes its sign',k2==k0 and s2==-s0); k3,s3=cc.can([],[o(0,0,0),o(1,0,0)]); expect('on-site pair moment vanishes (d-wave)',s3==0); k4,s4=cc.can([o(0,0,0)],[o(0,0,1)]); k5,s5=cc.can([o(1,0,0)],[o(1,1,0)]); expect('hopping has no sign',k4==k5 and s4==s5!=0)
E,V=D[f'E{h}'],D[f'V{h}']; dia=int(np.nonzero((E[:,0]==E[:,1])&(E[:,2]==0)&(E[:,3]==0))[0][0]); off=int(np.argmax(np.where(E[:,0]!=E[:,1],abs(V),0)))
def add(k,i,v): return lambda d:d[k].__setitem__(i,d[k][i]+v)
case('coefficient 1.5',lambda d:d['meta']['waves'][h]['types'][0][0].__setitem__(0,1.5))
case('coordinate 0.5',lambda d:d['meta']['waves'][h]['types'][0][0][1][0].__setitem__(2,.5))
case('type removed from the list (indices kept)',lambda d:(d['meta']['waves'][h]['types'].pop(),d['meta']['waves'][h]['centre6'].pop()))
case('repeated type',lambda d:d['meta']['waves'][h]['types'].__setitem__(1,d['meta']['waves'][h]['types'][0]))
case('type of other parity in the block',lambda d:d['meta']['waves'][h]['types'].__setitem__(0,[[1,[[0,0,0,0],[1,0,0,0]]]]))
case('type changed, list no longer closed under the point group',lambda d:d['meta']['waves'][h]['types'][3][0].__setitem__(0,3))
case('centre moved',lambda d:d['meta']['waves'][h]['centre6'][0].__setitem__(0,1))
case('entry outside the declared range',lambda d:d[f'E{h}'].__setitem__((0,2),13))
case('type index too large',lambda d:d[f'E{h}'].__setitem__((0,0),len(W[h]['types'])))
case('entries of floating-point numbers',lambda d:d.__setitem__(f'V{h}',d[f'V{h}']*1.0))
case('entry 2^60',lambda d:d[f'V{h}'].__setitem__(dia,1<<60))
case('range declared as 3',lambda d:d['meta'].__setitem__('range',3))
case('grid of 14 points',lambda d:d['meta'].__setitem__('grid',2*d['meta']['range']))
case('missing array',lambda d:d.pop(f'TV{h}'))
case('additional array',lambda d:d.__setitem__('V99',d[f'V{h}']))
case('linked entry with overlapping supports',lambda d:d[f'TE{h}'].__setitem__(0,[0,0,0,0]))
case('linked entries in the neutral block',lambda d:(d.__setitem__(f'TE{s}',d[f'E{s}'][:1]),d.__setitem__(f'TV{s}',d[f'V{s}'][:1])))
case('diagonal entry lowered by 0.01',add(f'V{h}',dia,-one//100))
case('off-diagonal entry changed by 0.01',add(f'V{h}',off,one//100))
case('linked entries scaled by 1.3',lambda d:d.__setitem__(f'TV{h}',(d[f'TV{h}']*1.3).astype(np.int64)))
case('linked entries removed',lambda d:(d.__setitem__(f'TE{h}',d[f'TE{h}'][:0]),d.__setitem__(f'TV{h}',d[f'TV{h}'][:0])))
case('constant of the neutral block lowered by 0.02',lambda d:d['meta']['waves'][s].__setitem__('unit',d['meta']['waves'][s]['unit']-one//50))
case('linear part of the neutral block changed',lambda d:d['meta']['waves'][s]['linear'].__setitem__(0,d['meta']['waves'][s]['linear'][0]+one//20))
case('neutral block declared as not centred',lambda d:d['meta']['waves'][s].__setitem__('centred','no'))
case('U = 7',lambda d:d['meta'].__setitem__('U',7))
weaker('diagonal entry raised by 0.01',add(f'V{h}',dia,one//100))
weaker('multiplier changed by 0.01',lambda d:d['lam'][0].__setitem__(1,d['lam'][0][1]+one//100))
weaker('mu changed by 0.01',lambda d:d['meta'].__setitem__('mu','151/100'))
weaker('lambda raised by 0.01',lambda d:d['meta'].__setitem__('lam',str(round(float(cc.F(d['meta']['lam']))+.01,6))))
def nb(d): d['meta']['waves'].pop(h); e=[k for k in d if k[-1]==str(h) and k not in('meta',)]; [d.pop(k) for k in e]; r={}; [r.__setitem__(k[:-1]+str(int(k[-1])-1),d.pop(k)) for k in list(d) if k[-1].isdigit() and int(k[-1])>h]; d.update(r)
weaker('block h removed',nb)
# the sign of the link: with the other sign for charged pairs the expansion must not cancel
src=open(cc.__file__).read(); wrong=src.replace("s=np.where(m==1,-1,1)*fcm[a,3]*fcm[b,3]","s=fcm[a,3]*fcm[b,3]"); assert wrong!=src; ns={'__name__':'wrong','__file__':cc.__file__}; exec(compile(wrong,'wrong','exec'),ns); ns['NO_SHORTCUT']=True; ns['posdef']=lambda *a:None; cc.NO_SHORTCUT=True; np.savez(f'{tmp}/x.npz',**{k:(J(v) if k in('meta','ops','lam') else v) for k,v in D.items()}); a=cc.certificate(f,8); expect('expansion of the linked entries gives the same constant',a['c']==c1['c'])
try: b=ns['certificate'](f,8); expect(f'wrong sign of the link is seen by the expansion: {float(b["c"]):.4f}',b['c']<c1['c']-cc.F(1,1000))
except SystemExit: expect('wrong sign of the link is rejected',True)
os.remove(f'{tmp}/x.npz'); os.rmdir(tmp); print('all as expected' if not bad else f'{bad} WRONG'); sys.exit(bad>0)
