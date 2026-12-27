from rf1 import *
h='''#include "wkc2.h"
struct Sb; extern "C" { void fn_0105b108(void*) TH; void fn_0105b068(void*) TH; void fn_00b2f4a0(Sb*) TK; extern u32 g_01550498_[]; }
struct Sb { u32 z[3]; u32 m_12; int m_16; void ad() { fn_0105b108(g_01550498_); m_16++; fn_0105b068(g_01550498_); } };
struct Rf { Sb* p; Rf() : p(0) {} ~Rf() { if (p) { fn_00b2f4a0(p); p = 0; } } void set(Sb* q) { p = q; if (p) p->ad(); } Rf& operator=(const Rf& o) { if (this != &o) { if (p) { fn_00b2f4a0(p); p = 0; } ASG } return *this; } };
struct Bs { u32 m_0, m_4, m_8, m_12; Rf r; void st(const Rf& s, u32 off, u32 n); Bs(const Rf& s, u32 off, u32 n); };
'''
V=[];W=[]
IN=['u32 z = s.p->m_12; if (z > off) { if (!n) n = z - off; u32 e = n + off; if (z < e) TW else { r = s; m_4 = off; m_8 = e; m_12 = m_4; m_0 = off; } }',
'u32 z = s.p->m_12; if (z <= off) return; if (!n) n = z - off; if (z < n + off) { TW return; } r = s; m_4 = off; m_8 = n + off; m_12 = m_4; m_0 = off;',
'Sb* b = s.p; if (off < b->m_12) { if (n == 0) n = b->m_12 - off; u32 e = n + off; if (e > b->m_12) { TW return; } r = s; m_4 = off; m_8 = e; m_12 = m_4; m_0 = off; }']
IN+=[x.replace('m_4 = off;','rs(off);').replace(' m_12 = m_4;','').replace(' m_0 = off;','') for x in ()]
for i in IN:
 for asg in ('p = o.p; if (p) p->ad();','Sb* q = o.p; p = q; if (q) q->ad();','set(o.p);'):
  for th,tk in (('',''),('throw()','')):
   for od in (0,1):
    x=i if not od else i.replace('m_4 = off; m_8 = e; m_12 = m_4; m_0 = off;','m_8 = e; m_4 = off; m_0 = off; m_12 = m_4;').replace('m_4 = off; m_8 = n + off; m_12 = m_4; m_0 = off;','m_0 = off; m_4 = off; m_8 = n + off; m_12 = m_4;')
    hh=h.replace('ASG',asg).replace('TH',th).replace('TK',tk)
    V.append(hh+'void Bs::st(const Rf& s, u32 off, u32 n) { '+x.replace('TW',TW)+' }\n// as ._ZN2Bs2stERK2Rfjj 00b2f5a8\n')
    W.append(hh+'Bs::Bs(const Rf& s, u32 off, u32 n) { '+x.replace('TW',TW)+' }\n// as ._ZN2BsC1ERK2Rfjj 00b2f978\n')
try2('00b2f5a8',V); try2('00b2f978',W)
