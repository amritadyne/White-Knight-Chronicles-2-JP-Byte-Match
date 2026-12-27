#include "wkc2.h"
struct E { char p[8]; u16 k; char q[302]; E* n; }; struct S { char p[11684]; E* h; };
extern "C" void fn_002bdc00(S* s, int k, int* o) { *o = 1; if (k == 0xffff) return; for (E* e = s->h; e; e = e->n) if (e->k == k) { *o = 0; return; } return; }
