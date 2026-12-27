from rf1 import *
A='00b32018'; V=[]
h='''#include "wkc2.h"
extern "C" { void* fn_00bcdc60(u64) throw(); void fn_00bcdc40(void*) throw(); }
struct Hp; struct Bk { void* operator new(__SIZE_TYPE__ n) { return fn_00bcdc60(n); } void* operator new(__SIZE_TYPE__ n, int) throw() { return fn_00bcdc60(n); } void operator delete(void* p) { fn_00bcdc40(p); } u32 m_0, m_4; u16 m_8, m_10; u32 m_12, m_16, m_20, m_24, m_28, m_32; Bk* m_36; Bk* m_40; Hp* m_44; Bk() : m_0(0), m_4(0), m_12(0), m_16(0), m_20(0), m_24(0), m_28(0), m_32(0), m_36(0), m_40(0), m_44(0) {} };
extern "C" { void* fn_00bcdc60(u64) throw(); void fn_00bcdc40(void*) throw(); }
struct Hp { u32 m_0, m_4, m_8, m_12, m_16, m_20; Bk* m_24; Bk* m_28; Bk* al(u32 n, u32 a); };
'''
LP=['Bk* p = m_28; while (p) { u32 e = p->m_28; if (e % a) e += a - e % a; if (e <= p->m_32 && p->m_0 != e && p->m_32 - e >= n) { LINK return b; } p = p->m_36; } delete b; return 0;',
'for (Bk* p = m_28; p; p = p->m_36) { u32 e = p->m_28; u32 r = e % a; if (r) e += a - r; if (e > p->m_32) continue; u32 z = p->m_32 - e; if (p->m_0 == e || z < n) continue; LINK return b; } delete b; return 0;',
'for (Bk* p = m_28; p; p = p->m_36) { u32 e = p->m_28; u32 r = e % a; if (r) e += a - r; if (e <= p->m_32 && p->m_0 != e && p->m_32 - e >= n) { LINK return b; } } delete b; return 0;']
LK=['b->m_8 = a; b->m_28 = e + n; b->m_32 = p->m_32; p->m_32 = e; b->m_0 = e; Bk* q = p->m_36; b->m_36 = q; if (q) q->m_40 = b; p->m_36 = b; b->m_40 = p; b->m_4 = b->m_0 - m_8 + m_4; b->m_10 = m_0; b->m_12 = n; m_16++; m_20 += n; b->m_44 = this;',
'b->m_0 = e; b->m_28 = e + n; b->m_32 = p->m_32; b->m_8 = a; p->m_32 = e; b->m_36 = p->m_36; b->m_40 = p; if (p->m_36) p->m_36->m_40 = b; p->m_36 = b; b->m_4 = b->m_0 - m_8 + m_4; b->m_12 = n; b->m_10 = m_0; b->m_44 = this; m_16++; m_20 += n;']
for l in LP:
 for k in LK:
  for nw in ('new Bk','new (0) Bk'):
   for al in ('if (n & 15) n = (n & ~15) + 16;','if (n & 15) { n &= ~15; n += 16; }'):
    for c in ('8',):
     V.append(h+'Bk* Hp::al(u32 n, u32 a) { if (!m_24) return 0; Bk* b = '+nw+'; if (!b) return 0; '+al+' '+l.replace('LINK',k)+' }\n// as ._ZN2Hp2alEjj 00b32018\n')
try2(A,V,1500)

