extern "C" void stub_any();
#include "wkc2.h"
struct T_00b6096c { int x[2]; u32 n; int c; int y[2]; int a, b; };
u32 f_00b6096c(T_00b6096c* t, u32 i) { if (t->n > i) return 7; t->b = 0; t->a = 0; return t->c != 1 ? 9 : 0; }
// as ._Z10f_00b6096cP10T_00b6096cj 00b6096c
