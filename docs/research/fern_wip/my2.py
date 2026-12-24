import my1; from my1 import *
F.clear()
from mam import main
import itertools as it
EX='extern "C" { void* fn_00b32654(Bf*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }\n'
VF='typedef vector float vf;\n'
END='Bf* q = c->b; q->set = false; q->cur = q->last + %d;'
# 00b01bf4 / 00b01cbc
HI=HD.replace('bool set;','bool set; int z8[12]; void* x76;').replace('inline void grow()','inline void ini() { h = b->h; } inline void st() { n = new (fn_00b3258c(b, 16)) Nd; b->nw(); } inline void grow()')
P=[];Q=[]
for gg in ('extern void* g2 __asm__("lbl_G2");\n',):
 for i in ('Bf* q = fn_00b3d44c(g, w); c->b = q; c->h = q->h;','c->b = fn_00b3d44c(g, w); c->h = c->b->h; Bf* q = c->b;','c->b = fn_00b3d44c(g, w); c->h = c->b->h;'):
  for x in ('q->x76 = fn_00b32654(q, 528);','void* t = fn_00b32654(q, 528); q->x76 = t;'):
   if 'q = ' not in i: x=x.replace('q->','c->b->').replace('(q','(c->b')
   P.append(SA+HI+EX+gg+'void f(C* c, bool w) { %s if (w) { %s fn_00b00ec4((u32)c->b->x76, g2); } c->st(); }'%(i,x))
   Q.append(SA+HI+EX+gg+'void f(C* c) { fn_00b3d670(g); %s %s fn_00b00ec4((u32)c->b->x76, g2); c->st(); }'%(i.replace(', w)',', 1)'),x))
C('00b01bf4','P1Cb',*P); C('00b01cbc','P1C',*Q)
P=[]
HV=HD+EX+VF
for v in ('struct Q4 { u32 x, y, z, w; }','struct Q4 { u32 x, y, z, w; } __attribute__((aligned(16)))'):
 for cp in ('d->x = v->x; d->y = v->y; d->z = v->z; d->w = v->w;','u32* a = (u32*)d; const u32* s = (const u32*)v; a[0] = s[0]; a[1] = s[1]; a[2] = s[2]; a[3] = s[3];'):
  for w in ('*(vf*)(p + 1) = *(vf*)d;','*(vf*)((char*)p + 16) = *(vf*)d;','((vf*)p)[1] = *(vf*)d;'):
   for st in ('p->u.i.v = 0; WW p->n = 16; p->u.i.e = i + 9; p->t = 25;','WW p->t = 25; p->n = 16; p->u.s.c = 0; p->u.s.d = 0; p->u.i.e = i + 9;','p->n = 16; WW p->u.i.e = i + 9; p->u.s.c = 0; p->u.s.d = 0; p->t = 25;','p->u.i.e = i + 9; p->t = 25; p->n = 16; p->u.s.c = 0; p->u.s.d = 0; WW'):
    P.append(SA+HV+v+';\nvoid f(C* c, u32 i, const Q4* v) { Q4* d = (Q4*)fn_00b32654(c->b, 16); %s Pk* p = (Pk*)fn_00c62684(c, 32); %s %s }'%(cp,st.replace('WW',w),END%32))
C('00b027c4','P1CjPK2Q4',*P); C('00b03420','P1CjPK2Q4',*P)
TR='struct M4 { vf a, b, c, d; }; struct M3 { vf a, b, c; };\nstatic inline void tr(M4* r, const M4* m) { vf t0 = vec_mergel(m->a, m->c), t1 = vec_mergel(m->b, m->d), t2 = vec_mergeh(m->a, m->c), t3 = vec_mergeh(m->b, m->d); ORD }\n'
O=['r->d = vec_mergel(t0, t1);','r->c = vec_mergeh(t0, t1);','r->b = vec_mergel(t2, t3);','r->a = vec_mergeh(t2, t3);']
P=[];Q=[]
for o in (O,O[::-1],O[:2][::-1]+O[2:],O[2:]+O[:2]):
 for a in ('static inline void tr','static inline void tr0'):
  t=TR.replace('ORD',' '.join(o))
  if a.endswith('0'): t=t.replace('vf t0 = vec_mergel(m->a, m->c), t1 = vec_mergel(m->b, m->d), t2 = vec_mergeh(m->a, m->c), t3 = vec_mergeh(m->b, m->d);','vf t2 = vec_mergeh(m->a, m->c), t0 = vec_mergel(m->a, m->c), t3 = vec_mergeh(m->b, m->d), t1 = vec_mergel(m->b, m->d);')
  for st in ('p->t = TT; p->n = 0; p->u.s.c = 0; p->u.s.d = 64; p->u.s.g = (u32)r;','p->n = 0; p->u.s.c = 0; p->u.s.d = 64; p->u.s.g = (u32)r; p->t = TT;'):
   P.append(SA+'#include <altivec.h>\n'+HV+t+'void f(C* c, const M4* m) { Pk* p = (Pk*)fn_00c62684(c, 16); M4* r = (M4*)fn_00b32654(c->b, 64); tr(r, m); %s %s }'%(st.replace('TT','37'),END%16))
   Q.append(SA+'#include <altivec.h>\n'+HV+t+'void f(C* c, const M4* m) { if (!c->b->fit(16)) c->grow(); Pk* p = (Pk*)c->b->get(16); M4* r = (M4*)fn_00b32654(c->b, 64); tr(r, m); %s %s }'%(st.replace('TT','36'),END%16))
C('00b03334','P1CPK2M4',*P); C('00b04fac','P1CPK2M4',*Q)
if __name__=='__main__': main()
