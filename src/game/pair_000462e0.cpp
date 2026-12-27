#include "wkc2.h"
struct V { int a, b, c, d, e, f, g; void z() { g = f = e = d = c = b = a = 0; } V() { z(); } }; struct S { int a, b, c, d; V x, y; u8 f; };
extern "C" void fn_000462e0(S* s) { s->a = 0; s->b = 0; s->c = 0; s->d = 0; s->x.z(); s->y.z(); s->f = 0; }
