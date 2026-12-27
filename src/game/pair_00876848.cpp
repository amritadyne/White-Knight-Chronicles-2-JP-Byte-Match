#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; extern "C" void fn_00bc8110(Mm*, void*, u32, int, u8);
struct P5 { char z[304]; Mm m; }; struct S { char p0[36]; P5* p; };
extern "C" void fn_00bc8680(Mm*, void*, u32, float);
extern "C" void fn_00876848(S* s, bool b) { Mm* m = &s->p->m; void* h = m->h; fn_00bc8110(m, h, 528, 1, b); fn_00bc8110(m, h, 449, 1, !b); if (b) { fn_00bc8680(m, h, 528, 1.0f); fn_00bc8680(m, h, 449, 1.0f); } }
