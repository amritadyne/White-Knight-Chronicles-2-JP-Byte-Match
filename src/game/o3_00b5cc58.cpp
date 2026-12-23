extern "C" void stub_any();
#include "wkc2.h"
struct E_00b5cc58 { int k; int a, b; }; struct T_00b5cc58 { int x[5]; u32 n; int z; E_00b5cc58* d; };
u32 f_00b5cc58(T_00b5cc58* t, int k) { for (u32 i = 0; i < t->n; i++) if (t->d[i].k == k) return i; return 0; }
// as ._Z10f_00b5cc58P10T_00b5cc58i 00b5cc58
