#include "wkc2.h"
struct Ma_00a3cc9c { int v; } __attribute__((may_alias));
struct Dv_00a3cc9c { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft_00a3cc9c { int z[12]; u32 (*m_f)(int, void**); }; extern "C" { extern Ft_00a3cc9c* g_0153165c_; }
extern "C" { static int __attribute__((noinline)) stub_00a3ca28(Dv_00a3cc9c*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static u32 __attribute__((noinline)) stub_00a3ca70(Dv_00a3cc9c*, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3cc9c(Dv_00a3cc9c* d, void** o) { __builtin_memset(o, 0, 4); if (!stub_00a3ca28(d)) return 2; if (!d->m_32 && !d->m_12) { int n = 0; u32 r = stub_00a3ca70(d, &n); if (r) return r; if (!n) { *o = 0; return 0; } d->m_32 = 1; } return g_0153165c_->m_f(d->m_8, o); }
// as ._Z10f_00a3cc9cP11Dv_00a3cc9cPPv 00a3cc9c
