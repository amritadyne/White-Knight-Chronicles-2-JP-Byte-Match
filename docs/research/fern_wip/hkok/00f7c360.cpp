extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct T { int z; s16* p; };
struct M { vf v[3]; };
extern const vf G;
extern "C" void fn_00f7c360(T* t, M* m, int i, vf* o) { vf r = G; for (; i != -1; i = t->p[i]) r = vec_madd(r, m[i].v[2], (vf)(0.0f, 0.0f, 0.0f, 0.0f)); *o = r; }
// as .fn_00f7c360 00f7c360
