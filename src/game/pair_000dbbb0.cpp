#include "wkc2.h"
struct V { float x, y, z, w; void clr() { x = 0; y = 0; z = 0; w = 0; } }; struct S { int i0, i4, i8; float f12, f16; V a, b, c; float f68, f72; V d; char p[276]; u8 b368, b369; };
extern "C" void fn_000dbbb0(S* s) { s->i0 = 0; s->i4 = 0; s->i8 = 0; s->f12 = 0; s->f16 = 0; s->a.clr(); s->b.clr(); s->c.clr(); s->f68 = 0; s->f72 = 0; s->d.clr(); s->b368 = 0; s->b369 = 0; }
