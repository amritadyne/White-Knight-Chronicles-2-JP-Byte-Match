#include "wkc2.h"
extern "C" struct S { int a, b, c; union { int w; struct { s16 h, i; }; }; union { int x; s16 j; }; }; extern "C" void fn_0042bb68(S* s) { s->a = 0; s->b = 0; s->c = 0; s->w = 0; s->x = 0; s->h = -1; s->i = -1; s->j = -1; }
