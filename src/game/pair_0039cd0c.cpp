#include "wkc2.h"
struct E { int k, v; }; struct S { char p[61]; u8 n; E e[8]; E* find(int x) { for (int i = 0; i < n; i++) if (e[i].k == x) return &e[i]; return 0; } };
extern "C" E* fn_0039cd0c(S* s, int x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
