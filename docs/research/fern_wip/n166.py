import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00a544d0'; s=rd('sg_00a53f38').replace('00a53f38',a); i=s.index('u32 f_'+a); J=[]
H=s[:i]+'extern "C" u32 fn_00a49664(int);\n'
for ty in ('u32','int'):
 for e in ('if (n != 19) { u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018; } return stub_00a527d8(s, v, 0);','u32 r; if (n != 19) { r = stub_00a527d8(s, 1, 0); if (r == 0) r = 52018; } else r = stub_00a527d8(s, v, 0); return r;','if (n == 19) return stub_00a527d8(s, v, 0); u32 r = stub_00a527d8(s, 1, 0); if (r) return r; return 52018;','u32 r; if (n == 19) r = stub_00a527d8(s, v, 0); else { r = stub_00a527d8(s, 1, 0); if (r == 0) r = 52018; } return r;'):
  for d in ('u16 a; u8 b;','u8 b; u16 a;'):
    J.append((H.replace('u32 fn_00a49664',ty+' fn_00a49664')+'u32 f_%s(Sy_%s* s, int, const u8* p, int n) { if (!stub_00a5265c(s->m_120)) return 52013; %s fn_00a40130(p, &b); %s v = fn_00a49664(b); fn_00a401d8(p + 1, &a); s->m_116 = a; fn_00a3cfac(&s->m_108, p + 3); %s }\n'%(a,a,d,ty,e),(ty,e,d)))
sy='_Z10f_%sP11Sy_%siPKhi'%(a,a); R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='01013e88'; J=[]
for c in ('u16 id = a->e[i].id; if (id != 0xffff) o->v6(id, c);','if (a->e[i].id != 0xffff) o->v6(a->e[i].id, c);','const El& x = a->e[i]; if (x.id != 0xffff) o->v6(x.id, c);'):
 for it in ('int','u16','u32','unsigned int'):
  for rt in (0,1,2):
   for body in ('a->n = 0; r->b = 0;',):
    t='#include "wkc2.h"\nstruct El { u8 a, b; u16 id; }; struct A { El e[8]; u8 y; u8 n; u8 z[30]; El f[2]; }; struct Rs { u8 a, b, m_2; }; struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(%s id, void* c); };\n'%it
    t+='extern "C" void* fn_01013e88(Rs* r, A* a, Ob* o, void* c) { for (int i = 0; i < a->n; i++) { %s } a->n = 0; r->m_2 = 0; return %s; }\n'%(c,['a->f','a + 1','(void*)((u32)a + 64)'][rt])
    J.append((t,(c,it,rt)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
a='00cf3c40'; s=open('src/game/hkt_b_ct3.cpp').read(); s=s[:s.index('extern void* tab_00cf34c0')].replace('allocateChunk(n, 27)','allocateChunk(n, 22)'); J=[]
for f in ('int n = 0; while (*p) { p++; n++; } return n;','int n = 0; while (p[n]) n++; return n;'):
  for r in ('B_X','hkReferencedObject'):
    J.append((s+('extern void* tab_X[];\nstatic inline int cnt_X(void** p) { %s }\nextern "C" void mtx_X(void* p, void* q) __asm__("fn_01056a94"); struct Mp_X { int a[4]; Mp_X(void* p) __asm__("fn_01056a94"); }; struct B_X : hkReferencedObject { hkArray<void*> m_8; Mp_X m_20; B_X() : m_8(tab_X, cnt_X(tab_X), cnt_X(tab_X)), m_20(this) {} virtual ~B_X(); };\n%s* f_X() { return new B_X; }\n'%(f,r)).replace('X',a),(f,r)))
sy='_Z10f_%sv'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
