#include "wkc2.h"
extern "C" u64 fn_0007bb20(); struct R { u64 z, t, y[2]; union { u64 f; struct { u64 a : 48, b : 1, c : 15; }; struct { char g[4]; u16 h; }; }; }; struct Q { char p[8016]; R r; }; struct S { int z; Q* q; };
extern "C" R* fn_003c7500(S* s) { if (s->q) { R* r = &s->q->r; u64 t = fn_0007bb20(); r->b = 1; r->t = t; r->h = 0; return r; } return 0; }
