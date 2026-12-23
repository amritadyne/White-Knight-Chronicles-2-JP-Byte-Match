extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct FL;
struct ND;
extern "C" { void* fn_00bb31f0(u32); void fn_00bada44(void*); ND* fn_010574a4(void*, int, int); }
struct ND { ND* nx; };
struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } else r = fn_010574a4(this, 1, 57); return r; } };
struct Ma { int z[12]; FL f; ND* al() { FL& g = f; ND* r = g.h; if (r) { g.n--; g.h = r->nx; return r; } return fn_010574a4(this, 1, 57); } };
struct M1 { Ma* f_0; };
extern __thread M1 tls_00bdd1b0_0;
static inline ND* mk(ND* x) { ND* p = tls_00bdd1b0_0.f_0->al(); p->nx = x; return p; }
struct T { ND** d; int n; bool own; ~T(); };
extern "C" ND* fn_00f8b6d0(T* t, ND* x) { ND** o = t->d; t->d = new ND*[t->n + 1]; bool& w = t->own; w = true; for (int i = 0; i < t->n; i++) t->d[i] = o[i]; if (w) { if (o) fn_00bada44(o); } w = true; t->n++; t->d[t->n - 1] = mk(x); return t->d[t->n - 1]; }
// as .fn_00f8b6d0 00f8b6d0
