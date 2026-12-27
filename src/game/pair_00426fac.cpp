#include "wkc2.h"
struct E { char p[4]; int k; char q[16]; }; struct S { char p[2376]; E* e; char q[2]; u16 n; };
extern "C" E* fn_00426fac(S* s, int x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
