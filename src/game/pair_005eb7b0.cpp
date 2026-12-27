#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[5096]; float a, t, f; s16 n; u8 p, q; };
extern "C" void fn_005eb7b0(S* s, float d) { if (s->t >= 0.25f) { s->q = 0; if (s->a <= 0.0f) s->p = 0; return; } s->t += d * 2.0f; if (s->t >= 0.25f) s->t = 0.25f; float x = s->t * 4.0f * 30.0f; s->n = (int)x; s->f = x - s->n; }
