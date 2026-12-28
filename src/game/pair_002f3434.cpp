#include "wkc2.h"
struct O { char p[330]; u16 k; char q[372]; u64 z : 35; u64 b : 1; u64 y : 28; }; struct S { char p[268]; O* o; }; struct R { u32 z; int k; int a; }; extern "C" void fn_000bf4c8(S*, u32); extern "C" static void __attribute__((noinline)) stub_002e3494(O* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" int fn_002f3434(S* s, R* r) { switch (r->k) { case 928: { if (r->a != 0) s->o->b = 1; fn_000bf4c8(s, r->k); return 0; } case 2001: { stub_002e3494(s->o, 332, 0); s->o->k = 6101; return 0; } case 925: { fn_000bf4c8(s, 925); return 0; } default: { return 0; } } }
}
