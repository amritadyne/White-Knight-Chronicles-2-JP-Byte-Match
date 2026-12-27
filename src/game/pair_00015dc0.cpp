#include "wkc2.h"
extern "C" struct S { int a, b, c; union { int w; struct { u8 x, y; }; }; }; extern "C" void fn_00015dc0(S* s) { s->w = 0; s->a = 2; s->b = 1; s->c = 1; s->x = 1; s->y = 1; }
