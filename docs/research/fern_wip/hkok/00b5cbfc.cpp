extern "C" void stub_any();
#include "wkc2.h"
struct E { int k; int a, b; }; struct T { int x[4]; u32 n; int z; E* d; };
u32 f(T* t, int k) { for (u32 i = 0; i < t->n; i++) if (t->d[i].k == k) return i; return 0; }
// as ._Z1fP1Ti 00b5cbfc
