#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct P5 { P5() {} char p0[272]; Mm m; };
struct S { S() {} char p0[6216]; P5* p; char p1[180]; u32 id; char p2[24]; s16 w; char p3[10]; s16 x, y; };
extern "C" { void fn_0004e4d4(Mm*, void*, u32, s16, s16); s16 fn_0004e7d0(Mm*, void*, u32); }
extern "C" void fn_0080fbf8(S* s) { P5* p = s->p; if (!(p)) return; Mm* m = &p->m; void* h = m->h; u64 x_0; int id = s->id; x_0 = s->y; __typeof__(s->x) x_1 = s->x; fn_0004e4d4(m, h, id, x_1, x_0 + 55); s->w = fn_0004e7d0(m, h, id);}
