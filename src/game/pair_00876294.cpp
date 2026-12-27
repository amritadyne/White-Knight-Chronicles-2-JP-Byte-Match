#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct S { char p0[124]; int a, b; u32 on : 1; u32 z9 : 31; };
extern "C" { int fn_00bc8dd0(Mm*, void*, u32, int); int fn_00bc8a00(Mm*, void*, u32, int, int); }
extern "C" void fn_00876294(S* s, Mm* m) { if (!m) return; void* h = m->h; if (s->on) return; s->a = fn_00bc8dd0(m, h, 145, 120); s->b = fn_00bc8a00(m, h, 540, 5, 120); s->on = 1; }
