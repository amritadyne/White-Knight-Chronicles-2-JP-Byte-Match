#include "wkc2.h"
extern "C" struct S { char p[1220]; int n; int z; float t; int y; int x; union { u64 q; struct { u8 a, b; }; struct { u64 h : 48, i : 1, j : 1, k : 14; }; }; }; extern "C" void fn_0017bbc4(S* s, u32 k) { s->i = k; int v = s->i; if (v) { s->n = 0; s->a = 1; } }
