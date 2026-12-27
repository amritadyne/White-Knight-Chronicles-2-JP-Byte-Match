#include "wkc2.h"
struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };
static void __attribute__((noinline)) stub_00a4516c(Tb**) { __asm__ volatile ("" : : : "memory"); }
extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }
u32 f(void* d, u32* n, Tb* t) { if (!t) stub_00a4516c(&t); if (*n < t->m_4) { fn_00bc8580(d, t->m_8, *n * 4); return 56002; } if (t->m_8) fn_00bc8580(d, t->m_8, t->m_4 * 4); *n = t->m_4; return 0; }
// as ._Z1fPvPjP2Tb 00a45df0
