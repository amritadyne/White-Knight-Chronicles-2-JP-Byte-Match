#include "wkc2.h"
struct K120; struct EE;struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; char q[8]; struct K120* k120; }; extern W1* g_014a54b8;
extern u32 g_0141f090; struct N; struct K { char p[12]; u32 w12; }; struct O { u16 a, b; }; struct S { char p[440]; u8 b440; };
extern "C" void fn_000210fc(K120*, u32);
extern "C" static u32 __attribute__((noinline)) stub_0062cbbc(S* p0, u8 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_0062d71c(S* p0, N* p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" void fn_0062d7ac(S* s, N* n, K* k, O* o) { u32 w = k->w12; u8 c = s->b440; if (w & 0x3000) { if (k->w12 & 0x1000) { if (c >= 1 && c <= 3) s->b440 = c - 1; else if (c >= 4 && c <= 7) { if (c == 7) s->b440 = 0; else s->b440 = c + 1; } else { o->a = 1; o->b = 1; return; } } else { if (c <= 3) s->b440 = c + 1; else if (c >= 5 && c <= 7) s->b440 = c - 1; else { o->a = 1; o->b = 1; return; } } } else if (k->w12 & 0xC000) { if (k->w12 & 0x4000) { if (c == 0) s->b440 = 7; else if (c == 2) s->b440 = 3; else if (c == 3) s->b440 = 4; else if (c == 4) s->b440 = 5; else if (c == 5) s->b440 = 6; else if (c != 6) s->b440 = c - 1; } else { if (c == 7) s->b440 = 0; else if (c == 2) ; else if (c == 3) s->b440 = 2; else if (c == 4) s->b440 = 3; else if (c == 5) s->b440 = 4; else s->b440 = c + 1; } } o->a = 1; o->b = 1; stub_0062d71c(s, n, stub_0062cbbc(s, s->b440)); if (s->b440 != c) fn_000210fc(g_014a54b8->k120, g_0141f090); }
