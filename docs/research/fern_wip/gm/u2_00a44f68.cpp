#include "wkc2.h"
struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };
static void __attribute__((noinline)) stub_00a4516c(Tb**) { __asm__ volatile ("" : : : "memory"); }
extern "C" { int fn_00a3fc2c(En**); int fn_00a40024(En**, u32); }
u32 f(u32 n, Tb* t) { if (!t || n > 0xffff) return 2; t->m_4 = (n & ~15) + 16; if (t->m_4 > 0xffff) t->m_4 = 0xffff; fn_00a3fc2c(&t->m_8); if (fn_00a40024(&t->m_8, t->m_4 * 4)) return 100; for (u32 i = 0; i < t->m_4; i++) t->m_8[i].a = 0xffff; return 0; }
// as ._Z1fjP2Tb 00a44f68
