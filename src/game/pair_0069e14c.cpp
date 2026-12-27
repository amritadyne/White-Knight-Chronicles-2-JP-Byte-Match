#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char z[272]; E e; }; struct T { int a[10]; }; extern "C" { extern const T g_011b76a8; void fn_0004dfc8(E*, void*, u32, int, int);
extern "C" void fn_0069e14c(S* s) { T t = g_011b76a8; E* e = &s->e; if (e) { void* r = e->r; for (int* p = t.a; *p >= 0; p++) fn_0004dfc8(e, r, *p, 1, 0); } } }
