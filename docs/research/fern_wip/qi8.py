import re
import qp1_b as q
from rj import rand
from itertools import permutations,product
s=q.s; m=re.search(r'((?:o2?->[\w]+ = [^;]*; |cp\([^;]*\); |o2?->v\.set\([^;]*\); )+)return fn_00ad2178',s); print(m[1]); s=s.replace(m[1],'@L ')
k=re.search(r'static inline void cp\(Nm\* d, const Nm\* n\) \{[^\n]*\}\n',s)[0]; s=s.replace(k,'@K')
o=q.o; o['V']=['void* a; void* b; void* c; s64 d; void* e;']
o['K']=[k]+['static inline void cp(Nm* d, const Nm* n) { %s }\n'%x for x in ('u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h;','u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r;','const char* r = 0; if (*(const u8*)(u32)n->s != 0) r = n->s; d->s = r; d->h = n->h;')]
L=[m[1]]
for p in permutations(['o->ty = 11;','cp(@n->nm, &h2->nm);','@o->a160 = @h;','@v->v.set(&v);','@w','o->st = 1;']):
  for x in product(('&o','&o2'),('o','o2'),('h','h2'),('o','o2'),('o->a112 = off; o->a184 = off;','o->a184 = off; o->a112 = off;','o->a184 = o->a112 = off;')):
    t=' '.join(p)
    for y,z in zip(('@n','@o','@h','@v','@w'),x): t=t.replace(y,z)
    L.append(t)
o['L']=L
def g(c): return q.g(c) if 0 else re.sub(r'@\{(\w+)\}|@([VPQRLK])',lambda m:c[m[1] or m[2]],s)
rand('00ad29c0',o,g,280,['P','Q','L','K'])
