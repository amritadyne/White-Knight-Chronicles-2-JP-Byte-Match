#include "wkc2.h"
struct Q { char p[2012]; u32 f; char q[18916]; int n; }; struct S { char p[17244]; u8 k; char q0[3971]; Q q; Q* g() { return &q; } };
extern "C" int fn_0011dfd4(S* s) { Q* q = &s->q; if (!(q->f & 1)) { s->k = 0; return 0; } if (q->n != 256) s->k = 1; return 1; }
