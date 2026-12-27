#include "wkc2.h"
struct Cx_00ae35f0; typedef int (*Cb)(Cx_00ae35f0*, u32); struct Cx_00ae35f0 { u32* m_0; u32* m_4; u32* m_8; Cb m_12; };
extern "C" void fn_00ae37a0(Cx_00ae35f0*, u32, int, u32, int, int, int);
static inline int rv(Cx_00ae35f0* c, u32 n) { if (c->m_8 + n > c->m_4) { if (c->m_12(c, n) != 0) return -1; } return 0; }
u32 f_00ae35f0(Cx_00ae35f0* c, u32 m, u32 q, int r, u32 s, int t, int u, int v) { u32 a = 0xfeed0000, b = 0xfeed0000; switch (m) { case 0: break; case 1: a = 0xfeed0001; break; case 2: b = 0xfeed0001; break; case 3: b = 0xfeed0001; a = b; break; default: return 0x802100ff; } if (c->m_8 + 3 > c->m_4) { if (c->m_12(c, 3) != 0) return 0x802100ff; } u32* p = c->m_8; p[0] = 0x82184; p[1] = a; p[2] = b; c->m_8 = p + 3; fn_00ae37a0(c, q, r, s, t, u, v); return 0; }
// as ._Z10f_00ae35f0P11Cx_00ae35f0jjijiii 00ae35f0
