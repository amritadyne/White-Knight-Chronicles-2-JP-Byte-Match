# ins.py FILE "old span" "kept order" "free ones" : every insertion of the free statements in the kept order
import itertools,re,sys
sys.path.insert(0,'tools/research/menu')
import fast
from concurrent.futures import ThreadPoolExecutor
f,old,kept,free=sys.argv[1:5]; s=open(f).read(); assert s.count(old)==1,s.count(old)
sp=lambda t:[x.strip()+';' for x in t.split(';') if x.strip()]
P=[sp(kept)]
for x in sp(free): P=[p[:i]+[x]+p[i:] for p in P for i in range(len(p)+1)]
P=list(dict.fromkeys(tuple(p) for p in P)); print(len(P))
def sc(p):
    t=s.replace(old,' '.join(p)); o=fast.run(t); v=[float(x) for x in re.findall(r'(?<![\w.])\d\.\d+',o)]; return (0.0 if '1/1 match' in o else min(v) if v else 9.0,' '.join(p),t)
best=9
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(sc,P):
        if r[0]<best: best=r[0]; print(r[0],r[1],flush=True); open(f+'.pp','w').write(r[2])
