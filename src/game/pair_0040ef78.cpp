#include "wkc2.h"
struct TB { char p[8832]; int h[8]; }; struct S { u32 z; TB* t; }; extern "C" { extern char g_0040ef78_9[]; int fn_000769b4(void*, u32, int, int, int, int); } extern "C" static void __attribute__((noinline)) stub_0040c7dc(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_0040ef78(S* s, int n, u32* t) { stub_0040c7dc(s); if (!n || !t) return; for (int i = 0; i < 8; i++) { if (i == n) break; s->t->h[i] = fn_000769b4(g_0040ef78_9, t[i], 0, -1, 0, 0); } }
}
