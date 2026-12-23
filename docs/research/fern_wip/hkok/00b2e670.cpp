extern "C" void stub_any();
#include "wkc2.h"
struct T { volatile u32 a, b, c, d; };
void f(T* t) { t->b = t->a; t->d = t->b; }
// as ._Z1fP1T 00b2e670
