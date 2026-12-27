# statement-order climber: clm.climb(addr, template_with_@@, [stmts], rounds, fl)
import bat,random,os
S=os.environ['S']
import re
def climb(a,tp,st,rounds=12,fl=['-O2'],n=160,seed=1,w=700):
    rnd=random.Random(seed); best=list(st); seen={}
    def ev(L):
        L=[l for l in L if tuple(l) not in seen]
        L=[list(x) for x in dict.fromkeys(tuple(l) for l in L)]
        if not L: return
        r,D=bat.score(a,[tp.replace('@@',' '.join(l)) for l in L],fl=fl)
        for l,x in zip(L,r): seen[tuple(l)]=x
    ev([best]); b=seen[tuple(best)]
    for k in range(rounds):
        pool=sorted(seen,key=lambda t:seen[t])[:6]; L=[]
        for _ in range(n):
            c=list(rnd.choice(pool))
            for _ in range(rnd.choice((1,1,1,2,3))):
                i=rnd.randrange(len(c)); x=c.pop(i); c.insert(rnd.randrange(len(c)+1),x)
            L.append(c)
        ev(L); m=min(seen,key=lambda t:seen[t])
        if seen[m]<b: b=seen[m]; best=list(m)
        if b==0: break
    src=tp.replace('@@',' '.join(best)); print(a,'climb',b,' '.join(best))
    r,D=bat.score(a,[src],fl=fl)
    if b and b<999: bat.show(a,D[0],w)
    return b,src
