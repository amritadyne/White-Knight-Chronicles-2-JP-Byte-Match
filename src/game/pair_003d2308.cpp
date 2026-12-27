#include "wkc2.h"
struct E { char p[14]; u16 h; char q[8]; }; struct Q { char p[6160]; int n; int z; E e[8]; }; struct S { int z; Q* q; };
extern "C" u32 fn_003d2308(S* s) { Q* q = s->q; if (!q) return 0; E* e = q->e; E* z = q->e + q->n; u32 n = 0; for (; e < z; e++) n += e->h; return n; }
