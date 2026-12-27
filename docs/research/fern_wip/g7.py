from gt import *
import itertools
G='/home/user/land/src/game/'
t=open(G+'hkpGroupCollisionFilter_shapes.cpp').read(); i=t.index('extern "C" hkBool stub_00f2c3d0'); H=t[:i]; L=t[i:]
P=re.split(r'(?=extern "C" hkBool )',L)[1:]
print([p[14:34] for p in P])
N=[p.replace('fn_00f2cefc','stub_00f2cefc') for p in P]; N+=['extern "C" hkBool stub_00f2bc48(const hkpGroupCollisionFilter* t, u32 a, u32 b) { return t->isCollisionEnabled(a, b); }\n']
import random; random.seed(1)
def orders(k):
    O=[]; r=[x for x in range(len(N)) if x!=k]
    for m in range(0,5):
        for q in itertools.permutations(r,m): O.append(q)
    random.shuffle(O); O.sort(key=len); return O[:140]
for a,k in [('00f2cb08',2),('00f2d330',3),('00f2bc48',5)]:
    V(a,[H+''.join(N[x] for x in q)+N[k].replace('stub_','fn_') for q in orders(k)],show=300)
