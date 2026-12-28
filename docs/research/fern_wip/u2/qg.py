import sys; sys.argv=['x']
from qp2 import *
for a,op,f,n in (('00e8c270',0,'dx',26),('00e8a9f0',0,'dx',82)):
    p,_=build(a,op,'do','x'); open(S+'/qs_%s.cpp'%a,'w').write(PRE+p+''.join('extern int d%d;'%k for k in range(n))+'\n'+NU[f]+Q)
p,q,pre=bld(*Z['00e85e98'],NU['amswg']); open(S+'/qs_00e85e98.cpp','w').write(pre+p+q)
