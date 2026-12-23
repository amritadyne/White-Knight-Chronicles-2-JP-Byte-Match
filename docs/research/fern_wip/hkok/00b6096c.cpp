extern "C" void stub_any();
#include "wkc2.h"
struct T { int x[2]; u32 n; int c; int y[2]; int a, b; };
u32 f(T* t, u32 i) { if (t->n > i) return 7; t->b = 0; t->a = 0; return t->c != 1 ? 9 : 0; }
// as ._Z1fP1Tj 00b6096c
