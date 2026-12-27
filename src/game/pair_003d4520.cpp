#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_003d4270(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct E { u32 k; int z[11]; }; struct H { u32 n; int z[3]; E e[1]; }; struct S { int z; H* h; };
extern "C" void fn_003d4520(S* s) { for (u32 i = 0; i < s->h->n; i++) stub_003d4270(s, s->h->e[i].k); }
