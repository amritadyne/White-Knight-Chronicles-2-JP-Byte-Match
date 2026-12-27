#include "wkc2.h"
typedef long long s64;
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wv_00a95cb8 { char z[12]; u32 m_12; };
extern "C" { static Wv_00a95cb8* __attribute__((noinline)) stub_00a95398(int, int, int*) { Wv_00a95cb8* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static int __attribute__((noinline)) stub_00a959b4(Wv_00a95cb8*, s64, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
s64 f_00a95cb8(int a, int b, float d, int g, int h) { Wv_00a95cb8* w = stub_00a95398(a, b, 0); s64 r = -1; if (w) { r = (s64)((double)(int)le(w->m_12) * d); if (g) r = stub_00a959b4(w, r, h); } return r; }
// as ._Z10f_00a95cb8iifii 00a95cb8
