#include "wkc2.h"
struct S { float v, e, d; };
extern "C" int fn_000deb18(S* s) { if (s->d != 0.0f) { s->v += s->d; if (s->d > 0.0f && s->v >= s->e) { s->v = s->e; s->d = 0.0f; return 1; } if (s->d < 0.0f && s->v <= s->e) { s->v = s->e; s->d = 0.0f; } } return 1; }
