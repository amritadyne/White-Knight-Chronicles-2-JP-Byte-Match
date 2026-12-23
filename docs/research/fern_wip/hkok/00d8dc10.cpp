extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct Hk { vf* d; int n; u32 cap; };
struct M { float f[12]; };
struct T { int z[16]; M* d; int y[2]; int n; };
extern "C" void fn_00c86700(Hk*, int, int);
extern "C" void fn_00d8dc10(T* t, Hk* o) { int n = t->n; int c = o->cap & 0x3fffffff; if (c < n) { int m = c * 2; fn_00c86700(o, n < m ? m : n, 16); } o->n = n; for (int i = 0; i < t->n; i++) { float* p = &t->d[i / 4].f[i & 3]; float a = p[0], b = p[4], c = p[8]; union { vf v; float f[4]; int w[4]; } u; u.f[0] = a; u.f[1] = b; u.f[2] = c; u.w[3] = 0; o->d[i] = u.v; } }
// as .fn_00d8dc10 00d8dc10
