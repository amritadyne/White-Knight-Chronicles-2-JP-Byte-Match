#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct P5 { char p0[5372]; int k; };
struct S { signed char p0[36]; P5* p; signed char p1[140]; u32 id; s16 z9; s16 a, b; s16 z8; float c; u8 on; };
extern "C" { void fn_00bc97e0(Mm*, void*, u32, float*, s16*, s16*, float); u8 fn_00bc8150(Mm*, void*, u32); }
extern "C" int fn_0092ef20(S* s, float t, Mm* m) { s->p->k = 3; void* h = m->h; fn_00bc97e0(m, h, 11, &s->c, &s->a, &s->b, t * 30.0f); if (s->on) { if (!fn_00bc8150(m, h, s->id)) { s->on = 0; return 4; } } return 3;}
