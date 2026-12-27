#include "wkc2.h"
enum En { E0, E1, E2, E3, E4, E5, E9 = 0x7fffffff };
struct De_00b47e14 { u32 m_0, m_4; u32 m_8; u8 m_12; u32 m_16, m_20; u16 m_24, m_26; u8 m_28; u8 m_29; u16 m_30, m_32; };
struct Sf_00b47e14 { u32 m_0, m_4, m_8, m_12; volatile int m_16, m_20; int m_24; u32 m_28, m_32; u8 m_36; bool m_37; };
extern "C" int fn_00b7ff60(De_00b47e14*, u32);
static inline u32 k1(int v) { switch (v) { case 0: return (u32)0; case 1: return (u32)3; case 2: return (u32)4; default: return (u32)5; } }
static inline u32 k2(int v) { switch (v) { case 1: return (u32)4; case 2: return (u32)5; case 4: return (u32)2; default: return (u32)1; } }
static inline u32 k3(int v) { u32 r = (u32)5; switch (v) { case 0: r = (u32)0; break; case 1: r = (u32)3; break; case 2: r = (u32)4; break; } return r; }
static inline u32 k4(int v) { u32 r = (u32)1; switch (v) { case 1: r = (u32)4; break; case 2: r = (u32)5; break; case 4: r = (u32)2; break; } return r; }
void f_00b47e14(Sf_00b47e14* s) {  De_00b47e14 d; d.m_29 = s->m_36; d.m_20 = s->m_32; d.m_16 = s->m_28; d.m_28 = s->m_37;     d.m_12 = k1(s->m_16); d.m_0 = k2(s->m_20); d.m_24 = s->m_8; d.m_26 = s->m_12; fn_00b7ff60(&d, 0); s->m_0 = d.m_30; s->m_4 = d.m_32; switch (d.m_4) { case 1: s->m_24 = 1; break; case 2: s->m_24 = 2; break; }  }
// as ._Z10f_00b47e14P11Sf_00b47e14 00b47e14
