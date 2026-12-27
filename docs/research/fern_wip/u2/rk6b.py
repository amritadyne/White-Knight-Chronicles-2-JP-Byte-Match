from rf1 import *
import itertools
A='00b2efd8'; V=[]
h='''#include "wkc2.h"
extern "C" { void fn_00b31d28(void*)N2; void fn_00b31fa8(void*); void fn_00bc8050(void*)NT; void fn_00bc8060(void*)NT; void fn_00bc8070(void*)NT; void fn_00bc8080(void*)NT; }
struct Hp { u32 z[8]; Hp() { fn_00b31d28(this); } ~Hp() { fn_00b31fa8(this); } };
struct Sb { Hp h; u32 m_32; u8 m_36; u32 m_40; u32 m_44; u32 m_48; BB m_52; u32 m_56; Sb() CI };
struct Al { char c; Al() { fn_00bc8050(this); } ~Al() { fn_00bc8080(this); } }; struct Al2 { char c; Al2() { fn_00bc8060(this); } ~Al2() { fn_00bc8070(this); } };
struct Zr { u32 v; Zr() : v(0) {} };
template <int N> struct St { static Zr v; }; template <int N> Zr St<N>::v;
struct Gm { u32 rw; Sb b[31]; u64 m[3]; };
'''.replace('u32 z[8];','u32 z[7];').replace('struct Sb { Hp h; u32 m_32;','struct Sb { Hp h; u32 y; u32 m_32;')
for nt in ('',' throw()'):
 for n2 in ('',' throw()'):
  for ci in ('{ m_52 = 0; m_56 = 0; m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0; }',': m_32(0), m_36(0), m_44(0), m_48(0), m_52(0), m_56(0) {}'):
   for ob in ('Al ga; Al2 gb;\nGm g_01550498_;\n','Al ga; Al2 gb;\nstatic Gm g_01550498_;\n','struct GG { Gm g; Al a; Al2 b; };\nextern GG g_01550498_;\nAl g_a; Al2 g_b;\nstatic Gm g2;\n'):
    V.append(h.replace('NT',nt).replace('N2',n2).replace('CI',ci).replace('BB','bool')+ob+'Zr* u1() { return &St<1>::v; } Zr* u2() { return &St<2>::v; }\n// as ._Z41__static_initialization_and_destruction_0ii 00b2efd8\n')
open('build/try/qx_i.cpp','w').write(V[0])
