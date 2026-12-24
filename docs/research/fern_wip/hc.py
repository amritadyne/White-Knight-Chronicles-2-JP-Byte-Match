"hill-climb statement order: hc(addr, sigline, template with @@, statements, rounds)"
import sweep,random,sys
from concurrent.futures import ThreadPoolExecutor
def hc(a,sig,tpl,st,rounds=25,width=36,constraint=None,seeds=2):
    sweep.flags(['-O3']); random.seed(int(a,16)); best=None; n=0
    pad=int(a,16)%16//4
    P='// the function starts at %d mod 16 in the original file\n__asm__(".text\\n'%(pad*4)+'\\tnop\\n'*pad+'");\n' if pad else ''
    src=lambda o:'#include "wkc2.h"\n'+P+tpl.replace('@@',' '.join(o))+'\n// as %s %s\n'%(sig,a)
    seen={}
    def ev(L):
        L=[o for o in L if tuple(o) not in seen]
        with ThreadPoolExecutor(4) as p: r=list(p.map(sweep.one,[(a,600+i%200,str(i),src(o)) for i,o in enumerate(L)]))
        for o,q in zip(L,r): seen[tuple(o)]=q[0]
        return sorted((q[0],tuple(o)) for o,q in zip(L,r))
    import os,json; sf=os.environ['S']+'/hc_'+a+'.json'
    if os.path.exists(sf):
        z=json.load(open(sf))
        if sorted(z)==sorted(st): st=z
    cur=list(st); ev([cur]); cs=seen[tuple(cur)]
    if cs==999: print(a,'compile error',sweep.one((a,600,'0',src(cur)))[3][:200]); return
    stall=0
    for rd in range(rounds):
        L=[]
        for _ in range(width*4):
            o=list(cur); k=random.random()
            for __ in range(1 if k<.7 else 2 if k<.9 else 3):
                i=random.randrange(len(o)); x=o.pop(i); o.insert(random.randrange(len(o)+1),x)
            if (constraint is None or constraint(o)) and tuple(o) not in seen and o not in L: L.append(o)
            if len(L)>=width: break
        r=ev(L)
        if r and (r[0][0]<cs or (r[0][0]==cs and random.random()<.7)):
            stall=0 if r[0][0]<cs else stall+1; cs=r[0][0]; cur=list(r[0][1])
        else: stall+=1
        if cs==0 or stall>7: break
    json.dump(cur,open(sf,'w'))
    print(a,cs,'KEPT' if cs==0 else '',flush=True)
    q=sweep.one((a,599,'hc',src(cur)))
    if cs==0: sweep.keep(q[2],a)
    else: sweep.show(a,q[2],24)
    return cs,cur
