#include "wkc2.h"
extern "C" struct A { int a, b, c, d; }; struct S { char p[56]; A v; }; extern "C" { void fn_000d0178(S* s) { A* a = &s->v; a->a = 0; a->b = 0; s->v.c = 0; s->v.d = 0; } }