#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct S { char p0[192]; int a, b; char p1[56]; u32 on : 1; u32 z9 : 31; char p2[268]; s16 p; char p3[10]; s16 q; };
extern "C" { int fn_00bc8dd0(Mm*, void*, u32, int); int fn_00bc8a00(Mm*, void*, u32, int, int); }
extern "C" int fn_008e3ce0(S* s, Mm* m) { if (!m) return 0; void* h = m->h; if (s->on) return 1; s->on = 1; s->a = fn_00bc8a00(m, h, s->q, 2, 300); s->b = fn_00bc8dd0(m, h, s->p, 300); return 1; }
