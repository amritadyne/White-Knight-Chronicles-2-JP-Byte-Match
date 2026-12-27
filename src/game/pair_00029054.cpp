#include "wkc2.h"
#include "wkc2.h"
struct E { char z[1664]; u8 a; char z1[7]; u32 id; int z2; int b, c; u8 d; char z3[3]; }; struct S { char z[20200]; E e[4]; }; extern "C" { void fn_00035cc0(u32); void fn_00bc2f30(void*, int, u32); }
extern "C" { static void __attribute__((noinline)) stub_00018740(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_00029054(S* s, int i) { if (s->e[i].id != -1) { fn_00035cc0(s->e[i].id); stub_00018740(s, s->e[i].id); E* e = &s->e[i]; fn_00bc2f30(e, 0, sizeof(E)); e->id = -1; e->a = 1; e->b = -1; e->c = -1; e->d = 1; } }
