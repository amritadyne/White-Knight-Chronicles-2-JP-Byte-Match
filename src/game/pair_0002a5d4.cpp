#include "wkc2.h"
#include "wkc2.h"
struct E { u32 x, y; char z[40]; }; struct T { char z0[64]; E e[7]; char z1[16]; u8 bits, n; bool has(u8 i) const { return (bits >> (u8)(7 - i)) & 1; } }; struct S { char z[24]; T* t; };
extern "C" { static void __attribute__((noinline)) stub_0002a4c0(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_0002a5d4(S* s, u32 k) { for (u32 i = 0; i < s->t->n; i++) if (((s->t->bits >> (u8)(7 - i)) & 1) && s->t->e[i].y == k) stub_0002a4c0(s, i); }
