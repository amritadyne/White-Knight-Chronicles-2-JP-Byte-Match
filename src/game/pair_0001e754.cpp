#include "wkc2.h"
#include "wkc2.h"
struct E { int n; int k; int z; u8 d; char z1[63]; }; struct S { char z[20084]; E* e; }; extern "C" void fn_00bc3210(int);
extern "C" void fn_0001e754(S* s, int k, int f) { E* e = s->e; for (int i = 0; i < 128; i++, e++) { if (e->n > 0 && e->k == k) { if (f) e->n = 0; else { e->n--; if (e->n > 0) continue; } fn_00bc3210(e->k); e->d = 1; } } }
