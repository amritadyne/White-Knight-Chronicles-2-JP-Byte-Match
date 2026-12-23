extern "C" void stub_any();
#include "wkc2.h"
typedef __vector float vf;
struct S { int z; u8 on; };
struct X3 { vf v[3]; };
struct T { int z[3]; S** a; int n; X3* x; };
extern "C" void fn_00f7c3c0(T* t, X3* x, X3* o) { int n = t->n; for (int i = 0; i < n; i++) if (t->a[i]->on) o[i].v[0] = x[i].v[0]; }
// as .fn_00f7c3c0 00f7c3c0
