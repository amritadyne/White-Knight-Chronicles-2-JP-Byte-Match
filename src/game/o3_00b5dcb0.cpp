extern "C" void stub_any();
#include "wkc2.h"
struct E_00b5dcb0 { int k, a, b; }; struct B_00b5dcb0 { char* rel(int o) { return (char*)this + o; } }; struct T_00b5dcb0 { int x[4]; int a16; char y[28]; int a48; u16 n; u16 z[2]; u16 d; };
u32 f_00b5dcb0(T_00b5dcb0* t, int k) { u32 n = t->n; E_00b5dcb0* e = (E_00b5dcb0*)(((B_00b5dcb0*)t)->rel(t->a48) + t->a16); for (u32 i = 0; i < n; ++i, ++e) if (e->k == k) return i; return t->d; }
// as ._Z10f_00b5dcb0P10T_00b5dcb0i 00b5dcb0
