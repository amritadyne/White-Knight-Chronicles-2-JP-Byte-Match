#include "wkc2.h"
extern "C" struct Q { char p[17344]; u32 a, b, c; }; struct S { Q* q; }; extern "C" void fn_0028bc1c(S* s) { Q* q = s->q; u32 v = q->b; if (v > 2) v = 3; q->a = q->c = v; }
