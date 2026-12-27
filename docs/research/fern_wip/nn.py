# nn.py LOG LO HI: nearest matched function (same instruction words apart from immediates and registers) for each unmatched one
import sys,os,collections,difflib
sys.path.insert(0,'tools')
from check import *
from multiprocessing import Pool
F=load_functions(); O=Original(); M={int(l[:8],16):l.split()[-1] for l in open(sys.argv[1]) if ' MATCH ' in l}
lo,hi=int(sys.argv[2],16),int(sys.argv[3],16)
def op(w):
    o=w>>26
    if o==31: return (o,(w>>1)&0x3ff)
    if o in(4,): return (o,w&0x7ff)
    if o in(63,59): return (o,(w>>1)&31)
    if o==18: return (o,w&1)
    if o==16: return (o,(w>>16)&31&28)
    return (o,)
def words(a,n):
    b=O.read(a,n); return [int.from_bytes(b[i:i+4],'big') for i in range(0,n-3,4)]
V=collections.defaultdict(lambda:len(V))
def seq(a): 
    r=[]
    for w in words(a,F[a]):
        if w==0x60000000: continue
        r.append(V[op(w)])
    return r
SQ={}; IX=collections.defaultdict(list)
for a in M:
    if 40<=F[a]<=2000:
        s=SQ[a]=seq(a)
        for g in {tuple(s[i:i+5]) for i in range(len(s)-4)}: IX[g].append(a)
U=[a for a in F if a not in M and lo<=a<hi and 60<=F[a]<=1100]
for a in U: SQ[a]=seq(a)
def go(a):
    s=SQ[a]; c=collections.Counter(); G={tuple(s[i:i+5]) for i in range(len(s)-4)}
    for g in G:
        L=IX.get(g,())
        if len(L)<1500:
            for x in L: c[x]+=1
    best=None
    for x,k in c.most_common(12):
        r=difflib.SequenceMatcher(None,s,SQ[x],autojunk=False).ratio()
        if best is None or r>best[0]: best=(r,x)
    return a,best
if __name__=='__main__':
    with Pool(3) as p: R=[(b[0],a,b[1]) for a,b in p.map(go,U,chunksize=50) if b]
    for r,a,x in sorted(R,reverse=True): print('%.3f %08x %d %08x %d %s'%(r,a,F[a],x,F[x],M[x][:60]))
