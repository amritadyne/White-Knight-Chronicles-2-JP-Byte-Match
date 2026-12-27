#include "wkc2.h"
#include "wkc2.h"
struct E { char z[93956]; }; struct S { E e[2]; int a, b, c, d; };
extern "C" { static void __attribute__((noinline)) stub_0001203c(E* p0, u32 p1, u32 p2, u32 p3, u32 p4, u32 p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); } }
extern "C" void fn_00012174(S* s, u32 a, u32 b, u32 c, u32 d, u32 e) { for (s64 i = 0; i != 2; i++) stub_0001203c(&s->e[i], a, b, c, d, e); s->a = 0; s->b = 0; s->c = 0; s->d = 0; }
