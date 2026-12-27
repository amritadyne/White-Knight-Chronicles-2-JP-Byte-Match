#include "wkc2.h"
#include "wkc2.h"
static inline bool tb(bool b) { return b; } static inline int ti(int b) { return b; }
struct S { char p0[1208]; float a, b, r, t, w, d, e, f; union { u8 st; struct { u64 z0 : 48, f0 : 1, f1 : 1, f2 : 1, f3 : 1, z1 : 12; }; }; u64 y0 : 5, y1 : 1, y2 : 58; };
extern "C" int fn_00bc39c0();
extern "C" void fn_0017c358(S* s) { if (ti(s->f1) && s->st == 4) { if (ti(s->f2)) { s->t = 0; s->f2 = 0; s->w = (float)(fn_00bc39c0() % (int)s->f) / 100.0f + s->e;} else if (s->t >= s->w) { s->st = 1; s->t = 0; s->f2 = 1; } } }
