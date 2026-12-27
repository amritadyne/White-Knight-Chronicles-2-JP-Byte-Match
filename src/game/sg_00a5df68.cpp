#include "wkc2.h"
static inline u32 pc(u32 x) { x = (x & 0x55555555) + ((x >> 1) & 0x55555555); x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x & 0x0f0f0f0f) + ((x >> 4) & 0x0f0f0f0f); x = (x & 0x00ff00ff) + ((x >> 8) & 0x00ff00ff); return (x & 0xffff) + (x >> 16); }
struct De_00a5df68 { u16 b, c; int a; }; struct Bb_00a5df68 { int z; u32 m_4; int y; De_00a5df68 m_12[1]; };
int f_00a5df68(const Bb_00a5df68* b, u32 i) { int n = pc(b->m_4 & (0xffffffffu >> (31 - i))) - 1; if (n < 0) n = 0; if (b->m_12[n].b == i) return (u16)n; return 0xffff; }
// as ._Z10f_00a5df68PK11Bb_00a5df68j 00a5df68
