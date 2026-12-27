#include "wkc2.h"
struct R { char p[312]; float f; }; struct Q { R* r; }; struct S { char p[5204]; Q* q; char r[36]; s16 a, b; };
extern "C" void fn_005f4eb0(S* s) { s->a = 17; s->b = 10; if (s->q && s->q->r) s->q->r->f = (float)s->a * 0.017453292f; }
