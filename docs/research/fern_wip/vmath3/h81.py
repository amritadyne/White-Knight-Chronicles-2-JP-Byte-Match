from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
for i,b in enumerate(['M* m = &a->p->m; if (m->n) { fn_001cfc48(m, a->x, a->y); return 1; } return 0;','M* m = &a->p->m; if (!m->n) return 0; fn_001cfc48(m, a->x, a->y); return 1;','return a->p->m.f(a->x, a->y);','return a->p->m.g(a->x, a->y);','M* m = &a->p->m; int r = 0; if (m->n) { fn_001cfc48(m, a->x, a->y); r = 1; } return r;']):
  for rt in ('int','bool'):
    T[str(i)+rt]=W+E+'struct M; int fn_001cfc48(M*, u32, u32); }\nstruct M { char p[1776]; u32 n; inline RT f(u32 x, u32 y) { if (n) { fn_001cfc48(this, x, y); return 1; } return 0; } inline RT g(u32 x, u32 y) { if (!n) return 0; fn_001cfc48(this, x, y); return 1; } };\nstruct P { char q[4728]; M m; };\nstruct A { P* p; char q[20]; u32 x, y; };\nextern "C" RT fn_001c9d78(A* a) { '.replace('RT',rt)+b+' }\n'
sv(0x1c9d78,T,3)
T={}
for pt in ('bool','u32','int'):
 for i,(x,y) in enumerate([('t->n > 6','a->n > 1'),('t->n > 6 ? 1 : 0','a->n > 1 ? 1 : 0'),('big(t)','two(a)'),('big2(t)','two2(a)'),('(t->n <= 6 ? 0 : 1)','(a->n <= 1 ? 0 : 1)'),('!(t->n <= 6)','!(a->n <= 1)')]):
  for dc in ('K* k = a->k; u32 v = b->v; U* t = fn_006ab988(k); ','K* k = a->k; u32 v = b->v; '):
   for w in ('int one','bool one'):
    B=dc+f'fn_0004dfc8(&k->s, v, 1046, 1, {x}); fn_0004dfc8(&k->s, v, 1041, 1, {y});'
    if 'U* t' not in dc: B=B.replace('t->n','fn_006ab988(k)->n').replace('(t)','(fn_006ab988(k))')
    T[pt[:2]+str(i)+str(len(dc))+w[0]]=W+E+'struct S { u8 x; }; struct U { char p[11702]; u16 n; }; struct K { char p[1000]; S s; }; struct A { char p[36]; K* k; char q[5496]; u16 n; }; struct B { char p[404]; u32 v; };\nvoid fn_0004dfc8(S*, u32, int, '+w[:-4]+', '+pt+');\nU* fn_006ab988(K*);\nstatic inline bool big(U* t) { return t->n > 6; }\nstatic inline bool two(A* t) { return t->n > 1; }\nstatic inline bool big2(U* t) { if (t->n > 6) return true; return false; }\nstatic inline bool two2(A* t) { if (t->n > 1) return true; return false; }\nvoid fn_00710670(A* a, B* b) { '+B+' }\n}\n'
sv(0x710670,T,3)
T={}
for i,l in enumerate(['for (int i = 0; i < 32; i++) a->s[i] = 0; fn_00077d04(a->s, b, 32);','char* p = a->s; for (int i = 0; i < 32; i++) p[i] = 0; fn_00077d04(p, b, 32);','char* p = a->s; for (int i = 0; i < 32; i++) *p++ = 0; fn_00077d04(a->s, b, 32);','a->clr(); fn_00077d04(a->s, b, 32);','a->n.clr(); fn_00077d04(a->n.s, b, 32);','a->n.set(b);']):
  for w in ('if (b) { %s }','if (!b) return; %s','if (b == 0) return; %s'):
   for ty in ('char','u8','s8'):
    t='struct N { char s[32]; inline void clr() { for (int i = 0; i < 32; i++) s[i] = 0; } inline void set(const char* b) { clr(); fn_00077d04(s, b, 32); } };\nstruct A { char p[28]; union { char s[32]; N n; }; inline void clr() { for (int i = 0; i < 32; i++) s[i] = 0; } };\n'
    T[str(i)+w[3:5]+w[-9:-7]+ty]=W+E+'char* fn_00077d04(char*, const char*, int);\n'.replace('char',ty)+t.replace('char',ty)+'void fn_003f5cdc(A* a, const '+ty+'* b) { '+w%l.replace('char',ty)+' }\n}\n'
sv(0x3f5cdc,T,3)
