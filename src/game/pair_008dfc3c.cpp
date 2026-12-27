#include "wkc2.h"
struct H; struct S { char z[4284]; int a; char y[88]; bool b; char x[3]; int c; }; struct G { char z[76]; H* h; }; extern G* g_014a54b8; extern "C" { void fn_00bc93f0(H*, int, int); void fn_00bc9400(H*, int, int, int, int); }
extern "C" { static void __attribute__((noinline)) stub_008dfa00(S* a0, int a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" void fn_008dfc3c(S* s) { H* h = g_014a54b8->h; if (h) { fn_00bc93f0(h, 2, 1); fn_00bc9400(h, 2, 32, 1, 1); } s->a = 2; s->b = 0; s->c = 0; stub_008dfa00(s, 0); }
