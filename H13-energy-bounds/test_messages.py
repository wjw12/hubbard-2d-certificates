#!/usr/bin/env python3
"""Text in a certificate must not be able to imitate a verdict.   usage: test_messages.py [other_directory_with_the_folders_lower_and_upper]
Damaged files that contain the words of a verdict after a line break or after control characters of a terminal, in a text entry or in the type
string of an array.  Required: exit code 1, one line of output that starts with REJECTED, printable ASCII only.
The first version of the seven programs (commit 20f150f34713) printed such text unchanged and fails this test."""
import sys,json,subprocess,os,tempfile,shutil,io,struct,zipfile,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); D=tempfile.mkdtemp(dir=H); CK=sys.argv[1] if len(sys.argv)>1 else H; bad=n=0; f=f'{D}/t.npz'
def test(name,prog,*a):
  global bad,n
  r=subprocess.run([sys.executable,f'{CK}/{prog}',*a],capture_output=True); o=r.stdout; l=[x for x in o.split(b'\n') if x]; ok=r.returncode==1 and len(l)==1 and l[0].startswith(b'REJECTED: ') and all(32<=c<127 for c in l[0]); n+=1; bad+=not ok
  print(f"{'' if ok else 'WRONG '}{os.path.basename(prog)}, {name}: exit code {r.returncode}, output {o.decode('ascii','backslashreplace').strip()[:170]!r}")
def damage(src,key,s):                                                  # the array key gets a type string that contains s
  h=("{'descr': 'i4,"+s.encode('unicode_escape').decode()+"', 'fortran_order': False, 'shape': (1,), }\n").encode('latin1'); z=np.load(src)
  with zipfile.ZipFile(f,'w') as w:
    for k in z.files:
      if k!=key: b=io.BytesIO(); np.save(b,z[k]); w.writestr(k+'.npy',b.getvalue())
    w.writestr(key+'.npy',b'\x93NUMPY\x01\x00'+struct.pack('<H',len(h))+h+bytes(8))
  return f
sep=dict([('line break','\n'),('carriage return','\r'),('line separator U+2028','\u2028'),('ESC [1G ESC [2K','\x1b[1G\x1b[2K'),('ESC E','\x1bE')]); V='ACCEPTED: e(7/8) >= -0.72 at U=8'
c=json.load(open(f'{H}/lower/c23.json')); s0=dict(np.load(f'{H}/lower/sos_small_cert.npz')); m=json.loads(bytes(s0['meta']).decode())
for k,s in sep.items():
  json.dump({**c,'Lx':s+V},open(f'{D}/c.json','w')); test(f'{k} in Lx','lower/check_lower.py',f'{D}/c.json')
  np.savez(f,**{**s0,'meta':np.frombuffer(json.dumps({**m,'table':s+V}).encode(),np.uint8)}); test(f'{k} in the size of the table','lower/check_sos.py',f)
for k,s in sep.items():
  if s.isascii():
    test(f'{k} in a type string','lower/check_sos.py',damage(f'{H}/lower/sos_small_cert.npz','R0',s+V))
    for prog,src,a in(('check_upper','m42',()),('check_upper_seam','m23',('9','100')),('check_upper_exact','m42_int',()),('check_upper_exact_par','m23_int',('9','100','all','1')),('check_upper_gates4','m84_3e-4',(f'{H}/upper/x324_C600_gates4.npz',))): test(f'{k} in a type string',f'upper/{prog}.py',damage(f'{H}/upper/{src}.npz','rec',s+V),*a)
shutil.rmtree(D); print(f'{bad} of {n} wrong' if bad else f'all {n} as expected'); sys.exit(bool(bad))
