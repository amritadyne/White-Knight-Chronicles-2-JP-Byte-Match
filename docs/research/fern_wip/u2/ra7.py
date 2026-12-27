import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
VT=lambda n:' '.join('virtual void v%d();'%i for i in range(n))
VEC='template <class T> struct Vc { u32 c, n; T* d; T* begin() { return d; } T* end() { return d + n; } u32 size() { return n; } T* end2() { return begin() + size(); } };\n'
h='#include "wkc2.h"\nextern "C" int fn_00bc97a0(const char*, const char*);\n'+VEC+'struct Nn { %s virtual Nn* fd(const char* s); u32 z[2]; const char* m_12; }; struct Tt : Nn { char y[208]; Vc<Nn*> m_224; };\n'%VT(9)
V=[]
EQ=['static inline bool eq(const char* a, const char* b) { if (!a) return !b; if (!b) return false; return fn_00bc97a0(a, b) == 0; }\n','static inline bool eq(const char* a, const char* b) { if (a) return b && fn_00bc97a0(a, b) == 0; return !b; }\n','static inline bool eq(const char* a, const char* b) { if (a) { if (b) return fn_00bc97a0(a, b) == 0; return false; } return b == 0; }\n','static inline bool eq(const char* a, const char* b) { if (!a && !b) return true; if (!a || !b) return false; return fn_00bc97a0(a, b) == 0; }\n']
MB='static inline Nn* me(Nn* t, const char* s) { if (eq(t->m_12, s)) return t; return 0; }\nstatic inline Nn* mb(Nn* t, const char* s) { return eq(t->m_12, s) ? t : 0; }\nstatic inline bool mc(Nn* t, const char* s) { return eq(t->m_12, s); }\n'
LP=['V_ Nn** e = v.begin(); Nn** n = v.%s(); while (e != n) { r = (*e++)->fd(s); if (r) break; }','V_ Nn** e = v.begin(); Nn** n = v.%s(); for (; e != n; ++e) { r = (*e)->fd(s); if (r) break; }','V_ Nn** e = v.begin(); Nn** n = v.%s(); for (; e != n && !r; ++e) { r = (*e)->fd(s); }','V_ for (Nn** e = v.begin(), **n = v.%s(); e != n; ++e) { r = (*e)->fd(s); if (r) return r; }']
for e in EQ:
 for lp in LP:
  for en in ('end','end2'):
   l=(lp%en).replace('V_','Vc<Nn*>& v = t->m_224;')
   for w in ('Nn* r = t; if (!eq(t->m_12, s)) { r = 0; L } return r;','Nn* r = eq(t->m_12, s) ? t : 0; if (!r) { L } return r;','Nn* r = me(t, s); if (!r) { L } return r;','Nn* r = me(t, s); if (r) return r; L return r;','Nn* r = mb(t, s); if (r) return r; L return r;','Nn* r = t; if (mc(t, s)) return r; r = 0; L return r;','Nn* r; if (mc(t, s)) r = t; else { r = 0; L } return r;','Nn* r = 0; if (mc(t, s)) r = t; else { L } return r;'):
    V.append(h+e+MB+'Nn* f(Tt* t, const char* s) { '+w.replace('L',l)+' }\n// as ._Z1fP2TtPKc 00b69814\n')
go('00b69814',V)
