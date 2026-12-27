#include "wkc2.h"
struct E { int z; E* n; E* p; }; struct S { char p[6204]; E* h; char q[238]; u16 n; };
extern "C" int fn_0080ed20(S* s, E* e) { if (!e) return 0; if (!s->h) { s->h = e; s->n++; return 1; } E* p = s->h; while (p->n) p = p->n; p->n = e; e->p = p; s->n++; return 1; }
