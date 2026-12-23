# var.py: product of replacements. usage: var.py ADDR BASE SPEC.py OUTDIR [MAX]; SPEC defines R=[(old,[new,...]),...]
import sys,itertools,random,os; sys.path.insert(0,'tools')
from beam import *; import randperm
A=int(sys.argv[1],16); base=open(sys.argv[2]).read(); g={}; exec(open(sys.argv[3]).read(),g); R=g['R']; out=sys.argv[4]; os.makedirs(out,exist_ok=True)
for o,n in R:
    assert base.count(o)>=1,o
combos=list(itertools.product(*[range(-1,len(n)) for o,n in R])); M=int(sys.argv[5]) if len(sys.argv)>5 else 2000
if len(combos)>M: random.seed(1); combos=combos[:1]+random.sample(combos,M)
T={}
for c in combos:
    t=base
    for (o,n),k in zip(R,c):
        if k>=0: t=t.replace(o,n[k])
    T[c]=t
fl=P.flags_at(A); res=[]
ks=list(T)
for i in range(0,len(ks),200):
    b={str(j):T[k] for j,k in enumerate(ks[i:i+200])}
    r=compile_texts(b,{j:fl for j in b})
    for j in b:
        x=r.get(j); 
        if isinstance(x,str) or x is None: s=99999
        else: s=SC(x)
        res.append((s,ks[i+int(j)]))
