extern "C" void stub_any();
#include "wkc2.h"
struct E { int k, a, b; }; struct B { char* rel(int o) { return (char*)this + o; } }; struct T { int x[4]; int a16; char y[28]; int a48; u16 n; u16 z[2]; u16 d; };
u32 f(T* t, int k) { u32 n = t->n; E* e = (E*)(((B*)t)->rel(t->a48) + t->a16); for (u32 i = 0; i < n; ++i, ++e) if (e->k == k) return i; return t->d; }
// as ._Z1fP1Ti 00b5dcb0
