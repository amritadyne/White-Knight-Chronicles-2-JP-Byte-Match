#include "wkc2.h"
#include "wkc2.h"
struct S; struct E { int k; int st; char z[40]; int id; int z1; float t; int z2; }; struct S { E e[20]; };
extern "C" { static void __attribute__((noinline)) stub_0012abe0(S* p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_0012b0ec(S* s, float dt) { for (s64 i = 0; i != 20; i++) { E* e = &s->e[i]; if (e->id && e->st == 0 && e->k == 2) { e->t += dt; if (e->t > 45.0f) stub_0012abe0(s, e); } } }
