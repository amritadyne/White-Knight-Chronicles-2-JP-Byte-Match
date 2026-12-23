extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
typedef __vector float vf;
struct R { int z[6]; char* d; };
struct P { R* r; int i; };
struct G { char* k; int n; int c; };
struct V5 { vf v[5]; };
struct T { int z[2]; G* g; int y[2]; P* p; };
extern "C" void fn_00f29bf0(T* t, int i, vf* v) { G& g = t->g[i]; for (int j = 0; j < g.n; j++) { P& p = t->p[(int)&g.k[j]]; ((V5*)p.r->d)[p.i].v[2] = *v; } }
// as .fn_00f29bf0 00f29bf0
