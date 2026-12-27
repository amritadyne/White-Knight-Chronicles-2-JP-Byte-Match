#include "wkc2.h"
struct Q { char p[1296]; int k; }; struct E { Q* q; int z[8]; int b; }; struct S { char p[9740]; E e[256]; };
extern "C" E* fn_00980948(S* s, int x) { if (!x) return 0; E* e = s->e; for (s16 i = 0; i < 256; i++, e++) if (e->b && e->q && e->q->k == x) return e; return 0; }
