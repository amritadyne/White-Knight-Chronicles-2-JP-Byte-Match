extern "C" void stub_any();
#include "wkc2.h"
struct A { int x[22]; }; struct T { int x[30]; A s; char y[13792]; int n; int w; A a[4]; } __attribute__((aligned(128)));
void f(T* t) { t->a[t->n++] = t->s; }
// as ._Z1fP1T 00b457c8
