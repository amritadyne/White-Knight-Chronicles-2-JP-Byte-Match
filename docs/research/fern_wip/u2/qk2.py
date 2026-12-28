import sys; sys.argv=['x']
from qp2 import *
a='00e045b8'; p,_=build(a,0,'do','x'); T=bat.target(a); base={}
KN={'none':'','int':'int u0;','int3':'int u0, u1, u2;','used':'int u0 = d; (void)u0;','lab':'','sw':''}
def f(k):
    b=NU['dx']
    if k=='lab': return b.replace('T m = a','lx: T m = a')
    if k=='sw': return NU['mswg'].replace('T m;','').replace('{ m = a','{ T m = a')
    return b.replace('int i, j;','int i, j; '+KN[k])
import hashlib
for k in list(KN)+['cast']:
    b=f(k) if k!='cast' else NU['dx'].replace('a[(d + h) >> 1]','*(T*)&a[(d + h) >> 1]')
    ns=range(300,420,2); V=[PRE+p+''.join('extern int d%d;'%z for z in range(n))+'\n'+b+Q for n in ns]
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda z:comp(*z),enumerate(V)))
    s=[bat.sc(T,r[1]) if not isinstance(r,str) else 9999 for r in R]; print(k,min(s),s[:60])
