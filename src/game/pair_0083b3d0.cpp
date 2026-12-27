#include "wkc2.h"
extern "C" struct C3 { u8 a, b, c; void clr() { a = 0; b = 0; c = 0; } }; struct S { char p[125]; C3 c; struct { int a, b, c; } x; char q[1036]; u32 a : 1, b : 1, d : 30; }; extern "C" void fn_0083b3d0(S* s) { s->c.clr(); s->x.a = 0; s->x.b = 0; s->x.c = 0; s->b = 0; }
