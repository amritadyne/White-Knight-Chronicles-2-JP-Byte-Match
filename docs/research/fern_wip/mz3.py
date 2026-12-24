import sys,re
import my9; from my9 import *
F.clear()
from mam import main
HC=HD.replace('int z;','u32 z;').replace('struct C { Bf* b; u32 h; Nd* n;','struct C { Bf* b; u32 h; Nd* n; u32 xc; u32 x10; inline u32 cnt(u32 k) const { return k * b->room() / b->z; }').replace('bool set;','bool set; inline u32 room() const { return cap - cur; }')+'#define TRAP __asm__ volatile("tw 31,1,1")\nextern "C" void* fn_00b32654(Bf*, u32);\nstatic inline u32 mn(u32 a, u32 b) { return a < b ? a : b; }\n'
P=[]
for den in ('a * 16 + 296 + (b * 4 >> 8)','a * 16 + 296 + b * 4 / 256','(b * 4 >> 8) + (a * 16 + 296)','a * 16 + 296 + ((b >> 6) & 0xffffff)'):
 for k in ('c->x10 / (%s) / 2'%den,'(c->x10 / (%s)) >> 1'%den):
  for s in ('u32 s = c->b->room() * n / m; if (s < n * 2) TRAP; ','u32 s = n * c->b->room() / m; if (s < n * 2) TRAP; ','u32 s = n * c->b->room() / m; if (!(s >= n * 2)) TRAP; '):
   for r in ('return fn_00b32654(c->b, s > n * 2 ? n * 2 : s);','return fn_00b32654(c->b, mn(s, n * 2));','return fn_00b32654(c->b, mn(n * 2, s));'):
    P.append(SA+HC+'void* f(C* c, u32 n, u32 a, u32 b) { u32 k = %s; u32 m = c->cnt(k); if (m < n) { c->grow(); m = c->cnt(k); if (n > m) TRAP; } %s %s }'%(k,s,r))
C('00b01d88','P1Cjjj',*P)
X4='struct Lo { u32 a, b; short c, d; }; struct Tt; struct Xx { u32 a, b; };\nextern "C" { void* fn_00b5c824(Tt*, const Xx*); void* fn_00b5ccec(Tt*, const Xx*); void fn_00b5ccb4(Tt*, const Xx*, Lo*); void fn_00b5d9c0(void*, void*); void fn_00b5c788(void*, void*); }\n'
P=[]
for h1 in ('p->t = 16; p->n = 16; p->u.i.v = 0;','p->n = 16; p->t = 16; p->u.i.v = 0;'):
 for h2 in ('p->t = 18; p->n = 16; p->u.i.v = 0;','p->u.i.v = 0; p->n = 16; p->t = 18;'):
  for l in ('p->u.s.d = l.d; p->u.s.g = l.b; p->u.s.e = l.a; p->u.s.c = l.c; p->n = 0; p->t = 2;','p->u.s.e = l.a; p->u.s.g = l.b; p->u.s.c = l.c; p->u.s.d = l.d; p->t = 2; p->n = 0;'):
   for w in (0,1,2):
    A='void* a = fn_00b5c824(t, x); void* b = fn_00b5ccec(t, x); if (a && b) { Pk* p = (Pk*)fn_00c62684(c, 64); %s fn_00b5d9c0(a, p + 1); p += 2; %s fn_00b5c788(b, p + 1); Bf* q = c->b; q->set = false; q->cur = q->last + 64; }'%(h1,h2)
    B='fn_00b5ccb4(t, x, &l); Pk* p = (Pk*)fn_00c62684(c, 16); %s Bf* q = c->b; q->set = false; q->cur = q->last + 16;'%l
    if w==0: s='void f(C* c, Tt* t, const Xx* x) { Lo l; if (x->b == 0) { %s } else { %s } }'%(A,B)
    if w==1: s='static inline void g1(C* c, Tt* t, const Xx* x) { %s }\nstatic inline void g2(C* c, Tt* t, const Xx* x) { Lo l; %s }\nvoid f(C* c, Tt* t, const Xx* x) { if (x->b == 0) g1(c, t, x); else g2(c, t, x); }'%(A,B)
    if w==2: s='static inline void g1(C* c, Tt* t, const Xx* x) { %s }\nvoid f(C* c, Tt* t, const Xx* x) { if (x->b == 0) { g1(c, t, x); return; } Lo l; %s }'%(A,B)
    P.append(SA+HV+X4+s)
C('00b02e4c','P1CP2TtPK2Xx',*P)
if __name__=='__main__': main()
