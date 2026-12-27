#include "wkc2.h"
struct S { char p[12261]; u8 a, b, c, d, e, f, g, h; };
extern "C" int fn_00804b28(S* s, u8* o) { if (s->e || s->g || s->f || s->h) *o = 1; if (s->a || s->b) *o = 1; return 1; }
