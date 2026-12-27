#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char z[580]; u32 id; char y[36]; int st; };
extern "C" { static void __attribute__((noinline)) stub_007ad6a4(S* a0, E* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" { void fn_0004fb48(E*, void*, u32, float, float, float, int); u8 fn_0004ff0c(E*, void*, u32);
extern "C" int fn_007adf98(S* s, int z, E* e) { void* r = e->r; stub_007ad6a4(s, e); int k = s->st; if (k == 1) { fn_0004fb48(e, r, 2151, 0.0f, 1.0f, 0.5f, 4); fn_0004fb48(e, r, 756, 0.0f, 1.0f, 0.5f, 4); fn_0004fb48(e, r, s->id, 0.0f, 1.0f, 0.5f, 4); s->st = 2; return 2; } if (k == 2) { if (!fn_0004ff0c(e, r, 2151)) s->st = 3; return 2; } if (k == 3) { s->st = 1; return 3; } return 2; } }
