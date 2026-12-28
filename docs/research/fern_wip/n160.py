import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
for a in ('00d173d8','00d174d8'):
  s=rd('hk3_00d17338').replace('00d17338',a); i=s.index('struct Mp_%s;'%a); J=[]
  for l in ('r(p);','if (p) for (int i = 0; p[i].a; i++) { S(m_44, p[i].a, p[i].b); S(m_60, p[i].b, p[i].a); }'):
     for z in ('hkArray_X<int> m_32;',):
      for vc in ('','virtual ~Ba_X(); '):
       t='''struct Mp_X; extern "C" void fn_01056a84(Mp_X& m, const char* k, const char* v); 
#define S fn_01056a84
struct Mp_X { u32 a[4]; Mp_X(const void* p) __asm__("fn_01056a94"); }; struct Ba_X { VC virtual void v0(); u32 z[7]; Ba_X(const void* q) __asm__("fn_00cee8ac"); }; struct BR_X : Ba_X { ZM Mp_X m_44, m_60; void r(const Pr_X* p) { if (p) { for (int i = 0; p[i].a; i++) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); } } } BR_X(const Pr_X* p, const void* q); virtual void v0(); };
BR_X::BR_X(const Pr_X* p, const void* q) : Ba_X(q), m_44(p), m_60(p) { LL }
'''.replace('VC',vc).replace('ZM',z).replace('LL',l).replace('X',a)
       J.append((s[:i]+t,(l[:9],z,vc)))
  sy='_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00aa9c3c'; J=[]
s=rd('sg_00aab074'); i=s.index('static inline Rc'); G='g_0153abd0_'
F=['int t = fn_00aacba8(); for (int i = 0; i < G.m_12; i++) if (G.m_4[i].id == t) return &G.m_4[i]; return &G.m_4[G.m_12];',
'int t = fn_00aacba8(); if (G.m_8 > 0) { for (int i = 0; i < G.m_12; i++) if (G.m_4[i].id == t) return &G.m_4[i]; } return &G.m_4[G.m_12];',
'int t = fn_00aacba8(); int i = 0; if (G.m_8 > 0) { Rc_00aab074* r = G.m_4; do { if (r->id == t) return r; r++; } while (++i < G.m_12); } return &G.m_4[G.m_12];',
'int t = fn_00aacba8(); int n = G.m_8; for (int i = 0; i < n; i++) if (G.m_4[i].id == t) return &G.m_4[i]; return &G.m_4[G.m_12];',
'int t = fn_00aacba8(); for (int i = 0; i < G.m_8; i++) { Rc_00aab074* r = &G.m_4[i]; if (r->id == t) return r; } return &G.m_4[G.m_12];',
'int t = fn_00aacba8(); int n = G.m_12; for (int i = 0; i < G.m_8; i++) { if (G.m_4[i].id == t) return &G.m_4[i]; } return &G.m_4[n];']
for f in F:
 for n in ('Rc_00aab074* r = fi(); if (r->m_12 > 0) { r->m_12--; return 1; } LOG return 0;','Rc_00aab074* r = fi(); if (r->m_12 <= 0) { LOG return 0; } r->m_12--; return 1;','Rc_00aab074& r = *fi(); int k = r.m_12; if (k <= 0) { LOG return 0; } r.m_12 = k - 1; return 1;'):
  J.append((s[:i]+'static inline Rc_00aab074* fi() { %s }\n'%f.replace('G.',G+'.')+'extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern u32 g_014324b0_[]; extern "C" int fn_00ab5c10(u32, const char*, int, const char*, ...);\nint f_00aa9c3c() { %s }\n'%n.replace('LOG','if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 269, "\'%sPopContext\' context stack underflow\\n", g_014324b0_[0]);'),(f,n)))
sy='_Z10f_%sv'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='00ee0178'; J=[]
for loop in ('int n = v.n; for (int i = n - k; i < v.n; i++)','for (int i = v.n - k; i < v.n; i++)','int i = v.n - k; while (i < v.n)'):
 for c in ('E& e = v.d[i]; if (e.a->g(1)->ty() == 5 || e.a->g(1)->ty() == 4 || e.b->ty() == 5 || e.b->ty() == 4)','E& e = v.d[i]; const Sh* s = e.a->g(1); if (s->ty() == 5 || s->ty() == 4 || e.b->ty() == 5 || e.b->ty() == 4)','E& e = v.d[i]; const Sh* s = e.a->g(1); const Sh* u = e.b; if (is(s) || is(u))','if (is(v.d[i].a->g(1)) || is(v.d[i].b))','E& e = v.d[i]; if (e.a->g(1)->q5() || e.a->g(1)->q4() || e.b->q5() || e.b->q4())','E& e = v.d[i]; const Sh* s = e.a->g(1); if (s->q5() || s->q4() || e.b->q5() || e.b->q4())'):
  for sw in ('E t = v.d[i]; v.d[i] = v.d[m]; v.d[m] = t; m++;','sw(v.d[i], v.d[m]); m++;','sw(v.d[i], v.d[m++]);','sw(v.d[m++], v.d[i]);','sw(v.d[m], v.d[i]); m++;','E t = v.d[m]; v.d[m] = v.d[i]; v.d[i] = t; m++;','int q = m++; sw(v.d[q], v.d[i]);','int q = m++; sw(v.d[i], v.d[q]);'):
   J.append(('''#include "wkc2.h"
struct Sh { char z[232]; u8 t; int ty() const { return t; } bool q5() const { return t == 5; } bool q4() const { return t == 4; } }; struct Ob { char z[48]; Sh** m_48; Sh* const& g(int i) const { return m_48[i]; } }; struct E { Ob* a; Sh* b; float f; }; struct Ar { E* d; int n; int c; };
static inline bool is(const Sh* s) { return s->ty() == 5 || s->ty() == 4; } static inline void sw(E& a, E& b) { E t = a; a = b; b = t; }
extern "C" void fn_00ee0178(Ar& v, int& m, int k) { %s { %s { %s } %s } }
'''%(loop,c,sw,'i++;' if 'while' in loop else ''),(loop[:9],c,sw)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
