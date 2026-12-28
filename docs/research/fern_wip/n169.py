import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a in ('00d173d8','00d174d8'):
  x=open(S+'/x9_%s.cpp'%a).read(); J=[]
  for l in ('if (p) { while (p->a) { S(m_44, p->a, p->b); S(m_60, p->b, p->a); p++; } }','if (p) { while (p->a) { S(m_44, p->a, p->b); S(m_60, p->b, p->a); ++p; } }','if (p) { for (; p->a; p++) { S(m_44, p->a, p->b); S(m_60, p->b, p->a); } }','while (p && p->a) { S(m_44, p->a, p->b); S(m_60, p->b, p->a); p++; }','if (p) for (const Pr_X* q = p; q->a; q++) { S(m_44, q->a, q->b); S(m_60, q->b, q->a); }','if (p) for (int i = 0; p[i].a != 0; ++i) { S(m_44, p[i].a, p[i].b); S(m_60, p[i].b, p[i].a); }','if (p) for (int i = 0; p[i].a != 0; ++i) { const Pr_X& q = p[i]; S(m_44, q.a, q.b); S(m_60, q.b, q.a); }','if (p) { int i = 0; while (p[i].a) { S(m_44, p[i].a, p[i].b); S(m_60, p[i].b, p[i].a); i++; } }','if (p != 0) { const Pr_X* q = p; while (q->a != 0) { S(m_44, q->a, q->b); S(m_60, q->b, q->a); q++; } }'):
   for pre in (0,1):
    y=re.sub(r'\{ r\(p\); \}|\{ if \(p\) for[^\n]*\}$','{ '+l.replace('S(','fn_01056a84(').replace('_X','_'+a)+' }',x,flags=re.M) if not pre else re.sub(r'void r\(const Pr_\w+\* p\) \{.*?\} \} \}','void r(const Pr_%s* p) { %s }'%(a,l.replace('S(','fn_01056a84(').replace('_X','_'+a)),x)
    J.append((y,(l,pre)))
  sy='_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='01013e88'; J=[]
for c in ('u16 id = a->e[i].id; if (id != 0xffff) o->v6(id, c);','if (a->e[i].id != 0xffff) o->v6(a->e[i].id, c);','if (a->g(i) != 0xffff) o->v6(a->g(i), c);','int id = a->e[i].id; if (id != 0xffff) o->v6(id, c);'):
 for lp in ('for (int i = 0; i < a->n; i++) { C }','int i = 0; while (i < a->n) { C i++; }','if (a->n > 0) { int i = 0; do { C i++; } while (i < a->n); }','if (a->gn() > 0) { int i = 0; do { C i++; } while (i < a->gn()); }'):
  for w in ('u8','s8b'):
   for ps in ('A* a, Ob* o, void* c',):
    t='#include "wkc2.h"\nstruct El { u8 a, b; u16 id; }; struct A { El e[8]; u8 y; UN z[30]; El f[2]; int gn() const { return n; } u16 g(int i) const { return e[i].id; } }; struct Rs { u8 a, b, m_2; }; struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(u16 id, void* c); };\nstatic inline void go(%s) { %s }\n'%(ps,lp.replace('C',c))
    t=t.replace('UN','u8 n; u8' if w=='u8' else 'volatile u8 n; u8')
    t+='extern "C" void* fn_01013e88(Rs* r, A* a, Ob* o, void* c) { go(a, o, c); a->n = 0; r->m_2 = 0; return a->f; }\n'
    J.append((t,(c,lp,w)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
