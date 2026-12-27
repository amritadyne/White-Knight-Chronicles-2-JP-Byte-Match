#include "wkc2.h"
struct Ss_00a3a5f0 { char z[1128]; int m_1128; }; struct Tb_00a3a5f0 { int n; int d[512]; };
extern "C" { static void __attribute__((noinline)) stub_00a3a5a8(Ss_00a3a5f0*, Tb_00a3a5f0*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static int __attribute__((noinline)) stub_00a3a548(Ss_00a3a5f0*, int*, Tb_00a3a5f0*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a3a5f0(Ss_00a3a5f0* s) { if (!s) return; Tb_00a3a5f0 t; if (!s->m_1128) return; stub_00a3a5a8(s, &t); if (t.n > 512) t.n = 512; stub_00a3a548(s, t.d, &t); }
// as ._Z10f_00a3a5f0P11Ss_00a3a5f0 00a3a5f0
