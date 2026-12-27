#include "wkc2.h"
struct E { int a, k; char p[32]; }; struct S { char p[9740]; E e[256]; };
extern "C" E* fn_00980584(S* s, int x) { E* e = s->e; for (s16 i = 0; i < 256; i++, e++) if (e->k == x) return e; return 0; }
