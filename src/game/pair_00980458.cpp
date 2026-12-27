#include "wkc2.h"
struct E { int a[9], k; }; struct S { char p[9740]; E e[256]; };
extern "C" E* fn_00980458(S* s, int x) { if (!x) return 0; E* e = s->e; for (s16 i = 0; i < 256; i++, e++) if (e->k == x) return e; return 0; }
