#include "wkc2.h"
struct En_00a45df0 { u16 a, b; }; struct Tb_00a45df0 { int m_0; u32 m_4; En_00a45df0* m_8; };
extern "C" { static void __attribute__((noinline)) stub_00a4516c(Tb_00a45df0**) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }
u32 f_00a45df0(void* d, u32* n, Tb_00a45df0* t) { if (!t) stub_00a4516c(&t); if (*n < t->m_4) { fn_00bc8580(d, t->m_8, *n * 4); return 56002; } if (t->m_8) fn_00bc8580(d, t->m_8, t->m_4 * 4); *n = t->m_4; return 0; }
// as ._Z10f_00a45df0PvPjP11Tb_00a45df0 00a45df0
