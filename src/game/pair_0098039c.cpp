#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0097fdf0(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct E { int z[9]; int on; };struct S { char p[9740]; E e[256]; };
extern "C" E* fn_0098039c(S* s) { E* e = s->e; for (s16 i = 0; i < 256; i++, e++) if (!e->on) { stub_0097fdf0(e); return e; } return 0; }
