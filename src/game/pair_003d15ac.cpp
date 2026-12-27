#include "wkc2.h"
struct E { int a, y, b, z[9]; }; struct H { int n, z[3]; E e[1]; }; struct S { int z; H* h; };
extern "C" E* fn_003d15ac(S* s, int k) { H* h = s->h; if (!h || k < 0) return 0; E* e = h->e; E* end = e + h->n; for (; e < end; e++) if (e->a) if (e->b) if (k-- == 0) return e; return 0; }
