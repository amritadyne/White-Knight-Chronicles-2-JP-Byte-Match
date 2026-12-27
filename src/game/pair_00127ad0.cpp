#include "wkc2.h"
#include "wkc2.h"
struct S { char z[5172]; int k; int r; }; struct T { int id; int (S::*f)(); }; extern T g_01420c90[];
extern "C" int fn_00127ad0(S* s, int* o) { int r = (s->*g_01420c90[s->k].f)(); if (r) { s->r = 1; *o = 1; return r; } *o = s->r; return r; }
