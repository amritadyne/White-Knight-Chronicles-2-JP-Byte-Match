#include "wkc2.h"
struct Dv { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft { int z[16]; u32 (*m_f)(int, void*); }; extern "C" { extern Ft* g_0153165c_; }
static int __attribute__((noinline)) stub_00a3ca28(Dv*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Dv* d, void* p) { if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 0 && d->m_12 != 2) return 50005; return g_0153165c_->m_f(d->m_8, p); }
// as ._Z1fP2DvPv 00a3cbec
