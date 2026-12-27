#include "wkc2.h"
struct S { char p[276]; int k; char q[128]; float c, a, b; float t; };
extern "C" void fn_006a58f0(S* s, float v, int b) { if (s->k == 3) return; s->b = v; s->t = 0; if (b) { s->k = 0; s->c = 0; } else { s->a = s->c; s->k = 3; } }
