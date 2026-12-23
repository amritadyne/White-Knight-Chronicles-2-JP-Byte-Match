extern "C" void stub_any();
extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct ND { ND* nx; };
struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } };
struct SY { virtual void v0(); virtual void v1(); virtual void v2(); virtual void go(ND**, int, int, void*); };
struct T { virtual ~T(); void all() { for (int i = 16; i >= 0; i--) if (f[i].n) fl(i, 0); } SY* s; int y[8]; FL f[17]; int sz[17]; void fl(int i, void* x) { int m = sz[i]; FL& f_ = f[i]; int n = f_.n; ND* b[4]; while (n > 0) { int k = n > 4 ? 4 : n; for (int j = 0; j < k; j++) b[j] = f_.get(); n -= k; s->go(b, k, m, x); } } };
extern void (*G)(T*);
T::~T() { for (int i = 16; i >= 0; i--) if (f[i].n) fl(i, 0); G(this); }
// as ._ZN1TD1Ev 00c8f3e8
