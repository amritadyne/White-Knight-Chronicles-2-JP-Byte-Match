import sys,os
from vsb import *
import itertools,random,time
W=int(os.environ['PART']);t0=time.time()
one=[(k,v) for k in AX if k!='site' for v in range(len(AX[k])) if v!=B[k]]+[('site',B['site']^(1<<b)) for b in range(12)]+[('un',u) for u in range(3)]+[('pq',u) for u in range(5)]+[('x2',u) for u in range(1,9)]
prs=[(a,b) for a,b in itertools.combinations(one,2) if a[0]!=b[0] or a[0]=='site']
random.Random(5).shuffle(prs); out=[]
def g(t):
    if time.time()-t0>105: return None
    i,(a,b)=t; c=dict(B); c[a[0]]=a[1]
    c[b[0]]=b[1] if not(a[0]==b[0]) else a[1]^b[1]^B['site']
    return ev((i%9999,c))[0],a,b
R=[x for x in ThreadPool(3).map(g,list(enumerate(prs[W::3]))) if x]; R.sort(key=lambda x:x[0]); print(len(prs),len(R),R[:8])
c=dict(B)
