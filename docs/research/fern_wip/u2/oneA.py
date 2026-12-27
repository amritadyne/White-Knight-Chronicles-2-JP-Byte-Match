from pad import *
from concurrent.futures import ThreadPoolExecutor
z=open(S+'/dl_ffi/dl_mA.c').read(); L=['00b9d528','00b9dac4']; T={a:bat.target(a) for a in L}
i=z.index('static int chk_small('); k,_=cut(z,L[1]); _,e=cut(z,L[1])
d=lambda s,n:''.join('extern int d%d;'%(s+q) for q in range(n))+'\n'
def one(c):
    p,q=c; b=comp1((7000000+p*1000+q,z[:i]+d(0,p)+z[i:k]+d(500,q)+z[k:e]))[1]
    return [bat.sc(T[a],bat.norm(bat.parse('\n'.join(b['.fn_'+a])))) for a in L]+[c]
ps=eval(sys.argv[1]); C=[(p,q) for p in ps for q in eval(sys.argv[2])]
with ThreadPoolExecutor(2) as ex: R=list(ex.map(one,C))
R.sort(key=lambda r:r[0]+r[1]); print(R[:8])
