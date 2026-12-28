# qm.py < jobs "ADDR op|p form": full 1021 sweep in chunks, stop at 0; saves qs_ADDR.cpp
import sys; J=[l.split() for l in open(sys.argv[1])]; sys.argv=['x']
from qp2 import *
for a,op,f in J:
    if os.path.exists(S+'/qs_%s.cpp'%a): continue
    if op=='p': p,q,pre=bld(*Z[a],NU[f])
    else: p,_=build(a,int(op),'do','x'); q=NU[f]+Q; pre=PRE
    b=(9999,0)
    for lo in range(0,1021,128):
        V=[pre+p+''.join('extern int d%d;'%k for k in range(n))+'\n'+q for n in range(lo,min(1021,lo+128))]
        with contextlib.redirect_stdout(io.StringIO()): r,R=go(a,V,None,0)
        k=min(range(len(r)),key=lambda i:r[i]); b=min(b,(r[k],lo+k))
        if r[k]==0: open(S+'/qs_%s.cpp'%a,'w').write(V[k]+'// as %s %s\n'%(R[k][0],a)); break
    print(a,op,f,*b,flush=True)
