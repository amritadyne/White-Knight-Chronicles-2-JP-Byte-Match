#include "wkc2.h"
struct S { char p[1240]; union { struct { u8 a, b; }; struct { u64 h : 48, i : 1, j : 1, l : 1, m : 13; }; }; };
extern "C" void fn_0017bc54(S* s, int k) { if (!k) { s->j = 0; return; } s->i = 1; s->j = 1; s->b = 4; s->l = 1; }
