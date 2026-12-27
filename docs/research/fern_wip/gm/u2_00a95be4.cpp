#include "wkc2.h"
typedef long long s64;
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wv { char z[12]; u32 m_12; };
static Wv* __attribute__((noinline)) stub_00a95398(int, int, int*) { Wv* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a959b4(Wv*, s64, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
double f(int a, int b, s64 x, int g, int h) { Wv* w = stub_00a95398(a, b, 0); if (w) { int n = le(w->m_12); if (g) x = stub_00a959b4(w, x, h); return (double)x / n; } return -1.0; }
// as ._Z1fiixii 00a95be4
