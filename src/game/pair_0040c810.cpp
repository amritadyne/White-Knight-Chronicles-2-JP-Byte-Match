#include "wkc2.h"
struct Q { char p[8832]; u32 t[8]; }; struct S { u32 z; Q* q; }; extern "C" static void __attribute__((noinline)) stub_0040c7dc(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_0040c810(S* s, int n, u32* v) { stub_0040c7dc(s); if (!n || !v) return; for (int i = 0; i < 8; i++) { if (i == n) break; s->q->t[i] = v[i]; } }
}
