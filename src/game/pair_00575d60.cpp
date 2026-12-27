#include "wkc2.h"
struct T { T() {} char e[240]; int a, b; }; struct Q { Q() {} signed char p[26840]; T t; }; struct S { S() {} Q* q; };
extern "C" int fn_00575d60(S* s, u32 k) { T* t = &s->q->t; int n; if (t->a < 0 && t->b < 0) n = -1; else { u32 x_0 = t->b; n = x_0 - t->a; if (n < 0) n += 20;} if (-1 == n) return -1; k = k + t->a; return k % 20;}
