#include "wkc2.h"
struct Ss { char z[1128]; int m_1128; }; struct Tb { int n; int d[512]; };
static void __attribute__((noinline)) stub_00a3a5a8(Ss*, Tb*) { __asm__ volatile ("" : : : "memory"); }
static int __attribute__((noinline)) stub_00a3a548(Ss*, int*, Tb*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(Ss* s) { if (!s) return; Tb t; if (!s->m_1128) return; stub_00a3a5a8(s, &t); if (t.n > 512) t.n = 512; stub_00a3a548(s, t.d, &t); }
// as ._Z1fP2Ss 00a3a5f0
