import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00cf3c40'; x=open(S+'/x9_%s.cpp'%a).read()
W='struct Wp_X { void* p; Wp_X(const void* q) : p((void*)q) {} }; '.replace('X',a)
y=x.replace('struct Mp_%s {'%a,W+'struct Mp_%s {'%a).replace('Mp_%s(void* p) __asm__'%a,'Mp_%s(Wp_%s p) __asm__'%(a,a))
sy='_Z10f_%sv'%a; J=[(y,0)]; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
for a in ('00d173d8','00d174d8'):
  x=open(S+'/x9_00d174d8.cpp').read().replace('00d174d8',a); W2=W.replace('00cf3c40',a); J=[]
  y=re.sub(r'struct Mp_%s \{ u32 a\[4\]; Mp_%s\([^)]*\)'%(a,a),W2+'struct Mp_%s { u32 a[4]; Mp_%s(Wp_%s p)'%(a,a,a),x); assert y!=x
  for l in ('r(p);','if (p) for (int i = 0; p[i].a; i++) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); }'):
    J.append((y.replace('{ r(p); }','{ %s }'%l),l))
  sy='_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00a544d0'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
y=x.replace('int, int) {','u32, int) {') ; J=[(x,0),(y,1),(x.replace('u32 fn_00a49664','int fn_00a49664').replace('u32 v = ','int v = '),2)]
sy='_Z10f_%sP11Sy_%siPKhi'%(a,a); R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='01013e88'; J=[]
for c in ('u16 id = a->e[i].id; if (id != 0xffff) o->v6(id, c);','if (a->e[i].id != 0xffff) o->v6(a->e[i].id, c);','if (a->g(i) != 0xffff) o->v6(a->g(i), c);'):
 for it in ('int','u16','u32'):
  for n in ('a->n','a->gn()'):
   for ps in ('A* a, Ob* o, void* c','A* a, Ob* o, void*& c','const A* a, Ob* o, void* c'):
    t='#include "wkc2.h"\nstruct El { u8 a, b; u16 id; }; struct A { El e[8]; u8 y; u8 n; u8 z[30]; El f[2]; int gn() const { return n; } u16 g(int i) const { return e[i].id; } }; struct Rs { u8 a, b, m_2; }; struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(%s id, void* c); };\nstatic inline void go(%s) { for (int i = 0; i < %s; i++) { %s } }\n'%(it,ps,n,c)
    t+='extern "C" void* fn_01013e88(Rs* r, A* a, Ob* o, void* c) { go(a, o, c); a->n = 0; r->m_2 = 0; return a->f; }\n'
    J.append((t,(c,it,n,ps)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
