#include "wkc2.h"
struct E { int a, b, k, c[4]; }; struct S { char p[62]; u8 n; char q[65]; E e[8]; E* find(int x) { for (int i = 0; i < n; i++) if (e[i].k == x) return &e[i]; return 0; } };
extern "C" E* fn_0039cda8(S* s, int x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
