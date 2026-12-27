#include "wkc2.h"
struct E { int k; char p[12]; }; struct S { char p[26]; u16 n; int q[2]; E* e; };
extern "C" E* fn_00445694(S* s, int x) { E* e = s->e; for (u16 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
