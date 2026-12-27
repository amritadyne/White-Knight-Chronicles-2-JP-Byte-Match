#include "wkc2.h"
struct E { int z; int on; u16 a, b; int y[5]; }; struct S { E* b; int z; E* e; }; struct O { E* p[192]; int n; };
extern "C" void fn_005a2754(S* s, u16 k, O* o) { E* end = s->e; for (E* e = s->b; e < end; e++) if (e->on && (e->a == k || e->b == k)) o->p[o->n++] = e; }
