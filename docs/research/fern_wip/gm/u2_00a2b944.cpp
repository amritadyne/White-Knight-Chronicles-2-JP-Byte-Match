#include "wkc2.h"
struct Qg { char z[24]; int m_24; int m_28; }; extern "C" { extern int g_015305b8_; extern Qg* g_014313c0_[]; int fn_00a40bac(void*, int); }
static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a30170(u32, int, u32, u32, u32, u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a40970(void*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(u32 a, int b, u32 c, u32 d, u32 e, u32 g) { if (g_015305b8_ != 1) return 2; Qg* q = g_014313c0_[0]; if (q->m_24 != 1) return 2000; u32 r = stub_00a2e6f8(fn_00a40bac(&q->m_28, 0)); if (r) return r; r = stub_00a30170(a, b, c, d, e, g); u32 x = stub_00a2e6f8(stub_00a40970(&g_014313c0_[0]->m_28, 0)); if (x) r = x; return r; }
// as ._Z1fjijjjj 00a2b944
