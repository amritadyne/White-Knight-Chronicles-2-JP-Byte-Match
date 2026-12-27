extern "C" void stub_any();
extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
template <class T_00c8f3e8> struct Ar_00c8f3e8 { T_00c8f3e8* d; int n; int cap; T_00c8f3e8& operator[](int i) { return d[i]; } };
struct ND_00c8f3e8 { ND_00c8f3e8* nx; };
struct FL_00c8f3e8 { ND_00c8f3e8* h; int n; ND_00c8f3e8* get() { ND_00c8f3e8* r = h; if (r) { n--; h = r->nx; } return r; } };
struct SY_00c8f3e8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void go(ND_00c8f3e8**, int, int, void*); };
struct T_00c8f3e8 { virtual ~T_00c8f3e8(); void all() { for (int i = 16; i >= 0; i--) if (f[i].n) fl(i, 0); } SY_00c8f3e8* s; int y[8]; FL_00c8f3e8 f[17]; int sz[17]; void fl(int i, void* x) { int m = sz[i]; FL_00c8f3e8& f_ = f[i]; int n = f_.n; ND_00c8f3e8* b[4]; while (n > 0) { int k = n > 4 ? 4 : n; for (int j = 0; j < k; j++) b[j] = f_.get(); n -= k; s->go(b, k, m, x); } } };
extern void (*G)(T_00c8f3e8*);
T_00c8f3e8::~T_00c8f3e8() { for (int i = 16; i >= 0; i--) if (f[i].n) fl(i, 0); G(this); }
// as ._ZN10T_00c8f3e8D1Ev 00c8f3e8
