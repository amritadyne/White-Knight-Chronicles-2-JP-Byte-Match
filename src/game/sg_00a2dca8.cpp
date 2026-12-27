#include "wkc2.h"
struct Bm_00a2dca8 { u32 m_0[8]; int m_32, m_36; };
u32 f_00a2dca8(const Bm_00a2dca8* b, int i, int* o) { if (!o) return 3; *o = 0; if (!b || (u32)(b->m_36 - b->m_32) > 256) return 3; if (i < b->m_32 || i >= b->m_36) return 0; u32 d = i - b->m_32; u32 r = b->m_0[d >> 5] & (1 << (d & 31)); if (r) *o = 1; else *o = 0; return 0; }
// as ._Z10f_00a2dca8PK11Bm_00a2dca8iPi 00a2dca8
