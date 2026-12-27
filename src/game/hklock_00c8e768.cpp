extern "C" void stub_any();
#include "wkc2.h"
template <class T_00c8e768> struct Ar_00c8e768 { T_00c8e768* d; int n; int cap; T_00c8e768& operator[](int i) { return d[i]; } };
struct ND_00c8e768 { ND_00c8e768* nx; };
struct FL_00c8e768 { ND_00c8e768* h; int n; ND_00c8e768* get() { ND_00c8e768* r = h; if (r) { n--; h = r->nx; } return r; } };
struct SY_00c8e768 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void go(ND_00c8e768**, int, int, void*); };
struct T_00c8e768 { int z; SY_00c8e768* s; int y[8]; FL_00c8e768 f[17]; int sz[17]; void fl(int i, void* x) { int m = sz[i]; FL_00c8e768& f_ = f[i]; int n = f_.n; ND_00c8e768* b[4]; while (n > 0) { int k = n > 4 ? 4 : n; for (int j = 0; j < k; j++) b[j] = f_.get(); n -= k; s->go(b, k, m, x); } } };
extern "C" void fn_00c8e768(T_00c8e768* t, int i, void* x) { t->fl(i, x); }
// as .fn_00c8e768 00c8e768
