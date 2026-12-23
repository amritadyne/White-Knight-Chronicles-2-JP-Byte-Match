extern "C" void stub_any();
#include "wkc2.h"
struct N { int a; N* nx; }; struct T { int x[2]; N* h; };
N* f(T* t) { N* p = t->h; if (!p) __asm__ volatile ("tw 31,1,1"); t->h = p->nx; p->nx = 0; return p; }
// as ._Z1fP1T 00b3824c
