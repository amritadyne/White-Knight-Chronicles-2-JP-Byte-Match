#include "wkc2.h"
extern "C" struct Q { char p[8]; int a; char q[32]; int b; }; struct K { char p[3196]; Q q; }; struct S { int z; K* k; }; extern "C" Q* fn_0040c280(S* s) { Q* q = &s->k->q; if (q->a == 0 && q->b != 0) return q; return 0; }
