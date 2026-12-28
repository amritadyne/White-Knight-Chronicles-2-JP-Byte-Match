#include "wkc2.h"
struct K { u16 a; u16 b; u32 c; }; struct E { u16 a; char p[6]; u32 c; char q[8]; }; struct S { char p[40]; E e[240]; u16 ix[240]; K k[4][240]; u16 n, m; };
extern "C" {
extern "C" void fn_009bdab8(S* s) { u16 m = s->m; if (m > 3) return; K* k = s->k[m]; for (u32 i = 0; i < s->n; i++, k++) { E* e = &s->e[(short)s->ix[i]]; k->a = e->a; k->c = e->c; k->b = s->ix[i]; } s->m++; }
}
