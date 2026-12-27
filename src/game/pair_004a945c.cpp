#include "wkc2.h"
struct E { int a; s8 k; }; struct S { int z[11]; u32 n; E* e; };
extern "C" E* fn_004a945c(S* s, s8 k, u16 n) { if (!s->n || s->n <= n) return 0; int j = 0; E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == k) { if (j == n) return e; j++; } return 0; }
