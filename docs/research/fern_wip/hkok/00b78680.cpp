extern "C" void stub_any();
#include "wkc2.h"
struct E { u8 k; char x[7]; }; struct T { int x; u8 n; char y[27]; E e[1]; };
bool f(T* t, int k) { for (u32 i = 0; i < t->n; i++) if ((k & 255) == t->e[i].k) return true; return false; }
// as ._Z1fP1Ti 00b78680
