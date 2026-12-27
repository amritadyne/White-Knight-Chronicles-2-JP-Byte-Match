#include "wkc2.h"
struct Dv { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft { int z[18]; u32 (*m_f)(int, int*); }; extern "C" { extern Ft* g_0153165c_; }
static int __attribute__((noinline)) stub_00a3ca28(Dv*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Dv* d, int* o) { if (!stub_00a3ca28(d)) return 2; if (d->m_12) return 50005; if (!d->m_32) { u32 r = g_0153165c_->m_f(d->m_8, &d->m_32); if (r) return r; } *o = d->m_32; return 0; }
// as ._Z1fP2DvPi 00a3ca70
