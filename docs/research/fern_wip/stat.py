# stat.py ADDR GEN N: which choices the exact variants share
import sys,os; A_=sys.argv; sys.argv=['climb',A_[1],A_[2],'/tmp/claude-0/s/551377546439/scratchpad/stat.out','0']
exec(open(os.environ['S']+'/climb.py').read().split('import pickle\npop')[0])
from collections import Counter,defaultdict
T={};U={};O={}
def run2():
    used=[]
    def R(opts):
        opts=list(opts); i=rng.randrange(len(opts)); used.append((i,str(opts[i])[:150])); return opts[i]
    return gen(R),used
for i in range(int(A_[3])): T[str(i)],U[str(i)]=run2()
s=scores(T); best=min(s.values()); print('best',best,sum(v==best for v in s.values()),'of',sum(v<9e8 for v in s.values()))
for p in range(max(len(u) for u in U.values())):
    a=Counter();b=Counter()
    for k,u in U.items():
        if p<len(u) and s[k]<9e8: a[u[p][1]]+=1; b[u[p][1]]+=s[k]==best
    print(p,' | '.join('%d/%d %s'%(b[x],a[x],x[:90]) for x in a))
