#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct P5 { char p0[304]; Mm m; };
struct S { char p0[36]; P5* p; char p1[9]; u8 b; char p2[74]; u8 n; char p3[23]; u32 id; char p4[1036]; s16 x, y; };
extern "C" void fn_00bc8cc0(Mm*, void*, u32, int, s16*, s16*);
extern "C" void fn_0083b108(S* s, u8 k) { Mm* m = &s->p->m; if (!m) return; void* h = m->h; if (s->n == k) { fn_00bc8cc0(m, h, 764, 0, &s->x, &s->y); s->x += 56; } else { fn_00bc8cc0(m, h, (u8)(k * 8 + s->b) + s->id, 0, &s->x, &s->y); s->x -= 28; } s->y -= 28; }
