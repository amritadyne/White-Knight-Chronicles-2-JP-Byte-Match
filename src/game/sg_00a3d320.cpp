#include "wkc2.h"
struct Dv_00a3d320 { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft_00a3d320 { int z[10]; u32 (*m_f)(int, void*, void*, void*, void*, int*); }; extern "C" { extern Ft_00a3d320* g_0153165c_; }
extern "C" { static int __attribute__((noinline)) stub_00a3ca28(Dv_00a3d320*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a3d0cc(int, u32, int) { __asm__ volatile ("" : : : "memory"); } }
u32 f_00a3d320(Dv_00a3d320* d, void* a, void* b, void* c, void* e, int* o) { if (!o) return 2; *o = 0; if (!c) return 2; if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 1) return 50005; u32 r = g_0153165c_->m_f(d->m_8, a, b, c, e, o); if (r) return r; stub_00a3d0cc(0, *o, 28); return r; }
// as ._Z10f_00a3d320P11Dv_00a3d320PvS1_S1_S1_Pi 00a3d320
