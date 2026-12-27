extern "C" void stub_any();
#include "wkc2.h"
struct A_00b411b0 { int x[30]; }; struct T_00b411b0 { A_00b411b0 s; char y[13884]; int n; char w[352]; A_00b411b0 a[4]; } __attribute__((aligned(128)));
void f_00b411b0(T_00b411b0* t) { t->a[t->n++] = t->s; }
// as ._Z10f_00b411b0P10T_00b411b0 00b411b0
