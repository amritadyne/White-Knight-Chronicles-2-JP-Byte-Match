#include "wkc2.h"
struct Cb { int a, m_4, m_8; }; struct Bk { int a, b; Cb* m_8[2]; }; struct Gv { char z[48]; Bk m_48; int m_64; }; extern Gv g_01534ce0_;
static void __attribute__((noinline)) stub_00a89420() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a88514(Cb*, int, int, int) { __asm__ volatile ("" : : : "memory"); }
void f(int a, int b, int n) { Cb* c = g_01534ce0_.m_48.m_8[g_01534ce0_.m_64]; if (c->m_4 <= n + (c->m_8 + 8)) stub_00a89420(); stub_00a88514(g_01534ce0_.m_48.m_8[g_01534ce0_.m_64], a, b, n); }
// as ._Z1fiii 00a89528
