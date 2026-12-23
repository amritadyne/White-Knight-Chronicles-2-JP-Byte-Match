extern "C" void stub_any();
#include "wkc2.h"
typedef __vector float vf;
struct S_00f7c670 { int z; u8 on; };
struct X3_00f7c670 { vf v[3]; };
struct T_00f7c670 { int z[3]; S_00f7c670** a; int n; X3_00f7c670* x; };
extern "C" void fn_00f7c670(T_00f7c670* t, X3_00f7c670* o) { int n = t->n; for (int i = 0; i < n; i++) if (t->a[i]->on) o[i].v[0] = t->x[i].v[0]; }
// as .fn_00f7c670 00f7c670
