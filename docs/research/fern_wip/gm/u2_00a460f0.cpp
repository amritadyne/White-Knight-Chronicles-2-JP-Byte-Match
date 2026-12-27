#include "wkc2.h"
struct Hs { u32 m_0; u32 m_4; u32 m_8; }; struct W2 { u16 a, b; }; struct Ht { u32 m_0, m_4; W2* m_8; };
static u32 __attribute__((noinline)) stub_00a4516c(Ht**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(u32 i, Ht* p) { if (!p) { stub_00a4516c(&p); return 0; } if (p->m_4 > i) { W2* q = &p->m_8[i]; if (q->a == 0xffff) { bool b = q->b != 1; return !b; } } return 0; }
// as ._Z1fjP2Ht 00a460f0
