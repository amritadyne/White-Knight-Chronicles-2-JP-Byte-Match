extern "C" void stub_any();
#include "wkc2.h"
struct N_00b3824c { int a; N_00b3824c* nx; }; struct T_00b3824c { int x[2]; N_00b3824c* h; };
N_00b3824c* f_00b3824c(T_00b3824c* t) { N_00b3824c* p = t->h; if (!p) __asm__ volatile ("tw 31,1,1"); t->h = p->nx; p->nx = 0; return p; }
// as ._Z10f_00b3824cP10T_00b3824c 00b3824c
