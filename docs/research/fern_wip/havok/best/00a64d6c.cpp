#include "wkc2.h"
struct Bt { int z[3]; u32 m_12; u16 m_16; };
int f(Bt* b) { if (!b) return 0xffff; for (u16 i = b->m_16; i < 32; i++) { u32 m = b->m_12 >> i; if (m & 1) { b->m_16 = i; return i; } if (!m) return 0xffff; } b->m_16 = 0xffff; return 0xffff; }
// as ._Z1fP2Bt 00a64d6c
