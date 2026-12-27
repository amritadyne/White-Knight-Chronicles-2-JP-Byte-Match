#include "wkc2.h"
struct Nd { char z[32]; int m_32; }; struct Cx { Nd* m_0[256]; char z[76]; u32 m_1100; }; struct Gp { char z[12]; int m_12[2]; int m_20; }; struct Gw { int z[2]; int (*m_8)(u32, u16, void*, void*); }; extern "C" { extern Gw* g_01531664_; extern char* g_014313c0_; }
static void __attribute__((noinline)) stub_00a34114(int, Cx*, u16, void*, void*) { __asm__ volatile ("" : : : "memory"); }
static int __attribute__((noinline)) stub_00a2fe9c() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(u32 id, void* a, void* b, int on, Cx* c) { Gw* g = g_01531664_; if (!g) return; if (g->m_8(c->m_1100, id, g_014313c0_ + 12, g_014313c0_ + 20)) return; if (on) { Nd* n = c->m_0[(u16)id]; if (!n) return; if (!n->m_32) return; } stub_00a34114(stub_00a2fe9c(), c, id, a, b); }
// as ._Z1fjPvS_iP2Cx 00a341d0
