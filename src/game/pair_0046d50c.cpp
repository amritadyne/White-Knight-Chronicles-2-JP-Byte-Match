#include "wkc2.h"
struct K { int z; int k; }; struct E { int z[3]; K* p; }; struct S { char p[12]; E* e; char q[12]; u32 n; };
extern "C" E* fn_0046d50c(S* s, const K* k) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->p->k == k->k) return e; return 0; }
