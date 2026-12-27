import pl2,pk8,pm3
from pl2 import *
import pclimb,sys
F.clear(); a='00ad4280'
h=pm3.H4[:pm3.H4.index('struct M {')]+'''extern "C" void* fn_00bc80a0(void*, int, u32);
struct Ev; struct T; struct Op; struct Fh; struct M { u64 z[5]; };
struct Md { u32 z0[35]; u32 n; };
struct Nm { const char* s; u32 h; }; struct V { u32 a, b, c; u64 d; u32 e; void set(const V* p) { @V } };
struct Rs { int ty; int er; };
struct Op { Op* nx; u32 z0; s64 dl; s8 pr; u8 z1[31]; u32 fl; u32 z2[3]; Rs r; Nm nm; V v; s64 a112, a120, a128; u8 z3[24]; Fh* a160; u8 z4[44]; int st; };
struct Fh { u32 z[4]; V v; Nm nm; };
typedef void (*Cb)(T*, Md*, int, Ev*);
struct Ev { u32 z[2]; Op* o; u32 z1; s64 tm; u32 z2[2]; bool on; u32 rs; Rs* ty; u32 k; u32 seq; u32 z3; int* q; Cb cb; T* cx; };
struct T { u8 z[328]; Md* md; u8 z1[36]; M m; u8 z3[32]; u32 seq; u8 z2[64]; void* w508; s64 now; u8 z4[16]; Op* act; u8 z5[8]; volatile u32 cnt; };
extern "C" { void fn_00adfe40(M*); void fn_00adfd88(M*); void fn_00ad8024(T*, Md*, int, Ev*);
static __attribute__((noinline)) bool fn_00ad0428(T* t, Op* o, s8* p, int* c, s64* n, void* x) { bool r; __asm__("" : "=r"(r) : "r"(t), "r"(o), "r"(p), "r"(c), "r"(n), "r"(x)); stub_any(); return r; } }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline bool isf(const int* p) { return (u32)(*p - 10) <= 1 || *p == 6 || *p == 7 || *p == 17; }
static inline bool isz(const Op* o) { return isf(&o->r.ty) && o->a128 == 0; }
static inline void cp(Nm* d, const Nm* n) { u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r; }
static inline void push(Op** p, Op* o) { if (@U(o != 0)) { o->nx = *p; *p = o; } }
'''
B='''void f(T* t, Op* o, Ev* e) { s64 n = tb(); if (t->now < n) t->now = n; fn_00ad0428(t, o, 0, 0, &t->now, t->w508);
@I bool c = (o->fl & 0x200) != 0; bool z = isz(o); @J push(&t->act, o);
@K
if (@X) { if (!unlikely(z)) { add(&t->cnt, 1); M* m = &t->m; fn_00adfe40(m); e->seq = t->seq++; e->on = true; e->tm = tb(); fn_00adfd88(m); return; } else { e->ty->er = 0; e->cb(t, t->md, 2, e); e->cb(t, t->md, 3, e); return; } }
e->ty->er = 0x80010708; e->cb(t, t->md, 3, e); }'''
o1=dict(V=['a = p->a; e = p->e; b = p->b; c = p->c; d = p->d;','a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;'],U=['likely','unlikely'],
 I=['e->ty = &o->r; e->ty->er = 0x80010701; e->o = o; fn_00bc80a0(e->q, 0, t->md->n * 4);','e->ty = &o->r; o->r.er = 0x80010701; e->o = o; fn_00bc80a0(e->q, 0, t->md->n * 4);','e->o = o; e->ty = &o->r; e->ty->er = 0x80010701; fn_00bc80a0(e->q, 0, t->md->n * 4);'],
 J=['e->cx = t; e->cb = fn_00ad8024;','e->cb = fn_00ad8024; e->cx = t;'],
 K=['bool g = !c; if (unlikely(c)) { if (o->st == 10 && o->a160) { Fh* h = o->a160; o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); g = true; } else if (o->st == 11) g = true; }','if (unlikely(c)) { if (o->st == 10) { Fh* h = o->a160; if (h) { o->st = 11; o->r.ty = 13; cp(&o->nm, &h->nm); o->v.set(&h->v); } } }'],
 X=['g','!c || o->st == 11'])
def g1(c):
    s=h+B
    for k in 'VUIJKX': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': 
    s=g1({k:v[0] for k,v in o1.items()}); open('build/try/pu.cpp','w').write('#include "wkc2.h"\n'+s+'\n// as ._Z1fP1TP2OpP2Ev 00ad4280\n')
    desc(a,o1,g1,70)
