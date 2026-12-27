#include "wkc2.h"
extern "C" struct B7 { u8 a, b, c, d, e, f, g; void clr() { a = 0; b = 0; c = 0; d = 0; e = 0; f = 0; g = 0; } }; struct S { char p[8]; B7 v; u8 a, b; }; extern "C" void fn_001c3eec(S* s) { s->v.clr(); s->a = 0; s->b = 0; }
