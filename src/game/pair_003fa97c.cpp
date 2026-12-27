#include "wkc2.h"
struct Q { char p[128]; int n; }; struct S { int z; Q* q; };
extern "C" void fn_003fa97c(S* s, int n) { if (n >= 0) s->q->n = n; if (s->q->n > 999999999) s->q->n = 999999999; }
