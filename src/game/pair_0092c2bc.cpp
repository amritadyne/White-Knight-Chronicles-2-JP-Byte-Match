#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char z[272]; E e; }; struct T { int a[9]; }; extern "C" { extern const T g_011bb9ec; void fn_00bc8110(E*, void*, u32, int, int);
extern "C" void fn_0092c2bc(S* s) { T t = g_011bb9ec; E* e = &s->e; if (e) { void* r = e->r; for (int* p = t.a; *p >= 0; p++) fn_00bc8110(e, r, *p, 1, 0); } } }
