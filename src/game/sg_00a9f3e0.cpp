#include "wkc2.h"
struct Gl_00a9f3e0 { char z[44]; int m_44; }; extern "C" { extern Gl_00a9f3e0 g_01538b14_; }
extern "C" { static void __attribute__((noinline)) stub_00a9f28c(int) { __asm__ volatile ("" : : : "memory"); } }
void f_00a9f3e0(int x) { int q = -4096; if (x > -4097) { q = x; if (x > 4096) q = 4096; } if (g_01538b14_.m_44 != q) { g_01538b14_.m_44 = q; stub_00a9f28c(0); } }
// as ._Z10f_00a9f3e0i 00a9f3e0
