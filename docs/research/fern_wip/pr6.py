import pr5,pr1
from pr5 import *
c0={k:v[0] for k,v in o1.items()}; T=[];L=[]
for i in range(len(o1['G'])): L.append(g4(dict(c0,G=o1['G'][i]))); T.append('G%d'%i)
for k in ('Y','X3','Z','K','VQ','X1','N'):
    for i in range(len(o1[k])): L.append(g4(dict(c0,**{k:o1[k][i]}))); T.append('%s%d'%(k,i))
r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L])
print(' '.join('%s:%d'%(t,x) for t,x in zip(T,r)))
