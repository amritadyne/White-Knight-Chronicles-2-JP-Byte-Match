#include "wkc2.h"
struct S { char p[260]; int k; char q[337]; u8 b; };
extern "C" int fn_008b34c0(S* s, u8* o) { switch (s->k) { case 1: *o = 1; break; case 2: *o = 1; break; } if (s->b) *o = 1; return 1; }
