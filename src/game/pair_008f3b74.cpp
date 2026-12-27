#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char z[272]; E e; }; struct T { int a[6]; }; extern "C" { extern const T g_011bb730; void fn_00bc8110(E*, void*, u32, int, int);
extern "C" void fn_008f3b74(S* s) { T t = g_011bb730; E* e = &s->e; if (e) { void* r = e->r; for (int* p = t.a; *p >= 0; p++) fn_00bc8110(e, r, *p, 1, 0); } } }
