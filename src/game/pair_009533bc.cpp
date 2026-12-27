#include "wkc2.h"
struct P { int k; }; struct E { P* p; int z[2]; }; struct S { char p[1400]; E e[16]; u16 n; };
extern "C" int fn_009533bc(S* s, int k) { u16 n = s->n; for (u16 i = 0; n > i; i++) if (s->e[i].p->k == k) return 1; return 0; }
