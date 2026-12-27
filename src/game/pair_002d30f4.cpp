#include "wkc2.h"
struct G { u32 a; }; struct B { G* g; }; struct E { int k; B* b; u32 o; E* n; }; struct S { int z[2]; E* h; };
extern "C" u32 fn_002d30f4(S* s, int k) { for (E* e = s->h; e; e = e->n) if (e->k == k) return e->b->g->a + e->o; return 0; }
