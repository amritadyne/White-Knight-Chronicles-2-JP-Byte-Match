#include "wkc2.h"
struct E { u32 a, b, c; }; struct S { char p[29440]; E e[162]; char q[7]; u8 n; };
extern "C" {
extern "C" int fn_002388b8(S* s, E* x) { u8 n = s->n; if (n > 3) return 0; for (u32 i = 0; i < n; i++) if (s->e[i].a == x->a) { s->e[i] = *x; return 1; } s->e[n] = *x; s->n = n + 1; return 1; }
}
