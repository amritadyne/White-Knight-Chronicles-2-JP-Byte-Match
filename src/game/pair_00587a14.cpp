#include "wkc2.h"
struct E { u8 a, b, c, d, e, f, g, h; void set(const E& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; f = o.f; g = o.g; h = o.h; } }; struct T { E e[8]; int n; }; struct Q { char p[1020]; T t; }; struct S { Q* q; };
extern "C" void fn_00587a14(S* s, const E* v) { T* t = &s->q->t; E* e = &t->e[t->n]; e->set(*v); t->n++; }
