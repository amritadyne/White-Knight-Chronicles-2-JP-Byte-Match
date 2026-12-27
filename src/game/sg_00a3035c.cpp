#include "wkc2.h"
struct Ss_00a3035c { char z[1100]; void* m_1100; }; struct Ft_00a3035c { int z[41]; u32 (*m_164)(void*, int*); }; extern "C" { static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { extern Ft_00a3035c* g_01531664_; }
u32 f_00a3035c(const Ss_00a3035c* s, int* o) { if (!s || !o) return 3; *o = 0; if (!s->m_1100) return 6000; if (!g_01531664_) return 15; int k; u32 r = g_01531664_->m_164(s->m_1100, &k); *o = k; return stub_00a2e6f8(r); }
// as ._Z10f_00a3035cPK11Ss_00a3035cPi 00a3035c
