#include "wkc2.h"
struct E;
extern "C" { static void __attribute__((noinline)) stub_0096a954(E* a0, float a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
struct E { int z; int k; char p[104]; }; struct S { E* e; int n; };
extern "C" void fn_0096ac00(S* s) { E* e = s->e; int n = s->n; for (int i = 0; i < n; i++, e++) if (e->k < 0) stub_0096a954(e, 1.0f); }
