extern "C" void stub_any();
#include "wkc2.h"
struct E_00b78680 { u8 k; char x[7]; }; struct T_00b78680 { int x; u8 n; char y[27]; E_00b78680 e[1]; };
bool f_00b78680(T_00b78680* t, int k) { for (u32 i = 0; i < t->n; i++) if ((k & 255) == t->e[i].k) return true; return false; }
// as ._Z10f_00b78680P10T_00b78680i 00b78680
