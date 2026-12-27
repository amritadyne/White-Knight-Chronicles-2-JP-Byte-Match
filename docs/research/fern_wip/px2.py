import pp4,itertools,sys,re,random
from pp4 import *
s0=open(S+'/keep/bat_00ad1df4.cpp').read(); s0=re.sub(r'\n// as.*','',s0)
s0=s0.replace('s8 n;','int n;').replace('int fl; int n','u32 fl; int n').replace('h = (q != 0) ?','h = likely(q != 0) ?')
m=re.search(r'((?:h->(?:sz|z2|pos|n|fl|t) = \w+; |h->v\.\w+\([^;]*\); |\{ u32 A[^}]*\} )+)',s0)[0]
F.clear();L=[]
random.seed(4)
Z=['h->sz = 0;','h->z2 = 0;','h->pos = 0;']
Ls=['A = nv.a;','E = nv.e;','B = nv.b;','C = nv.c;','D = nv.d;']
Ss=['h->v.a = A;','h->v.b = B;','h->v.c = C;','h->v.d = D;','h->v.e = E;']
X=['h->n = 0;','h->fl = fl;','h->t = t;']
def it(*q):
    q=[list(x) for x in q if x]; o=[]
    while q:
        c=random.choice(q); o.append(c.pop(0)); q=[x for x in q if x]
    return o
for i in range(1500):
    l=Ls[:]; s=Ss[:]; x=X[:]; random.shuffle(x)
    if random.random()<.5: random.shuffle(l)
    if random.random()<.5: s=[s[4]]+s[:4]
    elif random.random()<.4: random.shuffle(s)
    k=random.randint(0,3)
    b=it(l,x[:k])+it(s,x[k:]); 
    L.append(s0.replace(m,random.choice(['V* p = &h->v; ','V& p_ = h->v; V* const p = &p_; '])+'u32 A, B, C, E; u64 D; '+' '.join(Z+b).replace('h->v.','p->')+' '))
add(a,L); run(1500)
