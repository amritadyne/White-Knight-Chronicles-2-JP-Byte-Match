extern "C" void stub_any();
#include "wkc2.h"
struct T_00b4ac74 { char x[32]; int a; char y[16]; u32 b; };
static inline u32 g(int x) { switch (x) { case 2: return 2; case 7: return 4; } return 1; }
void f_00b4ac74(T_00b4ac74* t, int x) { t->a = x; t->b = g(x); }
// as ._Z10f_00b4ac74P10T_00b4ac74i 00b4ac74
