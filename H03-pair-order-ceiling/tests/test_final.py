#!/usr/bin/env python3
"""The final evaluation of check_ceiling.py: incomplete, contradictory or forged input must not give exit code 0.
Uses three small certificates and INVENTED energies whose window of mu is [1.3,1.7]; the resulting numbers have no physical meaning."""
import sys,os,json,copy,subprocess,tempfile,shutil
H=os.path.dirname(os.path.abspath(__file__)); PR=os.path.join(H,'..','check_ceiling.py'); tmp=tempfile.mkdtemp(); f=[f'{H}/small/a_{k}.npz' for k in('1.25','1.75','1.25_1.75')]
#  e_lower = e_upper(7/8) = -0.7 :  mu <= (e(1)+0.7)/(1/8) = 1.7  and  mu >= (-0.7-e(3/4))/(1/8) = 1.3
base=dict(U=8,e_upper=[['7/8','-0.7'],['1','-0.4875'],['3/4','-0.8625']],e_lower='-0.7',families=[dict(ends=f[:2],middles=f[2:])]); bad=0
def run(w,*a,opt=[]):
  json.dump(w,open(f'{tmp}/i.json','w')); r=subprocess.run([sys.executable,*opt,PR,f'{tmp}/i.json',*a],capture_output=True,text=True); return r.returncode,(r.stdout.strip().split('\n') or [''])[-1]
def case(name,ch,code=1,args=(),opt=[]):
  global bad
  w=copy.deepcopy(base); ch(w); c,l=run(w,*args,opt=opt); ok=c==code and l.startswith({0:'VERDICT: ACCEPTED',1:'VERDICT: REJECTED',2:'VERDICT: NOT A CHECK'}[code]); bad+=not ok; print('ok   ' if ok else 'WRONG',name,'| exit',c,'|',l[:150],flush=True)
e=lambda w,i,v:w['e_upper'][i].__setitem__(1,v); F=lambda w:w['families'][0]
case('the undamaged family is accepted',lambda w:None,0,('--save',f'{tmp}/l.json'))
case('window larger than the family, upper side',lambda w:e(w,1,'-0.48'))
case('window larger than the family, lower side',lambda w:e(w,2,'-0.85'))
case('no density above 7/8',lambda w:w['e_upper'].pop(1))
case('no density below 7/8',lambda w:w['e_upper'].pop(2))
case('no bound at density 7/8',lambda w:w['e_upper'].pop(0))
case('density given twice',lambda w:w['e_upper'].append(['7/8','-0.9']))
case('window of zero width',lambda w:(e(w,1,'-0.5'),e(w,2,'-0.9')))
case('empty window',lambda w:(e(w,1,'-0.6'),e(w,2,'-0.9')))
case('upper bound below the lower bound',lambda w:e(w,0,'-0.71'))
case('density above 2',lambda w:w['e_upper'].append(['5/2','1']))
case('energy given as a floating-point number',lambda w:e(w,0,-0.7))
case('no family',lambda w:w.__setitem__('families',[]))
case('one end only',lambda w:(F(w)['ends'].pop(),F(w)['middles'].pop()))
case('middle certificate missing',lambda w:F(w)['middles'].pop())
case('ends in the wrong order',lambda w:F(w)['ends'].reverse())
case('end used as middle certificate',lambda w:F(w)['middles'].__setitem__(0,f[0]))
case('middle used as end certificate',lambda w:F(w)['ends'].__setitem__(1,f[2]))
case('file does not exist',lambda w:F(w)['ends'].__setitem__(1,'nothing.npz'))
case('U = 6',lambda w:w.__setitem__('U',6))
case('python -O',lambda w:None,1,opt=['-O'])
case('--lines with an earlier result is not a check',lambda w:None,2,('--lines',f'{tmp}/l.json'))
json.dump(dict(U=8,families=[[['0','3','1',[['100','0']]*3]]]),open(f'{tmp}/forged.json','w')); case('--lines with a forged file is not a check',lambda w:None,2,('--lines',f'{tmp}/forged.json'))
shutil.rmtree(tmp); print('FAIL' if bad else 'PASS'); sys.exit(bad>0)
