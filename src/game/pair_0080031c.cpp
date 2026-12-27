#include "wkc2.h"
struct S { char p[188]; int k; char q[16]; bool a : 1; u32 z : 2; bool b : 1; u32 y : 28; };
extern "C" int fn_0080031c(S* s, u8* o) { if (s->a || s->b || s->k == 9) *o = 1; return 1; }
