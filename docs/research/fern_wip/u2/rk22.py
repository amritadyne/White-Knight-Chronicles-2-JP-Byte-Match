from rf1 import *
import tryd,itertools
h='''#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_00b2f4a0(Sb*); extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* p; Rf() : p(0) {} ~Rf() { if (p) { fn_00b2f4a0(p); p = 0; } } u32 sz() const { return p->m_12; } Rf& operator=(const Rf& o) { if (this != &o) { if (p) { fn_00b2f4a0(p); p = 0; } p = o.p; if (p) p->ad(); } return *this; } };
'''
G=['struct Rg { u32 cur, beg; u32 end; void set(u32 b, u32 e) { SET } u32 gb() const { return beg; } };','struct Rg { u32 cur, beg; u32 end; void set(const u32& b, const u32& e) { SET } const u32& gb() const { return beg; } };','struct Rh { u32 beg, end; void s2(u32 b, u32 e) { beg = b; end = e; } }; struct Rg { u32 cur; Rh h; void set(u32 b, u32 e) { h.s2(b, e); cur = h.beg; } u32 gb() const { return h.beg; } };']
SETS=['beg = b; end = e; cur = b;','beg = b; end = e; cur = beg;','cur = b; beg = b; end = e;','end = e; beg = b; cur = beg;','cur = beg = b; end = e;']
BD=['u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) { TW return; } r = s; g.set(off, e); m_12 = g.gb(); }','if (off >= s.sz()) return; if (n == 0) n = s.sz() - off; if (s.sz() < off + n) { TW return; } r = s; g.set(off, off + n); m_12 = g.gb();','if (off < s.sz()) { if (n == 0) n = s.sz() - off; u32 e = off + n; if (e > s.sz()) TW else { r = s; g.set(off, e); m_12 = g.gb(); } }']
V=[];N=[]
for gi,g in enumerate(G):
 for st in SETS:
  if gi==2 and st!=SETS[0]: continue
  for ci,cls in enumerate(('struct Bs { Rg g; u32 m_12; Rf r; void st(const Rf& s, u32 off, u32 n); };','struct Bs : Rg { u32 m_12; Rf r; void st(const Rf& s, u32 off, u32 n); };')):
   for bd in BD:
    b=bd.replace('TW',TW)
    if ci: b=b.replace('g.','')
    V.append(h+g.replace('SET',st)+'\n'+cls+'\nvoid Bs::st(const Rf& s, u32 off, u32 n) { '+b+' }\n// as ._ZN2Bs2stERK2Rfjj 00b2f5a8\n'); N.append((gi,st,ci,bd[:30]))
for fl in (['-O3'],['-O3','-fno-strict-aliasing']):
 r=tryd.score('00b2f5a8',V,fl); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1500]); open(S+'/keep/qz_00b2f5a8.cpp','w').write(V[i])
