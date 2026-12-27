extern "C" void stub_any();
#include "wkc2.h"
struct T_00b6bae4 { int x[4]; u32 a16; int y[3]; int a32; int z; u32 a40;  }; struct U_00b6bae4 { int x[10]; u32 n; u32* p; };
void f_00b6bae4(T_00b6bae4* t, U_00b6bae4* u, u32 n) { if (n == 0) return; u32 c = t->a40; u->n = n; if (c == 0) { c = t->a16; t->a40 = c; } u32* p = (u32*)((c + 7) & ~7); t->a40 = (u32)(p + n); u->p = p; for (u32 i = 0; i < n; i++) p[i] = 0; t->a32++; }
// as ._Z10f_00b6bae4P10T_00b6bae4P10U_00b6bae4j 00b6bae4
