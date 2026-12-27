#include "wkc2.h"
struct S;
extern "C" { static void __attribute__((noinline)) stub_0003fbf4(S* a0) { __asm__ volatile ("" : : "r"(a0)); } }
struct E { int t; int v; E(int a, int b) : v(b), t(a) { } }; struct S { char z[24]; E* e; };
extern "C" void fn_0003fc70(S* s, int v) { stub_0003fbf4(s); E* e = s->e; e->v = v; e->t = 3; s->e = e + 1; }
