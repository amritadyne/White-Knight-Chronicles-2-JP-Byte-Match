#include "wkc2.h"
struct T { bool e[1120]; int a, b; }; struct Q { char p[21200]; T t; }; struct S { Q* q; };
extern "C" u32 fn_00575f8c(S* s, u32 k) { T* t = &s->q->t; int n; if (0 > t->a && t->b < 0) n = -1; else { u32 x_1 = t->b; __typeof__(x_1) x_0 = t->b; n = x_0 - t->a; if (0 > n) n += 40;} if (n == -1) return -1; return (k + t->a) % 40; }
