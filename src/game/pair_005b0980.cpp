#include "wkc2.h"
struct T2 { u32 a, b; }; struct S { u32 z[3]; int n, cap; T2* v; };
extern "C" {
extern "C" void fn_005b0980(S* s, T2 t) { int n = s->n; if (n < s->cap) { s->v[n] = t; s->n = n + 1; } }
}
