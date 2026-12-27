from rf1 import *
h='''#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_00b2f4a0(Sb*); extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* p; Rf() : p(0) {} ~Rf() { if (p) { fn_00b2f4a0(p); p = 0; } } u32 sz() const { return GSZ; } Rf& operator=(const Rf& o) { if (this != &o) { if (p) { fn_00b2f4a0(p); p = 0; } p = o.p; if (p) p->ad(); } return *this; } };
struct Rg { TB cur, beg; u32 end; void set(u32 b, u32 e) { SET } u32 gb() const { return GB; } };
struct Bs { Rg g; u32 m_12; Rf r; void st(const Rf& s, u32 off, u32 n); Bs(const Rf& s, u32 off, u32 n); };
'''
V=[];W=[]
IN=['u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { TW return; } r = s; g.set(off, e); m_12 = g.gb(); }',
'u32 z = s.sz(); if (z <= off) return; if (!n) n = z - off; if (z < n + off) { TW return; } r = s; g.set(off, n + off); m_12 = g.gb();',
'u32 z = s.sz(); if (off < z) { if (n == 0) n = z - off; u32 e = n + off; if (z >= e) { r = s; g.set(off, e); m_12 = g.gb(); } else TW }']
for i in IN:
 for gsz in ('(*(Sb* const*)this)->m_12','((Sb*)*(const u32*)this)->m_12','p->m_12'):
  for tb,gb,cs in (('char*','*(const u32*)&beg','(char*)'),('u32','(u32)*(char* const*)&beg',''),('u32','beg','')):
   for st in ('beg = CS b; end = e; cur = CS b;','cur = beg = CS b; end = e;','beg = CS b; end = e; cur = beg;'):
    hh=h.replace('GSZ',gsz).replace('TB',tb).replace('GB',gb).replace('SET',st.replace('CS ',cs))
    V.append(hh+'void Bs::st(const Rf& s, u32 off, u32 n) { '+i.replace('TW',TW)+' }\n// as ._ZN2Bs2stERK2Rfjj 00b2f5a8\n')
    W.append(hh+'Bs::Bs(const Rf& s, u32 off, u32 n) { '+i.replace('TW',TW)+' }\n// as ._ZN2BsC1ERK2Rfjj 00b2f978\n')
r,D=bat.score('00b2f5a8',V,fl=['-O3']); print(r)
try2('00b2f5a8',V); try2('00b2f978',W)
