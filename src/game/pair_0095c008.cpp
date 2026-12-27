#include "wkc2.h"
struct E { void* p; E* n; u32 on : 1, y : 31; }; struct S { int z[2]; E* e; int y; E* f; int x[2]; u32 m, n; };
extern "C" E* fn_0095c008(S* s) { E* r = 0; if (s->m > s->n) { r = &s->e[s->n]; s->n++; } else if (s->f) { r = s->f; s->f = r->n; r->p = 0; r->n = 0; r->on = 0; } return r; }
