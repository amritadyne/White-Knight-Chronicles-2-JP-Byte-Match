#include "wkc2.h"
#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char z[280]; u32 id; char y[60]; int st; };
extern "C" { static void __attribute__((noinline)) stub_0066c16c(S* p0, E* p1, u32 p2, int p3, float p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "f"(p4)); } }
extern "C" { void fn_00044044(E*, void*, u32, float); u8 fn_0004ff0c(E*, void*, u32); }
extern "C" int fn_0066cbac(S* s, int z, E* e) { void* r = e->r; int k = s->st; if (k == 1) { stub_0066c16c(s, e, 727, 0, 1.0f); stub_0066c16c(s, e, 229, 0, 1.0f); stub_0066c16c(s, e, s->id, 1, 1.0f); stub_0066c16c(s, e, 1052, 0, 1.0f); stub_0066c16c(s, e, 1014, 0, 1.0f); fn_00044044(e, r, 142, 1.0f); s->st = 2; return 4; } if (k == 2) { if (!fn_0004ff0c(e, r, 727)) s->st = 3; return 4; } if (k == 3) { s->st = 1; return 5; } return 4; }
