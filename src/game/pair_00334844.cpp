#include "wkc2.h"
#include "wkc2.h"
struct E { char z[112]; u32 t; u16 st, b; char z1[2196]; }; struct S { E e[7]; }; extern "C" void fn_000418dc(E*, int);
extern "C" { static void __attribute__((noinline)) stub_003340b0(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_00334844(S* s, int k, int f) { E* e = &s->e[k]; if (e->st == 2) { e->st = 3; e->b = 0; u32 r = e->t % 1000000; if (f || r) { fn_000418dc(e, r); e->t = 0; } } if (k > 3) stub_003340b0(s, k); }
