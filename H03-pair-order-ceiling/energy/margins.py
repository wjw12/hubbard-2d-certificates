# sizes that the exactness proof of check_upper_exact.py uses, for one file, with integers of arbitrary size where the program uses int64.   margins.py state.npz
import sys,re
s=open(sys.argv[2] if len(sys.argv)>2 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'check_upper_exact.py')).read(); f=sys.argv[1]; sys.argv=['x',f,'1','2']
i=s.index('def contract(p):'); s=s[:i]
s=s.replace("  B*=g; AA.append(","  gg=max(gg,g); ge=max(ge,max([int(abs(X).max()) for a in A for X in a.values()])); inner=max(inner,max(X.shape[0] for a in A for X in a.values()),max(X.shape[1] for a in A for X in a.values())); B*=g; AA.append(").replace("size=lambda s:","gg=ge=inner=0; gi=0\nsize=lambda s:",1)
s=s.replace("  return np.rint(P.astype(float)@Q.astype(float)).astype(np.int64)","  global gi; gi=max(gi,P.shape[1]*int(abs(P).max())*int(abs(Q).max())); return np.rint(P.astype(float)@Q.astype(float)).astype(np.int64)")
exec(s)
print('sites',L,'bonds',bonds,'| largest number of products summed in a matrix product',inner,'(limit 1000)')
print('largest entry of A_i[s]',ge,f'= 2^{np.log2(ge):.2f} (limit 2^21-1)')
print(f'largest partial sum in G_i = 2^{np.log2(gi):.2f} (limit 2^53)')
print(f'largest absolute row sum of G_i = 2^{np.log2(gg):.2f} (int64 limit 2^63), margin factor {2.**63/gg:.3g}')
big=inner*(2**21+2)*max(ge,2**21+2); print(f'modular products: at most {inner} terms of size (2^21+2)^2: 2^{np.log2(big):.3f} (limit 2^53 - 2^22)')
n=0; X=1
sv=np.ones(2**22,bool); sv[:2]=False
for q in range(2,2**11):
  if sv[q]: sv[q*q::q]=False
pl=np.nonzero(sv)[0][::-1].tolist()
while X<need: X*=pl[n]; n+=1
print(f'2||H||B+1 has {need.bit_length()} bits; {n} distinct primes, {pl[n-1]} to {pl[0]}, product {X.bit_length()} bits; {len(pl)} primes below 2^22 exist')
