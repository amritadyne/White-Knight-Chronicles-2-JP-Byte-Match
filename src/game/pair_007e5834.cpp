#include "wkc2.h"
#include "wkc2.h"
struct E { u32 a, b; u8 c, d, e; void cl() { a = 0; b = 0; c = 0; d = 0; e = 0; } }; struct S { char p0[4868]; E* p; u16 n; };

extern "C" void fn_007e5834(S* s, u32 a, u32 b, u8 c, u8 d, u8 e) { s->p[s->n].cl(); s->p[s->n].a = a; s->p[s->n].b = b; s->p[s->n].c = c; s->p[s->n].d = d; s->p[s->n].e = e; s->n++; }
