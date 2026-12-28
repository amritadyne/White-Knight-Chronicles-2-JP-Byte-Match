#include "wkc2.h"
struct E { u16 z[3]; u16 k; u32 y; float t; }; struct S { char p[774392]; int h; u8 st; }; extern "C" void fn_001448d8(int); extern "C" static void __attribute__((noinline)) stub_000f9e34(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_000f9eec(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" int fn_00100c2c(S* s, E* e) { switch (e->k) { case 1: if (s->st != 1) { if (s->st == 2 || s->st == 5) { e->k = 2; } else { if (s->st == 3) { stub_000f9e34(s); return 1; } if (s->st == 8) return 1; stub_000f9e34(s); return 1; } } e->t = 0.0f; return 0; case 2: if (s->st != 5) return 1; if (e->t > 15.0f) { stub_000f9eec(s, 7); fn_001448d8(s->h); s->h = -1; return 1; } return 0; case 3: return 1; } return 0; }
}
