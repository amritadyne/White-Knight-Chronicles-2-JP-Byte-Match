#include "wkc2.h"
struct Cx; struct Q3 { int a, b, c; }; static u32 __attribute__((noinline)) stub_00a2e4f8(int*, Cx*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a2e57c(int*, Cx*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
struct Gw { char z[88]; void (*m_88)(u32, int*); }; extern "C" { extern Gw* g_01531664_; } struct Cx { char z[1080]; int m_1080; char y[8]; int m_1092; int m_1096; int m_1100; };
u32 f(Q3* o, Cx* c) { if (!o) return 3; o->a = 0; o->b = 0; o->c = 0; if (!c) return 3; u32 r = stub_00a2e4f8(&o->a, c); if (r) return r; u32 e = stub_00a2e57c(&o->b, c); if (e) return e; if (c->m_1092 == 2) { int t = r; g_01531664_->m_88(c->m_1100, &t); o->c = o->b + t; } else o->c = o->b + c->m_1080; return r; }
// as ._Z1fP2Q3P2Cx 00a3103c
