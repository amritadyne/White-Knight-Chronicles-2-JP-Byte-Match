#include "wkc2.h"
struct Tt_00a52728 { int z[3]; void** m_12; }; struct Sy_00a52728 { char z[120]; Tt_00a52728* m_120; }; struct Ft_00a52728 { int z[4]; u32 (*m_16)(void*, void*); }; extern "C" { extern Ft_00a52728* g_01531668_; }
extern "C" { static int __attribute__((noinline)) stub_00a5265c(Tt_00a52728*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a52728(Sy_00a52728* s, void* x) { Tt_00a52728* t = s->m_120; if (stub_00a5265c(t) != 1) return 2; if (!t->m_12) return 3; if (!g_01531668_) return 7; return g_01531668_->m_16(*t->m_12, x); }
// as ._Z10f_00a52728P11Sy_00a52728Pv 00a52728
