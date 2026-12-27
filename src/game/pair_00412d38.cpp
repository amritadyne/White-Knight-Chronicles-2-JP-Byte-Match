#include "wkc2.h"
struct E { int z[10]; int k; int y[3]; }; struct A { E e[13]; }; struct B { char p[812]; E e[2]; }; struct S { int z; A* a; B* b; };
extern "C" E* fn_00412d38(S* s, int k) { if (!k) return 0; if (!s->a) return 0; if (!s->b) return 0; E* e = s->a->e; for (int i = 0; i < 13; i++, e++) if (e->k == k) return e; e = &s->b->e[0]; if (e->k == k) return e; e = &s->b->e[1]; if (e->k == k) return e; return 0; }
