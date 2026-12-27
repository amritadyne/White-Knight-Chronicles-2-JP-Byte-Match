# rj.rand(addr, opts, gen, secs, start): random joint sampling around the best of some keys
import random,time,bat
from fx import *
def rand(a,o,g,T,keys,base=None,seed=1):
    random.seed(seed); cur=dict(base or {k:v[0] for k,v in o.items()}); t=time.time(); best=None; seen=set()
    while time.time()-t<T:
        B=[]
        while len(B)<200:
            c=dict(cur)
            for k in random.sample(keys,random.randint(2,len(keys))): c[k]=random.choice(o[k])
            B.append(c)
        r,D=bat.score(a,[g(c)+'\n// as ._Z1f 0' for c in B]); i=min(range(len(B)),key=lambda j:r[j])
        if best is None or r[i]<best: best=r[i]; print(best,{k:o[k].index(B[i][k]) for k in keys}); D0=D[i]; cur=B[i]
        if best==0: F.clear(); add(a,g(B[i])); sys.argv=sys.argv[:1]; run(100); return
    bat.show(a,D0,900)
