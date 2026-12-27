#include "wkc2.h"
struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };
static void __attribute__((noinline)) stub_00a4516c(Tb**) { __asm__ volatile ("" : : : "memory"); }
static int __attribute__((noinline)) stub_00a44f68(u32, Tb*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a45044(u32, Tb*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(u32 i, Tb* t) { if (!t) stub_00a4516c(&t); if (t->m_4 == 0) { if (stub_00a44f68(i, t)) return; } else if (t->m_4 <= i) { if (stub_00a45044(i, t)) return; } if (t->m_8[i].a == 0xffff) t->m_8[i].b = 1; }
// as ._Z1fjP2Tb 00a45ff8
