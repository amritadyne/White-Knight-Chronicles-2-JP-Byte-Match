#include "wkc2.h"
struct S;
extern "C" { static int __attribute__((noinline)) stub_00910858(S* a0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
struct E { char z[56]; s16 y, a, x, b; char z2[8]; u8 c; char z3[3]; }; struct S { char z[40]; E e[2]; }; extern "C" { void fn_00bc8090(E*);
extern "C" void fn_00910c74(S* s) { E* e = s->e; for (int i = 0; i < 2; i++, e++) { fn_00bc8090(e); e->c = 1; if (i == 0) { e->a = 2; e->b = 2; } else if (i == 1) { e->a = stub_00910858(s) > 4 ? 5 : stub_00910858(s); e->b = stub_00910858(s); e->y = 2; e->x = 2; } } } }
