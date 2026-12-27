extern "C" void stub_any();
#include "wkc2.h"
struct Rc_00b2a0c0 { char x[768]; int a; char y[8]; u16 s; bool b; char z; };
struct T_00b2a0c0 { u32 n; int y[2]; Rc_00b2a0c0* d; };
void f_00b2a0c0(T_00b2a0c0* t, u32 i) { if (i >= t->n) __asm__ volatile ("tw 31,1,1"); Rc_00b2a0c0* r = &t->d[i]; r->b = 0; r->a = 0; r->s = 0; }
// as ._Z10f_00b2a0c0P10T_00b2a0c0j 00b2a0c0
