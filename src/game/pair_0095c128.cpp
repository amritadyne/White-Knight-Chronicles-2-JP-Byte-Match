#include "wkc2.h"
struct E { int a, b; u32 on : 1, x : 31; }; struct S { int z[2]; E* e; int y[4]; int n; };
extern "C" { static void __attribute__((noinline)) stub_0095c104(S* a0, E* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" void fn_0095c128(S* s) { int n = s->n; E* e = s->e; for (int i = 0; i != n; i++, e++) if (e->a && e->on) { e->on = 0; e->a = 0; e->b = 0; stub_0095c104(s, e); } }
