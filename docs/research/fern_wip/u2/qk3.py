import sys; av=sys.argv[1:]; sys.argv=['x']
from qp2 import *
# qk3.py ADDR OP FORM LO HI STEP K0 K1 KS
a,op,fo=av[0],int(av[1]),av[2]; lo,hi,st,k0,k1,ks=map(int,av[3:9]); p,_=build(a,op,'do','x'); T=bat.target(a)
J=[(k,n) for k in range(k0,k1,ks) for n in range(lo,hi,st)]
def g(c):
    k,n=c; b=NU[fo].replace('int i, j;','int i, j; '+''.join('int u%d; '%z for z in range(k)))
    s=PRE+p+''.join('extern int d%d;'%z for z in range(n))+'\n'+b+Q; r=comp(k*2000+n,s)
    v=bat.sc(T,r[1]) if not isinstance(r,str) else 9999
    if v==0 and not os.path.exists(S+'/qs_%s.cpp'%a): open(S+'/qs_%s.cpp'%a,'w').write(s)
    return v,k,n
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,J))
print(a,op,fo,R[:10],flush=True)
