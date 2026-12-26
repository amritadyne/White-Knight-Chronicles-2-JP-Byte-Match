import re,itertools; import nr9; from nr9 import *
F.clear()
H2='#include "wkc2.h"\n'+SA+sc(1)+sc(2)+sc(3)+'''
struct Ma { u32 p, r, s, a; u64 k; int f; u32 pad; char n[8]; };
struct Ca { u32 s; int f; u64 k; char n[8]; };
extern "C" { void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); void fn_00b89760(void*); void fn_00b89cb4(void*); }
struct Gg { u32 z0; u32 cv, mx; u32 z1[17]; u32 p80[73]; u32 p372[73]; u32 z2[392]; u8 a, b; };
Gg g DEF;
extern u64 g1 __asm__("lbl_01557108"), g2 __asm__("lbl_01557118"); extern u32 v1 __asm__("lbl_01557110"), v2 __asm__("lbl_0155711c");
'''
MI='Ma ma; ma.p = 2; ma.r = 32; ma.s = 512; ma.a = 8192; KF ma.n[0] = 0; sc2((u32)&g.mx, (u32)&ma, 100); '
CI='Ca ca; ca.s = 512; CF ca.n[0] = 0; sc3((u32)&g.cv, g.mx, (u32)&ca, 105); '
CT='fn_00bc8050(&g.a); fn_00bc8060(&g.b); fn_00b89760(g.p80); fn_00b89760(g.p372); '
GU=['if (++g1 == 1) v1 = 0; if (++g2 == 1) v2 = 0; ','g1++; if (g1 == 1) v1 = 0; g2++; if (g2 == 1) v2 = 0; ']
DT='sc1(g.mx, 101); sc1(g.cv, 106); fn_00b89cb4(g.p372); fn_00b89cb4(g.p80); fn_00bc8070(&g.b); fn_00bc8080(&g.a); '
SH=['if (a0 == 1) { if (a1 != 65535) return; CT } else if (a0 == 0) { if (a1 != 65535) return; DT }','if (a1 == 65535 && a0 == 1) { CT } if (a1 == 65535 && a0 == 0) { DT }','if (a0 == 1 && a1 == 65535) { CT } if (a0 == 0 && a1 == 65535) { DT }','if (a0 == 1 && a1 == 65535) { CT } else if (a0 == 0 && a1 == 65535) { DT }','if (a0 == 1) { if (a1 == 65535) { CT } } else if (a0 == 0) { if (a1 == 65535) { DT } }']
for df in ('','__asm__("lbl_01551208")'):
 for sh in SH:
  for gu in GU:
   for kf in ('ma.k = 0; ma.f = 0;','ma.f = 0; ma.k = 0;'):
    for cf in ('ca.k = 0; ca.f = 0;','ca.f = 0; ca.k = 0;'):
     for dn in ('',):
      s=H2.replace('DEF',df)+'void f(int a0, int a1) { %s }'%sh.replace('CT',CT+'{ '+MI.replace('KF',kf)+CI.replace('CF',cf)+'} '+gu).replace('DT',DT)
      C('00b7a798','ii',s)
if __name__=='__main__': par('00b7a798',F['00b7a798'],90)
