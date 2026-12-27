extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f29bf0> struct Ar_00f29bf0 { T_00f29bf0* d; int n; int cap; T_00f29bf0& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct R_00f29bf0 { int z[6]; char* d; };
struct P_00f29bf0 { R_00f29bf0* r; int i; };
struct G_00f29bf0 { char* k; int n; int c; };
struct V5_00f29bf0 { vf v[5]; };
struct T_00f29bf0 { int z[2]; G_00f29bf0* g; int y[2]; P_00f29bf0* p; };
extern "C" void fn_00f29bf0(T_00f29bf0* t, int i, vf* v) { G_00f29bf0& g = t->g[i]; for (int j = 0; j < g.n; j++) { P_00f29bf0& p = t->p[(int)&g.k[j]]; ((V5_00f29bf0*)p.r->d)[p.i].v[2] = *v; } }
// as .fn_00f29bf0 00f29bf0
