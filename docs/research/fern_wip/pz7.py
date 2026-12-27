import pz5
from pz5 import *
c0={k:v[0] for k,v in o1.items()}; c0['D']=o1['D'][16]
F.clear(); L=[];T=[]
for i,sv in enumerate(o1['SV']):
  for j,t in enumerate(o1['T']):
    for n,dt in enumerate(('','u8')):
      x=g5(dict(c0,SV=sv,T=t))
      if dt: x=x.replace('p == (char*)d','(u8*)p == (u8*)d').replace('p > (char*)d','(u8*)p > (u8*)d') 
      L.append(x);T.append((i,j,n))
r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); o=sorted(range(len(L)),key=lambda i:r[i]); print([(r[i],T[i]) for i in o][:16]); print(o1['SV'][T[o[0]][0]]); bat.show(a,O[o[0]],2000)
