#include "wkc2.h"
struct S { int k; char p[364]; u8 a, b; };
extern "C" void fn_000dbc40(S* s, int* k) { switch (*k) { case 1: *k = 2; break; case 3: *k = 0; break; } if (s->k == 2 && !s->b) { s->b = 1; s->a = 1; } }
