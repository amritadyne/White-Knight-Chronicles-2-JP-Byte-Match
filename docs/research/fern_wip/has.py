import sys,os; sys.path.insert(0,os.environ['S']); sys.argv=['x']+sys.argv[1:]
from dag2 import *
from collections import Counter,defaultdict
import re,pickle
M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
H=defaultdict(Counter)
for a,n in F.items():
    if a in M or n>20000: continue
    try: vs=run(a,n,None)
    except Exception: continue
    used=set()
    top=[v for v in vs if v.node and v.node[0] in vmath.PATTERNS]
    for v in top: H[v.node[0]][a]+=1
pickle.dump(H,open(os.environ['S']+'/has.pkl','wb'))
for h,c in sorted(H.items(),key=lambda x:-len(x[1])): print(h,len(c),sum(c.values()),' '.join('%08x/%d:%d'%(a,F[a],c[a]) for a in sorted(c,key=lambda a:F[a])[:9]))
