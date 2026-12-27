#include "wkc2.h"
#include "wkc2.h"
struct E { char z[8]; union { int id; struct { u64 y : 32, f : 4, y1 : 28; }; }; char z1[5632]; }; struct S { char p0[272]; E e[40]; };
struct T5; struct X5 { char z[100]; T5* c; char z1[56]; S* s; }; extern X5* g_014fae3c; struct T5 { char p0[540]; int* a; int* b; int* p; };
extern "C" { int* fn_003103b8(T5*, u32); int* fn_0031059c(T5*); }
extern "C" void fn_002956e0(int o, int n) { S* s = g_014fae3c->s; for (int i = 0; i < 40; i++) { E* e = &s->e[i]; if (e->id == o) { e->id = n; e->f = 0; } } T5* t = g_014fae3c->c; if (t) { int* p = fn_003103b8(t, n); int* q = fn_0031059c(t); if (q && *q == o) { int* z = t->a; t->a = p; t->b = z; } if (t->p && *t->p == o) t->p = p; } }
