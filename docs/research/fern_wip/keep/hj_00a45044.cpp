#include "wkc2.h"
struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };
static u32 __attribute__((noinline)) stub_00a44f68(u32, Tb*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" u32 fn_00a40024(void*, u32);
extern "C" void* fn_00bc8580(void*, const void*, u32);
extern "C" int fn_00a3fc2c(void*);
u32 f(u32 i, Tb* t) { void* p; if (!t) return 2; if (fn_00a40024(&p, t->m_4 * 4)) return 100; u32 n = t->m_4 * 4; fn_00bc8580(p, t->m_8, n); fn_00a3fc2c(&t->m_8); if (stub_00a44f68(i, t)) return 100; fn_00bc8580(t->m_8, p, n); fn_00a3fc2c(&p); return 0; }
// as ._Z1fjP2Tb 00a45044
