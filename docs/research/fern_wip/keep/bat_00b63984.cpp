#include "wkc2.h"
struct B { char* rel(int o) { return (char*)this + o; } }; struct T { int x[4]; int a16; int y[5]; u32 n; int a44; };
u32 f(T* t, int k) { int** e = (int**)(((B*)t)->rel(t->a44) + t->a16); for (u32 i = 0; i < t->n; i++) if (*e[i] == k) return i; return 0; }
// as ._Z1fP1Ti 00b63984
