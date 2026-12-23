extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f7c360> struct Ar_00f7c360 { T_00f7c360* d; int n; int cap; T_00f7c360& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct T_00f7c360 { int z; s16* p; };
struct M_00f7c360 { vf v[3]; };
extern const vf G;
extern "C" void fn_00f7c360(T_00f7c360* t, M_00f7c360* m, int i, vf* o) { vf r = G; for (; i != -1; i = t->p[i]) r = vec_madd(r, m[i].v[2], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); *o = r; }
// as .fn_00f7c360 00f7c360
