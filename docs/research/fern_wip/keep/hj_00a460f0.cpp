#include "wkc2.h"
struct Hs { u32 m_0; u32 m_4; u32 m_8; };
static u32 __attribute__((noinline)) stub_00a4516c(Hs**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(u32 i, Hs* p) { if (!p) { stub_00a4516c(&p); return 0; } if (p->m_4 > i) { u16* q = (u16*)(i * 4 + p->m_8); if (q[0] == 0xffff) return q[1] != 1; } return 0; }
// as ._Z1fjP2Hs 00a460f0
