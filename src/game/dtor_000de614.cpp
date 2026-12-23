#include "wkc2_ref.h"

extern "C" { void fn_0002b478(void*, int); void fn_00bc2f30(void*, int, u32); }
struct A7_000de614 { int a, b, c, d, e, f, g; void cl() { a = 0; b = 0; c = 0; d = 0; e = 0; f = 0; g = 0; } };
struct A4_000de614 { int a, b, c, d; void cl() { a = 0; b = 0; c = 0; d = 0; } };
struct T_000de614 { Res r; int a, b; A7_000de614 s; A4_000de614 t, u; int v; char w[12]; char z[260]; int x, y, q; };
extern "C" void fn_000de614(T_000de614* t) { t->r = Res(); t->a = 0; t->b = 0; t->s.cl(); t->t.cl(); t->u.cl(); t->v = 0; fn_0002b478(t->w, 2); fn_00bc2f30(t->z, 0, 260); t->x = 0; t->y = 0; t->q = 0; }
// as .fn_000de614 000de614
