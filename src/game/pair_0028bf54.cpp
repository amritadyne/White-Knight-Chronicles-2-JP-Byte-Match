#include "wkc2.h"
struct E { u8 a, b; u16 c; int d; u8 e; int f; char p[5760]; void clr() { a = 0; b = 0; e = 0; c = 0; d = -1; f = 0; } }; struct S { char p[16]; E e[3]; int a, b, c; };
extern "C" void fn_0028bf54(S** pp) { S* s = *pp; for (int i = 0; i < 3; i++) s->e[i].clr(); s->a = 0; s->c = 0; s->b = 0; }
