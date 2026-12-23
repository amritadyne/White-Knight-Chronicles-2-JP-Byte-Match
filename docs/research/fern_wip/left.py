# copy groups among unmatched of [LO,HI], minus found in build/beam/*.pkl, with best beam distance
import sys,glob,pickle,collections,struct; sys.path.insert(0,'tools')
from common import *
import json
F=load_functions(); o=Original()
rep=json.load(open('progress/report.json'))
done={int(f['metadata']['virtualAddress']) for u in rep['units'] for f in u.get('functions',[]) if f.get('fuzzyMatchPercent',0)>=100}
for p in glob.glob('build/beam/*.pkl'):
    try: done|=set(pickle.load(open(p,'rb')))
    except Exception: pass
best={}
for p in glob.glob('build/beam/*.txt'):
    for l in open(p):
        q=l.split()
        if len(q)>5 and q[3]=='->':
            a=int(q[0],16); best[a]=min(best.get(a,9999),int(q[4]) if q[4].lstrip('-').isdigit() else 9999)
lo,hi=int(sys.argv[1]),int(sys.argv[2])
def key(a):
    k=[]
    for w in struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])):
        op=w>>26
        if op==18: k.append(('b',w&1))
        elif op==16: k.append((16,w>>16))
        elif op in(31,19,63,59): k.append((op,(w>>1)&0x3ff))
        elif op in (14,15) or 32<=op<=58: k.append((op,(w>>16&31) in(1,2)))
        else: k.append(op)
    return tuple(k)
g=collections.defaultdict(list)
for a in F:
    if a<0xbd0000 and a not in done and lo<=F[a]<=hi: g[key(a)].append(a)
print(sum(map(len,g.values())),'left',len(g),'shapes')
for k,v in sorted(g.items(),key=lambda x:-len(x[1]))[:int(sys.argv[3])]:
    b=sorted((best.get(a,9999),a) for a in v); print(len(v),F[v[0]],'best',b[0][0],'%08x'%b[0][1],' '.join('%08x'%a for a in v[1:4]))
