#include "wkc2.h"
struct Cb_00a89528 { int a, m_4, m_8; }; struct Bk_00a89528 { int a, b; Cb_00a89528* m_8[2]; }; struct Gv_00a89528 { char z[48]; Bk_00a89528 m_48; int m_64; }; extern Gv_00a89528 g_01534ce0_;
extern "C" { static void __attribute__((noinline)) stub_00a89420() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a88514(Cb_00a89528*, int, int, int) { __asm__ volatile ("" : : : "memory"); } }
void f_00a89528(int a, int b, int n) { Cb_00a89528* c = g_01534ce0_.m_48.m_8[g_01534ce0_.m_64]; if (c->m_4 <= n + (c->m_8 + 8)) stub_00a89420(); stub_00a88514(g_01534ce0_.m_48.m_8[g_01534ce0_.m_64], a, b, n); }
// as ._Z10f_00a89528iii 00a89528
