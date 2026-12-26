"""Coordinate descent over named alternatives: desc(addr, {name: [forms]}, gen, seconds)."""
import random,time
import bat
from fx import F,add,run
def desc(a,opt,gen,T,seed=1):
    "coordinate descent"
    import time; t0=time.time(); random.seed(seed)
    cur={k:v[0] for k,v in opt.items()}; best=None
    while time.time()-t0<T:
        ch=False
        L=[cur]+[dict(cur,**{k:x}) for k,v in opt.items() for x in v if x!=cur[k]]
        ks=[k for k in opt if len(opt[k])>1]
        for _ in range(60):
            q=random.sample(ks,min(len(ks),random.choice([2,3]))); L.append(dict(cur,**{k:random.choice(opt[k]) for k in q}))
        r,D=bat.score(a,[gen(c)+'\n// as ._Z1f 0' for c in L])
        i=min(range(len(L)),key=lambda j:r[j])
        if best is None or r[i]<best: best=r[i]; cur=L[i]; D0=D[i]; ch=True; print(best,{k:opt[k].index(cur[k]) for k in cur})
        if not ch or best==0: break
    bat.show(a,D0,2600); F.clear(); add(a,gen(cur)); 
    if best==0: run(200)
    else: open('build/try/fx1_%s.cpp'%a,'w').write(gen(cur))
