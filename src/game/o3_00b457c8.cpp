extern "C" void stub_any();
#include "wkc2.h"
struct A_00b457c8 { int x[22]; }; struct T_00b457c8 { int x[30]; A_00b457c8 s; char y[13792]; int n; int w; A_00b457c8 a[4]; } __attribute__((aligned(128)));
void f_00b457c8(T_00b457c8* t) { t->a[t->n++] = t->s; }
// as ._Z10f_00b457c8P10T_00b457c8 00b457c8
