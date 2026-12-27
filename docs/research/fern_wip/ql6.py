import ql1b,random
from ql1b import *
from itertools import permutations,product
o1['VT']=['void* a; void* b; void* c;']; o1['VE']=['void* e;','u32 e;']
o1['VS']=['const V& o = *p; '+' '.join('%s = o.%s;'%(x,x) for x in p) for p in permutations('abcde')]
o1['NE']=['%sX%s'%(p,q) for p in ('','unlikely(') for q in (')' if p else '',)]
ne=[]
for x in ('v.eq(nv)','nv.eq(v)','h->v.eq(nv)','nv.eq(h->v)','h2->v.eq(nv)','nv.eq(h2->v)','q.eq(nv)','eq4(v, nv)','eq4(nv, v)','eq4(h->v, nv)','!(v.ne(nv))','!v.ne(nv)','eq5(v, nv)','eq5(nv, v)','eq5(h->v, nv)','eq5(h2->v, nv)'): ne+=[x,'unlikely(%s)'%x]
o1['NE']=ne
o1['VI']=[x%y for y in ('h','h2') for x in ('V v; v.set(&%s->v); const V& q = v;','V v = %s->v; const V& q = v;','V v; v.set(&%s->v); const V& q = h->v;','const V& q = %s->v; V v; v.set(&q);','const V& q = %s->v; V v = q;','const V* p = &%s->v; V v; v.set(p); const V& q = *p;')]
o1['D']=['s64 d;','u64 d;']
o1['IF']=['if (h->fl & 0x200) @8->fl |= 0x2000;','if ((h->fl & 0x200) != 0) @8->fl |= 0x2000;','if (h->fl & 0x200) { @8->fl |= 0x2000; }','if (h->bf()) @8->orf(0x2000);','if (h2->fl & 0x200) @8->fl |= 0x2000;','@8->fl |= (h->fl & 0x200) ? 0x2000 : 0;','if (h->fl & 0x200) @8->fl = @8->fl | 0x2000;']
_g2=ql1b.g; hh0=qh=None
import ql1
ql1.hh=ql1.hh.replace('if (h->fl & 0x200) @8->fl |= 0x2000;','@I@F')
def g3(c):
    x=_g2(dict(c)); x=x.replace('@I@F',c['IF'].replace('@8',c['8'])).replace('u64 d;',c['D'],1)
    i=x.index('bool eq(const V& o) const {')
    x=x[:i]+'bool ne(const V& o) const { return a != o.a || b != o.b || c != o.c || d != o.d || e != o.e; } '+x[i:]
    x=x.replace('static inline Op* fail','static inline bool eq4(const V& a, const V& b) { return a.a == b.a && a.b == b.b && a.c == b.c && a.d == b.d && a.e == b.e; }\nstatic inline bool eq5(V a, const V& b) { return a.a == b.a && a.b == b.b && a.c == b.c && a.d == b.d && a.e == b.e; }\nstatic inline Op* fail',1)
    k=x.index('struct Op {'); x=x[:k]+x[k:].replace('u32 fl;','u32 fl; void orf(u32 m) { fl |= m; }',1); return re.sub(r'(struct Fh \{[^\n]*?(?:int|u32) fl;)',r'\1 bool bf() const { return (fl & 0x200) != 0; }',x)
if __name__=='__main__':
    import bat; open('build/try/qq.cpp','w').write(bat.PRE+g3({k:v[0] for k,v in o1.items()})+'\n// as ._Z1f 00ad404c\n')
    desc(a,o1,g3,95)
