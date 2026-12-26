import pp4
from pp4 import *
c0={k:v[0] for k,v in o1.items()}
P={'V':['%s = p->%s;'%(x,x) for x in 'eabcd'],'I':['h->sz = 0;','h->z2 = 0;','h->pos = 0;','h->v.set(&nv);','h->n = 0;','h->fl = fl;','h->t = t;']}
if __name__=='__main__':
    p=pclimb.climb(a,P,lambda s: gm(dict(c0,**s)),T=60,seed=4)
    b={k:' '.join(v) for k,v in p[0][1].items()}
    o9=dict(o1,V=[b['V']],I=[b['I']]); o9['C']=o1['C']+['if (likely(++t->cnt > t->mx)) t->mx = t->cnt;','t->cnt++; if (t->cnt <= t->mx) goto k_; t->mx = t->cnt; k_: ;','t->cnt++; do { if (t->cnt <= t->mx) break; t->mx = t->cnt; } while (0);','t->cnt++; mz(t);','int c = ++t->cnt; if (t->mx < (u32)c) t->mx = c;']
    o9['E']=['if (unlikely(!fn','if (!likely(fn','if (!(fn']
    pp1.B=pp1.B.replace('if (unlikely(!fn_00ac','@E_00ac').replace('Fh* f(T* t','static inline void mz(T* t) { if (t->cnt <= t->mx) return; t->mx = t->cnt; }\nFh* f(T* t')
    desc(a,o9,lambda c: gm(c).replace('@E',c['E']),45)
