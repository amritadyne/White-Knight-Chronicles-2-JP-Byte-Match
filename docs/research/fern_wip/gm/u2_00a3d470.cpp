#include "wkc2.h"
struct Ma { int v; } __attribute__((may_alias));
struct Dv { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft { int z[9]; u32 (*m_f)(int, void*, void*, u32*); }; extern "C" { extern Ft* g_0153165c_; }
static int __attribute__((noinline)) stub_00a3ca28(Dv*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a3d0cc(u32, u32, int) { __asm__ volatile ("" : : : "memory"); }
static u32 __attribute__((noinline)) stub_00a3ca70(Dv*, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Dv* d, void* a, int b, u32* o) { *o = 0; if (!a) return 2; if (!b) return 2; if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 0 && 2 != d->m_12) return 50005; if (!d->m_32 && !d->m_12) { int n = 0; u32 r = stub_00a3ca70(d, &n); if (r) return r; if (!n) { *o = 0; return 0; } d->m_32 = 1; } u32 r = g_0153165c_->m_f(d->m_8, a, (void*)b, o); if (r) return r; stub_00a3d0cc(0, *o, 40); return 0; }
// as ._Z1fP2DvPviPj 00a3d470
