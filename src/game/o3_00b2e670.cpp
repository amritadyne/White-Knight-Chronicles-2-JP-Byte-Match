extern "C" void stub_any();
#include "wkc2.h"
struct T_00b2e670 { volatile u32 a, b, c, d; };
void f_00b2e670(T_00b2e670* t) { t->b = t->a; t->d = t->b; }
// as ._Z10f_00b2e670P10T_00b2e670 00b2e670
