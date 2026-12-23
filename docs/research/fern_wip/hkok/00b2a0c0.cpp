extern "C" void stub_any();
#include "wkc2.h"
struct Rc { char x[768]; int a; char y[8]; u16 s; bool b; char z; };
struct T { u32 n; int y[2]; Rc* d; };
void f(T* t, u32 i) { if (i >= t->n) __asm__ volatile ("tw 31,1,1"); Rc* r = &t->d[i]; r->b = 0; r->a = 0; r->s = 0; }
// as ._Z1fP1Tj 00b2a0c0
