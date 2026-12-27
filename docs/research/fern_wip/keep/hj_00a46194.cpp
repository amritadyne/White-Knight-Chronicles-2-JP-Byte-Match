#include "wkc2.h"
struct Hs { u32 m_0; u32 m_4; u32 m_8; };
static u32 __attribute__((noinline)) stub_00a4516c(Hs**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(u32 i, Hs* p) { if (!p) { stub_00a4516c(&p); return 1; } if (!p->m_0) return 1; if (p->m_4 <= i) return 1; return ((u16*)(p->m_8 + i * 4))[0] == 0xffff; }
// as ._Z1fjP2Hs 00a46194
