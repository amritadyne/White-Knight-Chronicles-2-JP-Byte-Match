"""Groups the unmatched functions over 512 bytes into families: linked when one
other function holds at least 60% of their chunks. Run chunks.py first (see there).
Each line of docs/research/large_families.txt: members, bytes, category, address:size...,
best payoff first. Links chain, so the ends of a big family can differ a lot."""
import sys, pickle, json; sys.path.insert(0,'tools')
from collections import defaultdict, Counter
import common
N=12; d=pickle.load(open('build/research/chunks.pkl','rb')); H,done=d['H'],d['done']; F=common.load_functions()
big=[a for a in H if a not in done and F[a]>512]
idx=defaultdict(set)
for a in H:
    for h in set(H[a]):
        if h: idx[h].add(a)
def cov(a,b,Sb):
    hs=H[a]; hit=bytearray(len(hs)+N)
    for i,h in enumerate(hs):
        if h in Sb: hit[i:i+N]=b'\1'*N
    return sum(hit)*4/F[a]
S={}
def st(b):
    if b not in S: S[b]=set(H[b])-{0}
    return S[b]
best={}; edges=defaultdict(list)
for a in big:
    c=Counter()
    for h in st(a):
        w=idx[h]
        if 2<=len(w)<=400: c.update(w)
    del c[a]
    r=sorted(((cov(a,b,st(b)),b) for b,_ in c.most_common(6)),reverse=True)
    best[a]=r[0] if r else (0,0)
    for v,b in r:
        if v>=.6 and b not in done: edges[a].append(b)
tot=sum(F[a] for a in big)
for t in (.5,.6,.8,.9):
    g=[a for a in big if best[a][0]>=t]; print(f'>= {t:.0%} covered by ONE other function: {len(g)} functions, {sum(F[a] for a in g)} bytes ({100*sum(F[a] for a in g)/tot:.1f}%); twin already matched: {sum(best[a][1] in done for a in g)}')
p={a:a for a in big}
def f(x):
    while p[x]!=x: p[x]=p[p[x]]; x=p[x]
    return x
for a,l in edges.items():
    for b in l:
        if b in p: p[f(a)]=f(b)
G=defaultdict(list)
for a in big: G[f(a)].append(a)
G=[sorted(g,key=lambda a:F[a]) for g in G.values() if len(g)>1]
G.sort(key=lambda g:-(sum(F[a] for a in g)-F[g[0]]))
print(len(G),'families,',sum(map(len,G)),'functions,',sum(F[a] for g in G for a in g),'bytes; if one of each is solved the rest are',sum(sum(F[a] for a in g)-F[g[0]] for g in G),'bytes')
rep=json.load(open('progress/report.json')); cat={int(x['metadata']['virtualAddress']):u['metadata']['progressCategories'][0] for u in rep['units'] for x in u['functions']}
print('bytes by category',dict(sum((Counter({cat[a]:F[a]}) for g in G for a in g),Counter())))
for g in G[:15]: print(len(g),'fns',sum(F[a] for a in g),'bytes, sizes',F[g[0]],'-',F[g[-1]],cat[g[0]],'smallest %08x'%g[0])
with open('docs/research/large_families.txt','w',newline='\n') as o:
    for g in G: o.write(f"{len(g)} {sum(F[a] for a in g)} {cat[g[0]]} "+' '.join('%08x:%d'%(a,F[a]) for a in g)+'\n')
