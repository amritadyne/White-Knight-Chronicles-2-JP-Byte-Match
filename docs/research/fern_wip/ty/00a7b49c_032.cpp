// flags: -O2
#include "wkc2.h"
struct Bu { u16 m_0; u8 m_2, m_3; short m_4, m_6; Bu* m_8; u32 m_12; Bu* m_16; u32 m_20; };
static Bu* __attribute__((noinline)) stub_00a7b1f4(Bu*) { Bu* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(Bu* p) { __typeof__(p->m_16) b732 = p->m_16; if (p->m_0 == 768) { Bu* c = b732; if (c) { Bu* q = c; int t = q->m_20; while (q->m_12) { q = q->m_12; t = (q->m_20); u32 q370 = q->m_20; q370 = t; } c->m_20 = t; } } __typeof__(p->m_16) b225 = p->m_16; for (Bu* q = b225; q; q = q->m_12) f(q); }
// as ._Z1fP2Bu 00a7b49c
