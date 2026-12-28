from mkpool import *
import mkpool
from multiprocessing.pool import ThreadPool
P=ThreadPool(4)
for a in ('00c15bcc','00c17410','00c17e90','00c1bfbc','00c15a68','00c17c64'):
    T=bat.target(a);ok=None
    def f(n):
        z=open(S+'/pf2.cpp').read().replace('fn_00c15bcc','fn_'+a).replace('char b[8]','char b[%d]'%n); r=compf('fn_'+a,n,z,['-O2']); return (bat.sc(T,r[1]),n,z)
    L=[8,16,32,64,128,256,512,1024]+[x for x in range(4,2600,4) if x not in (8,16,32,64,128,256,512,1024)]
    for i in range(0,len(L),64):
        R=min(P.map(f,L[i:i+64])); ok=min(ok,R) if ok else R
        if ok[0]==0: break
    print(a,ok[:2],flush=True)
    if ok[0]==0: open(S+'/q2/sg_%s.cpp'%a,'w').write(C1+ok[2])
z=open(S+'/pa2.cpp').read(); open(S+'/q2/sg_00c17b2c.cpp','w').write(C2+z)
