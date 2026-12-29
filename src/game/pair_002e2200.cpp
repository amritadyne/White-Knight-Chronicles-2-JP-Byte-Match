#include "wkc2.h"
struct E { u16 k0, k2; float f4; }; typedef int (*FN)(E*, u32, float); struct P { u32 k0; E* k4; E* k8; FN* k12; u32 k16; float f20; };
struct G { P* k0; u32 k4; }; struct N { G* k0; u32 k4, k8, k12; void (*k16)(N*); u32 z[6]; N* k44; N* k48; }; struct S { u32 z[12]; N* k48; N end; };
extern "C" static u8 __attribute__((noinline)) stub_002e20d4(P* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_002e1f84(P* p0, float p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" void fn_002e2200(S* s, float t) { for (N* n = s->k48; n != &s->end; ) { N* x = n->k48; G* g = &n->k0[n->k8]; bool all = true; bool st = false; P* a = g->k0; for (u32 i = 0; i < g->k4; i++, a++) { if (stub_002e20d4(a)) continue; if (stub_002e1f84(a, t) == 1) { st = true; break; } all = false; } if (all) n->k8++; if (n->k8 == n->k4 || st) { n->k44->k48 = n->k48; n->k48->k44 = n->k44; n->k48 = 0; n->k44 = 0; if (n->k16) n->k16(n); } n = x; } }
