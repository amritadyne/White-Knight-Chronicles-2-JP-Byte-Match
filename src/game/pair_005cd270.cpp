#include "wkc2.h"
struct S { float a, b, d; };
extern "C" int fn_005cd270(S* s, float t, float v, int on) { if (!on && s->d != 0.0f) return 0; t *= 30.0f; float d = v - s->a; if (t <= 0.0f) t = 30.0f; s->d = d / t; s->b = v; return 1; }
