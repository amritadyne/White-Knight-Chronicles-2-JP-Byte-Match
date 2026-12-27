#include "wkc2.h"
struct Q { char p[4374]; u8 a, b; }; struct S { char p[40]; Q* q; };
extern "C" int fn_008e5e34(S* s, u8* o) { Q* q = s->q; if (q->a) *o = 1; else *o = 0; if (q->b) *o = 1; else *o = 0; return 1; }
