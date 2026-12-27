#include "wkc2.h"
struct Ma_00a3d134 { int v; } __attribute__((may_alias));
struct Dv_00a3d134 { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft_00a3d134 { int z[11]; u32 (*m_f)(int, int*, void*, void*); }; extern "C" { extern Ft_00a3d134* g_0153165c_; }
extern "C" { static int __attribute__((noinline)) stub_00a3ca28(Dv_00a3d134*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a3d0cc(int, int, int) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a3d134(Dv_00a3d134* d, int* o, void* x, void* y) { __builtin_memset(o, 0, 4); if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 3) return 50005; u32 r = g_0153165c_->m_f(d->m_8, o, x, y); if (r == 0 && *o) stub_00a3d0cc(0, 28, 0); return r; }
// as ._Z10f_00a3d134P11Dv_00a3d134PiPvS2_ 00a3d134
