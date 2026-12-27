#include "wkc2.h"
struct Dv { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft { int z[10]; u32 (*m_f)(int, void*, void*, void*, void*, int*); }; extern "C" { extern Ft* g_0153165c_; }
static int __attribute__((noinline)) stub_00a3ca28(Dv*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a3d0cc(int, u32, int) { __asm__ volatile ("" : : : "memory"); }
u32 f(Dv* d, void* a, void* b, void* c, void* e, int* o) { if (!o) return 2; *o = 0; if (!c) return 2; if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 1) return 50005; u32 r = g_0153165c_->m_f(d->m_8, a, b, c, e, o); if (r) return r; stub_00a3d0cc(0, *o, 28); return r; }
// as ._Z1fP2DvPvS1_S1_S1_Pi 00a3d320
