import sys; a_=sys.argv[1:]; sys.argv=['x']
from qp2 import *
def setup(a,op):
    if op=='p': d,s=Z[a]; return PRE+d,Q.replace('O()','cmpf').replace('void ff',s+'\nvoid ff')
    return PRE+build(a,int(op),'do','x')[0],Q
st=int(a_[0])
for x in a_[1:]:
    a,op,f=x.split(','); p,q=setup(a,op); V=[];N=[]
    for k in range(0,14):
        b=NU[f].replace('int i, j;','int i, j; %s'%(''.join('int u%d; '%z for z in range(k))))
        if op=='p': b=b.replace('class L> void','class L> inline void')
        for n in range(0,1021,st): V.append(p+''.join('extern int d%d;'%z for z in range(n))+'\n'+b+q); N.append((k,n))
    go(a,V,N,0)
