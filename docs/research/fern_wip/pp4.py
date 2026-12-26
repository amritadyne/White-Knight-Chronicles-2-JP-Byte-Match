import pp3,pp1
from pp3 import *
pp1.B=pp1.B.replace('extern const V nv','extern V nv')
o1['V']=['e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;','a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;']; o1['X']=[c0['X']]; o1['A']=[c0['A']]
o1['C']+=['if (++t->cnt > t->mx) { t->mx = t->cnt; }','u32 c = t->cnt + 1; t->cnt = c; if (c > t->mx) t->mx = c;','t->mx = mxu(t->mx, ++t->cnt);','mxs(&t->mx, ++t->cnt);','{ u32 c = ++t->cnt; u32 m = t->mx; if (m < c) t->mx = c; }','++t->cnt; if (!(t->mx >= t->cnt)) t->mx = t->cnt;','++t->cnt; if (t->mx >= t->cnt) ; else t->mx = t->cnt;','t->mx = mxr(t->mx, ++t->cnt);']
pp1.B=pp1.B.replace('static inline void push','static inline u32 mxu(u32 a, u32 b) { return a < b ? b : a; }\nstatic inline const u32& mxr(const u32& a, const u32& b) { if (a < b) return b; return a; }\nstatic inline void mxs(u32* a, u32 b) { if (*a < b) *a = b; }\nstatic inline void push')
o1['I']=['h->sz = 0; h->z2 = 0; h->pos = 0; h->n = 0; h->fl = fl; h->v.set(&nv); h->t = t;']+o1['I']
if __name__=='__main__': desc(a,o1,gm,60)
