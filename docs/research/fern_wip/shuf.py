# shuffle statements: shuf(prefix, stmts, suffix, deps) -> sources
import random,itertools
def ok(p,deps): 
    pos={s:i for i,s in enumerate(p)}
    return all(pos[a]<pos[b] for a,b in deps)
def shuf(st,deps,n=1500,seed=1):
    import math
    if math.factorial(len(st))<=40320: L=[p for p in itertools.permutations(range(len(st))) if ok(p,deps)]
    else:
        r=random.Random(seed); L=set()
        for _ in range(n*20):
            p=list(range(len(st))); r.shuffle(p)
            # repair
            for _ in range(20):
                b=[(x,y) for x,y in deps if p.index(x)>p.index(y)]
                if not b: break
                x,y=b[0]; i,j=p.index(x),p.index(y); p[i],p[j]=p[j],p[i]
            if ok(p,deps): L.add(tuple(p))
            if len(L)>=n: break
        L=list(L)
    random.Random(seed).shuffle(L); return [' '.join(st[i] for i in p) for p in L[:n]]
