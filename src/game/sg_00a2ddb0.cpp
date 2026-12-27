#include "wkc2.h"
struct Bm_00a2ddb0 { u32 m_0[8]; int m_32, m_36; };
u32 f_00a2ddb0(Bm_00a2ddb0* b, int i) { if (!b || i < b->m_32 || i >= b->m_36 || (u32)(b->m_36 - b->m_32) > 256) return 3; u32 d = i - b->m_32; b->m_0[d / 32] &= ~(1 << (d & 31)); return 0; }
// as ._Z10f_00a2ddb0P11Bm_00a2ddb0i 00a2ddb0
