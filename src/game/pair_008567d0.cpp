#include "wkc2.h"
struct W { char p[404]; u32 v; }; struct S { char p[1480]; int k; }; extern "C" { u8 fn_00bc8150(void*, u32, int); static void __attribute__((noinline)) stub_00856414(S* s, W* w, int a, int b) { __asm__ volatile ("" : : "r"(s), "r"(w), "r"(a), "r"(b)); } }
extern "C" int fn_008567d0(S* s, int z, W* w) { u32 v = w->v; if (s->k == 1) { s->k = 2; stub_00856414(s, w, 0, 0); return 2; } if (s->k != 2) { if (s->k != 3) return 2; s->k = 1; return 3; } if (fn_00bc8150(w, v, 22)) return 2; s->k = 3; return 2; }
