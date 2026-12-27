extern "C" void stub_any();
#include "wkc2.h"
struct E_00b5cbfc { int k; int a, b; }; struct T_00b5cbfc { int x[4]; u32 n; int z; E_00b5cbfc* d; };
u32 f_00b5cbfc(T_00b5cbfc* t, int k) { for (u32 i = 0; i < t->n; i++) if (t->d[i].k == k) return i; return 0; }
// as ._Z10f_00b5cbfcP10T_00b5cbfci 00b5cbfc
