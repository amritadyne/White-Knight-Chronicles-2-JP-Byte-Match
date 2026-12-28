#include "wkc2.h"
struct E { char p[8]; }; struct Q { char p[1020]; E e[8]; int n; }; struct S { Q* q; }; extern "C" bool fn_005c0b88(E*);
extern "C" {
extern "C" u32 fn_0058844c(S* s) { u32 c = 0; int n = s->q->n; for (int i = 0; i != n; i++) if (fn_005c0b88(&s->q->e[i])) c++; return c; }
}
