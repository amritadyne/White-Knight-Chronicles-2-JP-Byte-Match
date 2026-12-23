"""mutm.py MODULE ADDR [ROUNDS] [PATTERN]: mut.py's climb seeded with a module's variants."""
import sys,os,re,importlib,random; import sweep,mut
from concurrent.futures import ThreadPoolExecutor
mod,k=sys.argv[1:3]; rounds=int(sys.argv[3]) if len(sys.argv)>3 else 6; pat=sys.argv[4] if len(sys.argv)>4 else ''
L=[x for x in importlib.import_module(mod).F[k] if re.search(pat,x[0])]; sweep.flags(mut.fl(k))
with ThreadPoolExecutor(4) as p:
    run=lambda c:sorted(p.map(sweep.one,[(k,500+i,l,s) for i,(l,s) in enumerate(c)]),key=lambda x:x[0])
    r=run(L); D=dict(L); sc=r[0][0]; print(k,'start',sc,r[0][1]); beam=[D[x[1]] for x in r[:4]]; tried=set(beam)
    for q in range(rounds):
        c=[]
        for b in beam:
            for m,t in mut.muts(b):
                if t not in tried: tried.add(t); c.append((m+str(len(c)),t))
        if len(c)>200: random.Random(q).shuffle(c); c=c[:200]
        if not c: break
        r=run(c); D=dict(c); print(q,r[0][0],r[0][1],flush=True)
        if r[0][0]==0: sweep.keep(r[0][2],k); print('KEPT',k); break
        beam=[D[x[1]] for x in r[:4]]
open(S if 0 else os.environ['S']+'/mutm_%s.txt'%k,'w').write(open(r[0][2]).read())
sweep.show(k,r[0][2],40)
