#include "wkc2.h"
struct Dv { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft { int z[12]; u32 (*m_f)(int, int*); }; extern "C" { extern Ft* g_0153165c_; }
static int __attribute__((noinline)) stub_00a3ca28(Dv*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a3ca70(Dv*, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Dv* d, int* o) { *o = 0; if (!stub_00a3ca28(d)) return 2; if (d->m_32 == 0 && d->m_12 == 0) { int n = 0; u32 r = stub_00a3ca70(d, &n); if (r) return r; if (!n) { *o = 0; return 0; } d->m_32 = 1; } return g_0153165c_->m_f(d->m_8, o); }
// as ._Z1fP2DvPi 00a3cc9c
