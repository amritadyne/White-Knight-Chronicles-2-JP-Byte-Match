#include "wkc2.h"
extern "C" struct T { int z, k; }; struct L { T* a[192]; int n; void add(T* t) { a[n++] = t; } }; struct S { char p[16]; T* t; }; extern "C" void fn_005a2720(S* s, L* l) { T* p = s->t; if (p->k) l->a[l->n++] = p; }
