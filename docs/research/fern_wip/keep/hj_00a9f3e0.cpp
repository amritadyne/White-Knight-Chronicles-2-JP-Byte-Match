#include "wkc2.h"
struct Gl { char z[44]; int m_44; }; extern Gl g_01538b14_;
static int __attribute__((noinline)) stub_00a9f28c() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(int x) { int q = -4096; if (x > -4097) { q = x; if (x > 4096) q = 4096; } if (g_01538b14_.m_44 != q) { g_01538b14_.m_44 = q; return stub_00a9f28c(); } return 0; }
// as ._Z1fi 00a9f3e0
