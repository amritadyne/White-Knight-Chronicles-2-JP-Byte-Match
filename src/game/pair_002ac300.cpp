#include "wkc2.h"
struct MG; struct W0 { char p[20]; MG* k20; }; struct GG { W0* k0; }; extern GG g_014fae3c; struct Ef { u32 a, b; };
extern "C" { void fn_00bc5ed0(MG*, Ef*, int); float fn_00bc6450(float, float); }
struct E { union { u16 st; u8 b0[2]; }; u16 z; int k4, k8; float f12, f16; u32 z20[8]; Ef ef[9]; u8 z1, b125; char q[22]; float f148, f152; char r[164]; void kill2(MG* g) { int n = 7; for (int i = n - 1; i >= 0; i--) { if (i < n - 2) break; fn_00bc5ed0(g, &ef[i], 0); } b125 = n - 2; } void kill() { MG* g = g_014fae3c.k0->k20; if (!g) return; int n = b125; for (int i = n - 1; i >= 0; i--) { if (i < n - 2) break; fn_00bc5ed0(g, &ef[i], 0); } if (n > 1) b125 = n - 2; else b125 = 0; } };
extern "C" static void __attribute__((noinline)) stub_002ac090(E* p0) { __asm__ volatile ("" : : "r"(p0)); }
struct S { char p[1032]; E e[2]; };
extern "C" void fn_002ac300(S* s) { int b = -1; int m = -1; for (int i = 0; i < 2; i++) { if (s->e[i].st == 1 && s->e[i].k4 > m) { m = s->e[i].k4; b = i; } } if (b < 0) return; s->e[b].st = 2; if (s->e[b].k4 > 0 && s->e[b].f16 > 0.0f) { s->e[b].f12 = s->e[b].f16; MG* g = g_014fae3c.k0->k20; if (g) { s->e[b].b125 = 7; for (int i = 6; i >= 5; i--) fn_00bc5ed0(g, &s->e[b].ef[i], 0); s->e[b].b125 = 5; } } else stub_002ac090(&s->e[b]); }
