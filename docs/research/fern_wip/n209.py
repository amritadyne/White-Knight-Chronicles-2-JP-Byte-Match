import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *; import lh
O=['-O2']
a='00bb204c'; J=[]
LK='extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); }\nstruct Lk_X { int k; Lk_X(int i) : k(i) { fn_00b97664(i); } ~Lk_X() { fn_00b975e8(k); } };\n'
B='void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234"); inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\nstruct Fc_X { virtual ~Fc_X(); u32 m_r; void inc() { Lk_X l(0); if (m_r < (u32)-1) ++m_r; } };\nstruct Li_X : Fc_X { void** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_X(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_X(); };\nstruct Lc_X { Li_X* p; Lc_X(Li_X* q) : p(q) {} };\nstruct Gs_X { u32 z[4]; Lc_X cl; Li_X* cp; }; extern Gs_X g_01552cc0;\n'
F='Li_X* f_X() { Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0) { Lk_X l(0); p = (Li_X*)fn_00bc00b0(); if (p == 0) { @S p->m_c = 63; p->m_nm @N; g_01552cc0.cp = p; g_01552cc0.cp->inc(); new (&g_01552cc0.cl) Lc_X(g_01552cc0.cp); } } return p; }\n'
for thr in (0,1):
 for s in ('p = new Li_X; fn_00bb0bc8(p);','fn_00bb0bc8(p = new Li_X);'):
  for n in ('= "C"','.assign("C")'):
   for cmp in ('m_r < (u32)-1','m_r != (u32)-1'):
    for ai in (0,1):
     h=lh.H('grow',ai); l=LK
     if thr: l=l.replace('void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0();','void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void* fn_00bc00b0() throw();')
     y=h+(l+B+F).replace('@S',s).replace('@N',n).replace('m_r < (u32)-1',cmp).replace('_X','_'+a); 
     if n[0]=='=': y=y.replace('p->m_nm = "C"','p->m_nm.assign("C")') if 1 else y
     J.append((y,(thr,s,cmp,ai)))
sy='_Z10f_%sv'%a; R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
sys.exit()
C='extern "C" int fn_00b9c258(const void*, const void*, sz);\n'
C+='static inline int cr_X(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = @T; return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }\n'
C+='static inline int cs_X(const Ss& s, const Ss& q) { return cr_X(s, 0, s.m_n, q.my(), q.m_n); } static inline int cq_X(const Ss& s, const char* q) { return cr_X(s, 0, s.m_n, q, fn_00b93984(q)); }\n'
C+='struct Li_X { u32 z[6]; Ss m_nm; }; struct Lc_X { Li_X* p; Ss name() const { return p->m_nm; } bool eq(const Lc_X& o) const; };\n'
for t in ('n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n)','tc_X(s.my() + o, q, n0 < n ? n0 : n)'):
 for f in ('bool Lc_X::eq(const Lc_X& o) const { return p == o.p || (cq_X(name(), "*") != 0 && cs_X(name(), o.name()) == 0); }','bool Lc_X::eq(const Lc_X& o) const { if (p == o.p) return true; if (cq_X(name(), "*") == 0) return false; return cs_X(name(), o.name()) == 0; }'):
  for th in (0,1):
   for ai in (0,1):
    c=C.replace('@T',t)
    if th: c=c.replace('int fn_00b9c258(const void*, const void*, sz)','int fn_00b9c258(const void*, const void*, sz) throw()')
    c=c.replace('static inline int cr_X','static inline int tc_X(const char* a, const char* b, u32 n) { return n == 0 ? 0 : fn_00b9c258(a, b, n); }\nstatic inline int cr_X',1)
    J.append(((lh.H('growi',ai)+c+f+'\n').replace('_X','_'+a),(t[:8],f[-30:],th,ai)))
sy='_ZNK11Lc_%s2eqERKS_'%a; R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
