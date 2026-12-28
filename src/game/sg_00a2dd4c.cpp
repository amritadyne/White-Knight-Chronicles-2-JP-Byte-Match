#include "wkc2.h"
struct Bm_00a2dd4c_00a2dd4c { u32 m_0[8]; int m_32, m_36; };
u32 f_00a2dd4c(Bm_00a2dd4c_00a2dd4c* b, int i) { if (!b || i < b->m_32 || i >= b->m_36 || (u32)(b->m_36 - b->m_32) > 256) return 3; u32 d = i - b->m_32; u32 m = 1 << (d & 31); b->m_0[d / 32] |= m; return 0; }
// as ._Z10f_00a2dd4cP20Bm_00a2dd4c_00a2dd4ci 00a2dd4c
