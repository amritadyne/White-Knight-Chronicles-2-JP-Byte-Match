#include "wkc2.h"
#include "wkc2.h"
extern int g_014f8e40; struct E { char z[64]; int k; char z1[44]; int a; u16 b, c; char z2[2196]; }; struct S { E e[7]; char p0[60]; int cur; };
extern "C" { static void __attribute__((noinline)) stub_003340b0(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_0033433c(S* s, int k) { g_014f8e40 = 0; int c = s->cur; E* e = &s->e[c]; if (!e->k) e->b = 2; else { e->a = 0; e->b = 3; e->c = 0; if (c > 3) stub_003340b0(s, c); } s->cur = k; }
