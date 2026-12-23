"""Search output (floating point) -> link certificate.  usage: python3 convert_links.py in.bin U_1 D_1 C out.json Q     (numpy)"""
import struct,sys,json
import numpy as np
from fractions import Fraction as F
f=open(sys.argv[1],'rb'); R0,=struct.unpack('i',f.read(4)); C,=struct.unpack('d',f.read(8)); b=np.frombuffer(f.read(8*(R0+1)**2)).reshape(R0+1,R0+1)
RB,RA=struct.unpack('ii',f.read(8)); nb=(2*RB+1)**2+1; na=(2*RA+1)**2; G=np.frombuffer(f.read(8*nb*na*nb)).reshape(nb,na,nb); P=np.frombuffer(f.read(8*nb*na*nb)).reshape(nb,na,nb)
assert abs(C-float(F(sys.argv[4])))<1e-12
den=10**18; s=lambda c:'far' if c==nb-1 else f'{c//(2*RB+1)-RB},{c%(2*RB+1)-RB}'
links={}; seen=set()
def orbit(l,a,r):
    v=lambda c,g:c if c=='far' else act(c,g)
    return [(v(l,g),act(a,g),v(r,g)) for g in range(8)]
def act(c,g):
    x,y=c
    if g&4: x,y=y,x
    return (-x if g&1 else x,-y if g&2 else y)
pt=lambda c:'far' if c==nb-1 else (c//(2*RB+1)-RB,c%(2*RB+1)-RB)
for l in range(nb):
    for a in range(na):
        A=(a//(2*RA+1)-RA,a%(2*RA+1)-RA)
        if A==(0,0): continue
        for r in range(nb):
            k=(pt(l),A,pt(r)); g=round(G[l,a,r]*2**24); p=round(P[l,a,r]*2**24)
            if (0,0) in (k[0],k[2]) or k in seen: continue
            o=orbit(*k); rv=[(c,b_,a_) for a_,b_,c in o]
            seen|=set(o)|set(rv)
            if set(o)&set(rv): p=0
            if g>=2**24 and p==0: continue
            links[';'.join('far' if z=='far' else f'{z[0]},{z[1]}' for z in k)]=[min(max(g,1),2**24),p]
json.dump({'U':sys.argv[2],'D':sys.argv[3],'C':sys.argv[4],'R0':R0,'RB':RB,'RA':RA,'W':4,'BM':9 if RB==3 else 6,'Q':sys.argv[6],'den':den,'beta':{f'{i},{j}':round(F(float(b[i,j]))*den) for i in range(1,R0+1) for j in range(i+1)},'link':links},open(sys.argv[5],'w'),indent=0)
print('links',len(links),'G min',G.min())
