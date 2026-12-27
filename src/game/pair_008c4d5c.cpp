#include "wkc2.h"
struct E { int k; char p[436]; }; struct S { E* e; u16 n; };
extern "C" E* fn_008c4d5c(S* s, int x) { E* e = s->e; if (!e) return 0; for (u16 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
