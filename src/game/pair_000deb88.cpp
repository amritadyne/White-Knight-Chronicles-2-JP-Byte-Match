#include "wkc2.h"
struct S { float a, b, c; };
extern "C" int fn_000deb88(S* s, float a, float b) { float d = a * 30.0f; float e = b - s->a; if (d <= 0.0f) d = 30.0f; s->b = b; s->c = e / d; return 1; }
