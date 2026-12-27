#include "wkc2.h"
struct Dv_00a3cbec { int z[2]; int m_8; int m_12; int y[4]; int m_32; };
struct Ft_00a3cbec { int z[16]; u32 (*m_f)(int, void*); }; extern "C" { extern Ft_00a3cbec* g_0153165c_; }
extern "C" { static int __attribute__((noinline)) stub_00a3ca28(Dv_00a3cbec*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a3cbec(Dv_00a3cbec* d, void* p) { if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 0 && d->m_12 != 2) return 50005; return g_0153165c_->m_f(d->m_8, p); }
// as ._Z10f_00a3cbecP11Dv_00a3cbecPv 00a3cbec
