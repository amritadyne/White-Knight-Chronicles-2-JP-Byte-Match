#include "wkc2.h"
struct E { char p[38]; u16 b, c; u16 z; int a; char q[16]; }; struct S { char p[28]; E* e; u32 n; int z; u32 i; };
extern "C" E* fn_000be294(S* s, int a, u16 b, u16 c) { E* e = s->e; if (!e) return e; if (!s->n) return 0; if (s->i >= s->n) return 0; for (u32 i = 0; i < s->n; i++, e++) if (e->a == a && e->b == b && e->c == c) return e; return 0; }
