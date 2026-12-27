#include "wkc2.h"
typedef long long s64; struct Fm { char z[12]; int m_12; };
static __attribute__((noinline)) Fm* stub_00a95398(int, int, int) { Fm* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a959b4(Fm*, s64, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline int bs(u32 r) { return (r << 24) | ((r << 8) & 0xff0000) | ((r >> 8) & 0xff00) | (r >> 24); }
double f(int a, int b, s64 n, int x, int y) { Fm* m = stub_00a95398(a, b, 0); if (!m) return -1.0f; int r = m->m_12; if (x) n = stub_00a959b4(m, n, y); return (double)n / bs(r); }
// as ._Z1fiixii 00a95be4
