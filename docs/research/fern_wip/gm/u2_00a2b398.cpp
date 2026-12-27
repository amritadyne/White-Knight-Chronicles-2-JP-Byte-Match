#include "wkc2.h"
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a32a04() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a329c8() { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Gv { char z[20]; u32 (*m_20)(void*, int, int, int, int, int, int, void*, void*); }; extern "C" { extern Gv* g_01531660_; }
u32 f(void* a, int b, int c, int d, int e_, int f, int g_, void* h, void* j) { u32 r = stub_00a2e6f8(stub_00a32a04()); if (r) return r; u32 k = 15; Gv* g = g_01531660_; if (g) k = g->m_20(a, b, c, d, e_, f, g_, h, j); u32 e = stub_00a2e6f8(stub_00a329c8()); if (e) return e; return k; }
// as ._Z1fPviiiiiiS_S_ 00a2b398
