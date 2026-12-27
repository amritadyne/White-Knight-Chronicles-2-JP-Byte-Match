#include "wkc2.h"
struct E { E* n; }; struct S { int z; void* a; u32 b; E* h; E* t; u32 n; u32 u; };
extern "C" E* fn_000be32c(S* s) { if (!s->a) return 0; if (!s->b) return 0; E* e = s->h; if (!e) return e; if (!s->n) return 0; s->n--; s->h = e->n; e->n = 0; s->u++; if (!s->h) s->t = 0; return e; }
