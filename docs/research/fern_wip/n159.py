import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a in ('00d173d8','00d174d8'):
  s=rd('hk3_00d17338').replace('00d17338',a); i=s.index('struct Mp_%s;'%a); J=[]
  for c in ('void c(const Mp_X&);',):
   for l in ('r(p);','for (int i = 0; p[i].a; i++) { S(m_44, p[i].a, p[i].b); S(m_60, p[i].b, p[i].a); }'):
    for sg in ('Mp_X(const void* p) { fn_01056a94(*this, p); }',):
     for z in ('Zz_X m_32;','hkArray_X<int> m_32;'):
      t='''struct Mp_X; extern "C" void fn_01056a84(Mp_X& m, const char* k, const char* v); extern "C" void fn_01056a94(Mp_X& m, const void* p); extern "C" void fn_00cee8ac(void*, const void*);
#define S fn_01056a84
struct Mp_X { u32 a[4]; SG }; struct Ba_X { virtual void v0(); u32 z[7]; Ba_X(const void* q) { fn_00cee8ac(this, q); } }; struct BR_X : Ba_X { ZM Mp_X m_44, m_60; void r(const Pr_X* p) { if (p) { for (int i = 0; p[i].a; i++) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); } } } BR_X(const Pr_X* p, const void* q); virtual void v0(); };
BR_X::BR_X(const Pr_X* p, const void* q) : Ba_X(q), m_44(p), m_60(p) { LL }
'''.replace('SG',sg).replace('ZM',z).replace('LL',l).replace('X',a)
      if l[0]=='f' : t=t.replace('{ for (int i','{ if (p) for (int i') if 0 else t.replace('m_60(p) { for','m_60(p) { if (p) for')
      J.append((s[:i]+t,(l[:9],z)))
  sy='_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00aa9c3c'; J=[]
for f in ('int i; for (i = 0; i < G.m_12; i++) if (G.m_4[i].id == t) break;','int i; for (i = 0; i < G.m_12 && G.m_4[i].id != t; i++) ;'):
 pass
s=rd('sg_00aab074'); i=s.index('static inline Dv')
for n in ('Rc_00aab074* r = fi(); if (r->m_12 > 0) { r->m_12--; return 1; } LOG return 0;','Rc_00aab074* r = fi(); if (r->m_12 <= 0) { LOG return 0; } r->m_12--; return 1;'):
 J.append((s[:i].replace('u32 a; Rc','u32 a; Rc')+'extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern u32 g_014324b0_[]; extern "C" int fn_00ab5c10(u32, const char*, int, const char*, ...);\nint f_00aa9c3c() { %s }\n'%n.replace('LOG','if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 269, "\'%sPopContext\' context stack underflow\\n", g_014324b0_[0]);'),n))
sy='_Z10f_%sv'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='00ee0178'; J=[]
for loop in ('int n = v.n; for (int i = n - k; i < v.n; i++)','for (int i = v.n - k; i < v.n; i++)'):
 for c in ('E& e = v.d[i]; const Sh* s = *(const Sh**)((u32)(e.a->m_48 + 1)); u8 q = s->t; if (q == 5 || q == 4 || e.b->t == 5 || e.b->t == 4)','E& e = v.d[i]; if (e.a->m_48[1]->t == 5 || e.a->m_48[1]->t == 4 || e.b->t == 5 || e.b->t == 4)','Ob* o = v.d[i].a; const Sh* s = o->m_48[1]; if (s->t == 5 || s->t == 4 || v.d[i].b->t == 5 || v.d[i].b->t == 4)','E& e = v.d[i]; const Sh* s = e.a->m_48[1]; const Sh* u = e.b; if (is(s) || is(u))','if (is(v.d[i].a->m_48[1]) || is(v.d[i].b))','if (is2(&v.d[i]))'):
  for sw in ('E t = v.d[i]; v.d[i] = v.d[m]; v.d[m] = t; m++;','sw(v.d[i], v.d[m]); m++;','sw(v.d[i], v.d[m++]);','sw(v.d[m++], v.d[i]);','sw(v.d[m], v.d[i]); m++;'):
   J.append(('''#include "wkc2.h"
struct Sh { char z[232]; u8 t; }; struct Ob { char z[48]; Sh** m_48; }; struct E { Ob* a; Sh* b; float f; }; struct Ar { E* d; int n; int c; };
static inline bool is(const Sh* s) { return s->t == 5 || s->t == 4; } static inline bool is2(E* e) { return is(e->a->m_48[1]) || is(e->b); } static inline void sw(E& a, E& b) { E t = a; a = b; b = t; }
extern "C" void fn_00ee0178(Ar& v, int& m, int k) { %s { %s { %s } } }
'''%(loop,c,sw),(loop[:9],c,sw)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
