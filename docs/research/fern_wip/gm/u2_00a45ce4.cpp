#include "wkc2.h"
struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };
static void __attribute__((noinline)) stub_00a4516c(Tb**) { __asm__ volatile ("" : : : "memory"); }
void f(u32 i, u32* o, Tb* t) { *o = 0xffff; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_8 && i < t->m_4 && t->m_8[i].a != 0xffff) *o = t->m_8[i].a; }
// as ._Z1fjPjP2Tb 00a45ce4
