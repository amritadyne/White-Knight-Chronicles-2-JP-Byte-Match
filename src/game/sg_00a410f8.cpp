#include "wkc2.h"
struct Bs_00a410f8 { u32 m_0; int m_4; u32 m_8; u8* m_12; int m_16, m_20, m_24; };
#define ER(x) { s->m_24 = x; return 0; }
u32 f_00a410f8(Bs_00a410f8* s, u16* v) { if (s->m_0 != 2882387130u) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= (u32)s->m_12) ER(2) if (!s->m_12) ER(2) if (s->m_8 - (u32)s->m_12 <= 1) ER(8) if (s->m_16 == 1) { if (*v > 0x7ffe) ER(2) if (*v > 127) { *s->m_12 = (*v >> 8) | 128; s->m_12++; } *s->m_12 = *v; } else if (s->m_16 == 2) { *v = *s->m_12; if (*v & 128) { s->m_12++; *v = (*v << 8) & 0x7f00; *v |= *s->m_12; } if (*v > 0x7ffe) ER(2) } s->m_12++; return 1; }
// as ._Z10f_00a410f8P11Bs_00a410f8Pt 00a410f8
