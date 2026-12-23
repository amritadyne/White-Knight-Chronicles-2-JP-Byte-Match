extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f8b6d0> struct Ar_00f8b6d0 { T_00f8b6d0* d; int n; int cap; T_00f8b6d0& operator[](int i) { return d[i]; } };
struct FL_00f8b6d0;
struct ND_00f8b6d0;
extern "C" { void* fn_00bb31f0(u32); void fn_00bada44(void*); ND_00f8b6d0* fn_010574a4(void*, int, int); }
struct ND_00f8b6d0 { ND_00f8b6d0* nx; };
struct FL_00f8b6d0 { ND_00f8b6d0* h; int n; ND_00f8b6d0* get() { ND_00f8b6d0* r = h; if (r) { n--; h = r->nx; } else r = fn_010574a4(this, 1, 57); return r; } };
struct Ma_00f8b6d0 { int z[12]; FL_00f8b6d0 f; ND_00f8b6d0* al() { FL_00f8b6d0& g = f; ND_00f8b6d0* r = g.h; if (r) { g.n--; g.h = r->nx; return r; } return fn_010574a4(this, 1, 57); } };
struct M1_00f8b6d0 { Ma_00f8b6d0* f_0; };
extern __thread M1_00f8b6d0 tls_00bdd1b0_0;
static inline ND_00f8b6d0* mk(ND_00f8b6d0* x) { ND_00f8b6d0* p = tls_00bdd1b0_0.f_0->al(); p->nx = x; return p; }
struct T_00f8b6d0 { ND_00f8b6d0** d; int n; bool own; ~T_00f8b6d0(); };
extern "C" ND_00f8b6d0* fn_00f8b6d0(T_00f8b6d0* t, ND_00f8b6d0* x) { ND_00f8b6d0** o = t->d; t->d = new ND_00f8b6d0*[t->n + 1]; bool& w = t->own; w = true; for (int i = 0; i < t->n; i++) t->d[i] = o[i]; if (w) { if (o) fn_00bada44(o); } w = true; t->n++; t->d[t->n - 1] = mk(x); return t->d[t->n - 1]; }
// as .fn_00f8b6d0 00f8b6d0
