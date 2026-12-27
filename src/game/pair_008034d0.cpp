#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char z[280]; E e; }; struct T { int a[8]; }; extern "C" { extern const T g_011ba3ac; void fn_0004dfc8(E*, void*, u32, int, int);
extern "C" void fn_008034d0(S* s) { T t = g_011ba3ac; E* e = &s->e; if (e) { void* r = e->r; for (int* p = t.a; *p >= 0; p++) fn_0004dfc8(e, r, *p, 1, 0); } } }
