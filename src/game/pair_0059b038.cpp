#include "wkc2.h"
struct E { int z, k, p[6]; }; struct S { E* b; int z; E* e; }; struct T { E* a[192]; int n; };
extern "C" void fn_0059b038(S* s, T* t) { E* n = s->e; for (E* e = s->b; n > e; e++) if (e->k) t->a[t->n++] = e; }
