import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00a41f6c'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('extern "C" u32 fn_'); J=[]
T=['if (e->a != 0 || e->c != 0) return 0; return 2;','if (e->a != 0) return 0; return e->c != 0 ? 0 : 2;','return (e->a != 0 || e->c != 0) ? 0 : 2;','if (e->a == 0) { if (e->c == 0) return 2; return 0; } return 0;','if (e->a != 0) { return 0; } if (e->c == 0) { return 2; } return 0;','int r = 2; if (e->a != 0 || e->c != 0) r = 0; return r;','if (!(e->a == 0 && e->c == 0)) return 0; return 2;','if (__builtin_expect(e->a != 0 || e->c != 0, 1)) return 0; return 2;','if (e->a) return 0; else { if (e->c) return 0; else return 2; }']
for nest in (0,1):
 for t in T:
  for and_ in (0,1):
    c='__builtin_expect(%s, 0)'
    b='if (%s) return 2; *p = 0; if (G.m_8 != 1) return 5; if (%s) return 5; if (%s) return 5; if (G.m_20 <= a) return 2; if (G.m_24 <= b) return 2; En* e = &G.m_12[b + a * G.m_24]; *p = e; %s'%(c%'!p',c%'!G.m_12',c%'!G.m_16',t)
    if nest: b='if (%s) return 2; *p = 0; if (G.m_8 == 1 && %s && %s) { if (G.m_20 > a && G.m_24 > b) { En* e = &G.m_12[b + a * G.m_24]; *p = e; %s } return 2; } return 5;'%(c%'!p','__builtin_expect(G.m_12 != 0, 1)','__builtin_expect(G.m_16 != 0, 1)',t)
    if and_: b=re.sub(r'return (\d);',r'return \1 & 1007;',b)
    J.append((x[:i]+'extern "C" u32 fn_00a41f6c(u32 a, u32 b, En** p) { %s }\n'%b,(nest,t,and_)))
sy='fn_'+a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
R=run(a,sy,J,['-O3'])
# e80fb4
a='00e80fb4'; J=[]
H='#include "wkc2.h"\nstruct Ce { u32 a; int k; }; struct Ar { Ce* d; int n; int c; }; struct Ob { u32 z[20]; Ar m_80; }; static inline int fi(const Ar& a, int k) { for (int i = 0; i < a.n; i++) { if (a.d[i].k == k) return i; } return -1; } static inline Ce* fp(const Ar& a, Ob* k) { for (int i = 0; i < a.n; i++) { Ce* c = &a.d[i]; if (c->k == (int)k) return c; } return 0; } static inline void sw(Ob*& a, Ob*& b) { Ob* t = a; a = b; b = t; }\n'
for s in ('if (a->m_80.n > b->m_80.n) { Ob* t = a; a = b; b = t; } Ob* x = a; Ob* y = b;','Ob* x = a; Ob* y = b; if (a->m_80.n > b->m_80.n) { x = b; y = a; }','if (a->m_80.n > b->m_80.n) sw(a, b); Ob* x = a; Ob* y = b;','Ob* x; Ob* y; if (a->m_80.n <= b->m_80.n) { x = a; y = b; } else { x = b; y = a; }','Ob* x = a; Ob* y = b; if (x->m_80.n > y->m_80.n) sw(x, y);'):
  for l in ('const Ar& v = x->m_80; for (int i = 0; i < v.n; i++) { if (v.d[i].k == (int)y) return (void*)v.d[i].a; } return 0;','Ce* c = fp(x->m_80, y); return c ? (void*)c->a : 0;','const Ar& v = x->m_80; int i = fi(v, (int)y); if (i >= 0) return (void*)v.d[i].a; return 0;','const Ar& v = x->m_80; for (int i = 0; i < v.n; i++) { const Ce& c = v.d[i]; if (c.k == (int)y) return (void*)c.a; } return 0;','const Ar& v = x->m_80; Ce* c = v.d; for (int i = v.n; i > 0; i--, c++) { if (c->k == (int)y) return (void*)c->a; } return 0;','const Ar& v = x->m_80; Ce* c = v.d; for (int i = 0; i < v.n; i++, c++) { if (c->k == (int)y) return (void*)c->a; } return 0;'):
    J.append((H+'void* f_%s(Ob* a, Ob* b) { %s %s }\n'%(a,s,l),(s,l)))
sy='_Z10f_%sP2ObS0_'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
