#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0097fda0(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct E { int z; int on; int y[7]; };struct S { char p[524]; E e[256]; };
extern "C" E* fn_00980320(S* s) { E* e = s->e; for (s16 i = 0; i < 256; i++, e++) if (!e->on) { stub_0097fda0(e); return e; } return 0; }
