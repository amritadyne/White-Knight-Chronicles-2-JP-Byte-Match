extern "C" void stub_any();
#include "wkc2.h"
struct A { int x[30]; }; struct T { A s; char y[13884]; int n; char w[352]; A a[4]; } __attribute__((aligned(128)));
void f(T* t) { t->a[t->n++] = t->s; }
// as ._Z1fP1T 00b411b0
