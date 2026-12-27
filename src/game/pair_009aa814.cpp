#include "wkc2.h"
struct E { int a, k, b; }; struct S { E* e; u16 m, n; E* find(int x) { for (int i = 0; i < n; i++) if (e[i].k == x) return &e[i]; return 0; } };
extern "C" E* fn_009aa814(S* s, int x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
