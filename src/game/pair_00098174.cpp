#include "wkc2.h"
struct T { char p[32]; int a, b; }; struct S { int z[2]; int m, y, hi, v, c, n; };
extern "C" void fn_00098174(S* s, const T* t) { if (--s->n < 0) s->n = 0; if (!(s->m & t->a)) s->n = 0; if (s->m & t->b) { if (++s->c > s->hi) s->n = s->v; } else s->c = 0; }
