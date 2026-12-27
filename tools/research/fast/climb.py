"""Hill climb over several statement orders at once. perms: {key: [stmts]}, gen(dict key->joined text) -> source"""
import random,time,sys
import bat
def climb(a,perms,gen,T=85,seed=1,B=90,tag='\n// as ._Z1f 0',ok=lambda s:True):
    random.seed(seed); t0=time.time(); seen=set(); pop=[]
    key=lambda s:tuple(tuple(s[k]) for k in perms)
    def mut(s):
        s={k:v[:] for k,v in s.items()}
        for _ in range(random.choice([1,1,2,3])):
            k=random.choice([k for k in perms if len(perms[k])>1]); v=s[k]; i=random.randrange(len(v)); x=v.pop(i); v.insert(random.randrange(len(v)+1),x)
        return s
    while time.time()-t0<T:
        L=[]
        for _ in range(2000):
            if len(L)>=B: break
            s={k:v[:] for k,v in perms.items()} if not pop and not L else mut(random.choice(pop[:8])[1] if pop else perms)
            if key(s) in seen or not ok(s): continue
            seen.add(key(s)); L.append(s)
        if not L: break
        r,D=bat.score(a,[gen({k:' '.join(v) for k,v in s.items()})+tag for s in L])
        b0=pop[0][0] if pop else 9999
        pop=sorted(pop+[(x,s,d) for x,s,d in zip(r,L,[D[i] if r[i]<999 else None for i in range(len(L))])],key=lambda p:p[0])[:20]
        if pop[0][0]<b0: print(pop[0][0],round(time.time()-t0),flush=True)
        if pop[0][0]==0: break
    s=gen({k:' '.join(v) for k,v in pop[0][1].items()}); open('build/try/fx1_%s.cpp'%a,'w').write(s); bat.show(a,pop[0][2],1600)
    print({k:' '.join(v) for k,v in pop[0][1].items()})
    if pop[0][0]==0:
        import fx; fx.F.clear(); fx.add(a,s); fx.run(100,[a])
    return pop
