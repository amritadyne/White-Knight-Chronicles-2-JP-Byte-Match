#include "wkc2.h"
struct MG; struct W0 { char p[20]; MG* k20; }; struct GG { W0* k0; }; extern GG g_014fae3c; struct Ef { u32 a, b; };
extern "C" { void fn_00bc5ed0(MG*, Ef*, int); float fn_00bc6450(float, float); }
struct E { union { u16 st; u8 b0[2]; }; u16 z; int k4, k8; float f12, f16; u32 z20[8]; Ef ef[9]; u8 z1, b125; char q[22]; float f148, f152; char r[164]; void kill() { MG* g = g_014fae3c.k0->k20; if (!g) return; int n = b125; int x = n - 2; for (int i = n - 1; i >= 0 && !(x > i); i--) fn_00bc5ed0(g, &ef[i], 0); if (n > 1) b125 = n - 2; else b125 = 0; } };
extern "C" static void __attribute__((noinline)) stub_002ac090(E* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_002ac500(E* e, int d, float dt) { if (e->st == 1) { e->k4 += d; return; } if (e->st != 2) return; e->k4 += d; e->k8 += d; e->kill(); if (dt >= 0.034f) e->f12 *= fn_00bc6450(e->f148, dt * 30.0f); else e->f12 *= e->f148; if (e->f12 <= e->f152) stub_002ac090(e); }

