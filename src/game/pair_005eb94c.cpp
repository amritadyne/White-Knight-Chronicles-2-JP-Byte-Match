#include "wkc2.h"
struct S { char p[5132]; u32 a[16]; s8 n; };
extern "C" u32 fn_005eb94c(S* s) { u32 r = 0; if (s->n > 0) { s->n--; r = s->a[s->n]; s->a[s->n] = 0; } return r; }
