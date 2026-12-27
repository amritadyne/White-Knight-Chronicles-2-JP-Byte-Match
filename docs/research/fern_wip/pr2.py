import pr1
from pr1 import *
pr1.h=pr1.h.replace('struct Op { u32 z[16]; int ty; int er; Nm nm; V v;','struct P { int ty; int er; Nm nm; V v; }; struct Op { u32 z[16]; P p;')
i=pr1.h.index('static inline bool same'); j=pr1.h.index('static inline s64 mn')
pr1.h=pr1.h[:i]+'''static inline bool nmq(const Nm& a, const Nm& b) { return a.s && b.s && fn_00bc97a0(a.s, b.s) == 0; }
static inline bool same(const P* a, const P* b) { @S }
static inline bool samr(const P& a, const P& b) { @R }
static inline bool samo(const Op* x, const Op* y) { const P* a = &x->p; const P* b = &y->p; @S }
'''+pr1.h[j:]
pr1.h=pr1.h.replace('if (a == b) return 0;','@H')
o1['H']=['if ((u32)a == (u32)b) return 0;','if ((int)a == (int)b) return 0;','if (b == a) return 0;','u32 ia = (u32)a, ib = (u32)b; if (ib == ia) return 0;','if ((u32)b == (u32)a) return 0;']
o1['G']=['if (!isr(&a->p.ty) || a->a128 == 0 || !isr(&b->p.ty) || !same(&a->p, &b->p)) return 0;','P* p = &a->p; if (!isr(&p->ty) || a->a128 == 0) return 0; P* q = &b->p; if (!isr(&q->ty) || !same(p, q)) return 0;','if (!isr(&a->p.ty) || a->a128 == 0 || !isr(&b->p.ty) || !samr(a->p, b->p)) return 0;','if (!isr(&a->p.ty) || a->a128 == 0 || !isr(&b->p.ty) || !samo(a, b)) return 0;','if (!isr(&a->p.ty)) return 0; if (a->a128 == 0) return 0; if (!isr(&b->p.ty)) return 0; if (!same(&a->p, &b->p)) return 0;','if ((a->p.ty != 10 && a->p.ty != 6) || a->a128 == 0 || (b->p.ty != 10 && b->p.ty != 6) || !same(&a->p, &b->p)) return 0;']
o1['S']=['if (!%s && %s) return true; return %s;'%(x,y,z) for x in ('nv.eq(a->v)','a->v.eq(nv)') for y in ('b->v.eq(a->v)','a->v.eq(b->v)') for z in ('nmq(a->nm, b->nm)','a->nm.s && b->nm.s && fn_00bc97a0(a->nm.s, b->nm.s) == 0')]
o1['R']=['return (!nv.eq(a.v) && b.v.eq(a.v)) || nmq(a.nm, b.nm);']
o1['K']=['s64 x = b->a184; s64 y = a->a112; s64 e = x + b->a168; char* s = b->a192; char* d = a->a144;','s64 y = a->a112; s64 x = b->a184; s64 e = b->a168 + x; char* d = a->a144; char* s = b->a192;','s64 x = b->a184; s64 e = x + b->a168; s64 y = a->a112; char* s = b->a192; char* d = a->a144;']
o1['X3']=['s64 z = y + a->a128; if (z > x && z < e)','if (y + a->a128 > x && y + a->a128 < e)','if (e > y + a->a128 && x < y + a->a128)']
def g2(c):
    s=pr1.h.replace('@B',body).replace(o1['K'][0],c['K']).replace(o1['X3'][1],c['X3']).replace('@1',c['X1']).replace('@2',c['X2']).replace('@NV',c['NV'])
    for k in 'QMTSNGHR': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,o1,g2,95)
