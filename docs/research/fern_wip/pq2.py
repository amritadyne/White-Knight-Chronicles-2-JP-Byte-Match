import pq1
from pq1 import *
o1['P']=['volatile u32* p = (volatile u32*)&t->hd; Op* x; do { x = (Op*)ld(p); o->nx = x; } while (unlikely(!cas(p, (u32)x, (u32)o)));',o1['P'][0],'volatile u32* p = (volatile u32*)&t->hd; do { o->nx = (Op*)ld(p); } while (unlikely(!cas(p, (u32)o->nx, (u32)o)));','volatile u32* p = (volatile u32*)&t->hd; Op* x; do { x = (Op*)ld(p); o->nx = x; } while (unlikely(casp(p, x, o) != x));','volatile u32* p = (volatile u32*)&t->hd; Op* x; do { x = (Op*)ld(p); o->nx = x; } while (unlikely(!casq(p, x, o)));']
n0='if (@Nn) { Bf b; if (@Uf(!fn_00ac85a8(@Nn, &b))) { fn_00adea8c("Op path too long or invalid: \'%s\'\\n", @Nn); return fail(t, o, 0x80010705); } fn_00acf114(&o->n52, &b); cp(@Np, &o->n52); } else fn_00acf114(&o->n52, 0);'
o1['N']=[p+n0.replace('@Nn',n).replace('@Np',q).replace('@Uf',u) for u in ('','unlikely') for p,n,q in (('Nm* m = &o->nm; ','m->s','m'),('','o->nm.s','&o->nm'),('','gs(&o->nm)','&o->nm'),('Nm& m = o->nm; ','m.s','&m'))]
sw='switch (Z) { case 10: case 11: case 6: case 7: case 17: o->a148 = (o->fl & 12542) | o->a148; }'
iff='if (Z == 10 || Z == 11 || Z == 6 || Z == 7 || Z == 17) o->a148 = (o->fl & 12542) | o->a148;'
fn='if (isf(&o->ty)) o->a148 = (o->fl & 12542) | o->a148;'
fn2='if (isf(e.ty)) o->a148 = (o->fl & 12542) | o->a148;'
o1['F']=[x.replace('Z',z) for x in (sw,iff) for z in ('*e.ty','o->ty')]+[fn,fn2,'int* y = &o->ty; '+iff.replace('Z','*y')]
o1['E']=['Ev e; memset(&e, 0, 64); e.k = 128; e.ty = &o->ty; e.o = o;','Ev e = {0}; e.o = o; e.ty = &o->ty; e.k = 128;','Ev e; memset(&e, 0, 64); e.o = o; e.ty = &o->ty; e.k = 128;','Ev e = {0}; e.o = o; e.k = 128; e.ty = &o->ty;','Ev e = {0}; e.k = 128; e.ty = &o->ty; e.o = o;']
i=pq1.B.index('if (o->ty != 10'); j=pq1.B.index('if (unlikely((sg.fl & 1) != 0)) fn_00ad9340')
pq1.B=(pq1.B[:i]+'@F '+pq1.B[j:]).replace('static inline void push','static inline const char* gs(Nm* n) { return n->s; }\nstatic inline bool isf(const int* p) { return (u32)(*p - 10) <= 1 || *p == 6 || *p == 7 || *p == 17; }\nstatic inline Op* casp(volatile u32* p, Op* o, Op* n) { return (Op*)casi(p, (u32)o, (u32)n); }\nstatic inline bool casq(volatile u32* p, Op* o, Op* n) { return (Op*)casi(p, (u32)o, (u32)n) == o; }\nstatic inline void push')
o1['V']=['volatile u32* p']
o1['Y']=['push(t, o); fn_00adfe40(&t->m); fn_00adfcd8(&t->s); fn_00adfd88(&t->m);','go(t, o);','push(t, o); wk(t);']
pq1.B=pq1.B.replace(o1['Y'][0],'@Y').replace('Op* f(T* t, Op* o)','static inline void wk(T* t) { fn_00adfe40(&t->m); fn_00adfcd8(&t->s); fn_00adfd88(&t->m); }\nstatic inline void go(T* t, Op* o) { push(t, o); wk(t); }\nOp* f(T* t, Op* o)')
def g2(c):
    s=pq1.B
    for k in ('GD','D','R','A','P','N','E','F','Y'): s=s.replace('@'+k,c[k]) if k!='D' else s.replace('{ @D }','{ '+c[k]+' }')
    return s
if __name__=='__main__': desc(a,o1,g2,95)
