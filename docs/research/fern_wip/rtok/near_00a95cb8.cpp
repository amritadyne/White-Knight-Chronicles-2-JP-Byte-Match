#include "wkc2.h"
typedef long long s64;
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wv { char z[12]; u32 m_12; };
static u32 __attribute__((noinline)) stub_00a95398(int, int, int*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a959b4(Wv*, s64, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
s64 f(int a, int b, double d, int g, int h) { Wv* w = (Wv*)stub_00a95398(a, b, 0); s64 r = -1; if (w) { r = (s64)((int)le(w->m_12) * d); if (g) r = stub_00a959b4(w, r, h); } return r; }
// as ._Z1fiidii 00a95cb8
