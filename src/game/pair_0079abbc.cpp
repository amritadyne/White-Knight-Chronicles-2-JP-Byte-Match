#include "wkc2.h"
#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, unsigned long);
template<int N> struct C { int a; s16 b; char p[2]; bool c, d, e, f; char r[N - 12]; void clr() { fn_00bc2f30(this, 0, sizeof *this); } void init() { a = 0; b = 1000; c = 0; d = 0; e = 0; f = 0; } }; struct S { char z[384]; C<48024> x, y; bool p, q; char z1[47433]; bool r, t; char z2[3]; int u; s16 v, w; };
extern "C" void fn_0079abbc(S* s) { s->p = 0; s->q = 0; s->x.clr(); s->y.clr(); s->x.init(); s->y.init(); s->r = 0; s->t = 0; s->u = 0; s->v = 0; s->w = 0; }
