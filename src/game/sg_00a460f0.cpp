#include "wkc2.h"
struct Hs_00a460f0 { u32 m_0; u32 m_4; u32 m_8; }; struct W2_00a460f0 { u16 a, b; }; struct Ht_00a460f0 { u32 m_0, m_4; W2_00a460f0* m_8; };
extern "C" { static u32 __attribute__((noinline)) stub_00a4516c(Ht_00a460f0**) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a460f0(u32 i, Ht_00a460f0* p) { if (!p) { stub_00a4516c(&p); return 0; } if (p->m_4 > i) { W2_00a460f0* q = &p->m_8[i]; if (q->a == 0xffff) { bool b = q->b != 1; return !b; } } return 0; }
// as ._Z10f_00a460f0jP11Ht_00a460f0 00a460f0
