#include "wkc2.h"
typedef long long s64; struct Fm_00a95be4 { char z[12]; int m_12; };
extern "C" { static __attribute__((noinline)) Fm_00a95be4* stub_00a95398(int, int, int) { Fm_00a95be4* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a959b4(Fm_00a95be4*, s64, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
static inline int bs(u32 r) { return (r << 24) | ((r << 8) & 0xff0000) | ((r >> 8) & 0xff00) | (r >> 24); }
double f_00a95be4(int a, int b, s64 n, int x, int y) { Fm_00a95be4* m = stub_00a95398(a, b, 0); if (!m) return -1.0f; int r = m->m_12; if (x) n = stub_00a959b4(m, n, y); return (double)n / bs(r); }
// as ._Z10f_00a95be4iixii 00a95be4
