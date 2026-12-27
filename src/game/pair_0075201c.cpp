#include "wkc2.h"
struct E { char p[404]; void* r; }; struct P { char z[14716]; int k; }; struct S { char z[224]; P* p; char y[464]; u32 id; char x[28]; bool a; char w[112092]; bool b; char v[91372]; bool c; char u[207753]; union { u32 c2; struct { u32 f0 : 24, f1 : 1, f2 : 1, f3 : 6; }; }; }; extern "C" void fn_0004dfc8(E*, void*, u32, int, int);
extern "C" { static void __attribute__((noinline)) stub_0074e8c4(S* a0, E* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" int fn_0075201c(S* s, int z, int y, E* e) { void* r = e->r; s->b = true; if (s->a && s->c) { stub_0074e8c4(s, e); fn_0004dfc8(e, r, s->id, 1, 0); bool a = s->f1; bool b = s->f2; if (!b && !a) { fn_0004dfc8(e, r, 853, 1, 0); fn_0004dfc8(e, r, 900, 1, 0); fn_0004dfc8(e, r, 916, 1, 0); } } return (s->p->k == 19) * 2 + 1; }

