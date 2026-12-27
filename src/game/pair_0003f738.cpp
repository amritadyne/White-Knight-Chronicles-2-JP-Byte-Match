#include "wkc2.h"
extern "C" struct P2 { int b, c; }; struct R { u32 a; P2 v; }; struct S { char p[44]; R* t; int z; P2 v; }; extern "C" u32 fn_0003f738(S* s) { R* r = --s->t; __typeof__(r->v) x_0 = r->v; s->v = x_0; return r->a;}
