#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0096ac80(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct E { int z; int k; char p[104]; }; struct S { E* e; int n; };
extern "C" void fn_0096ace8(S* s) { E* e = s->e; for (int i = 0; i < s->n; i++, e++) if (e->k < 0) stub_0096ac80(e); }
