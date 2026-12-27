#include "wkc2.h"
struct S { char p[304]; float lo, hi; char q[40]; float v; };
extern "C" int fn_0053bd9c(S* s, float d) { float v = d + s->v; if (d > 0.0f) { if (v >= s->hi) return 0; } else { if (v <= s->lo) return 0; } s->v = v; return 1; }
