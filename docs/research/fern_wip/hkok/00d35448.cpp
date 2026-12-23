extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
struct ND { ND* nx; ND* pv; };
struct Ma;
extern "C" void fn_00c8e590(Ma*, int, ND*, int);
struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } };
struct Ma { int z[9]; int lim; FL f[8]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct M1 { Ma* f_0; };
extern __thread M1 tls_00bdd1b0_0;
template<int K> struct Ls { ND* h; int n; void rm(ND* p) { ND* x = p->nx; ND* y = p->pv; if (x) x->pv = y; if (y) y->nx = x; else h = x; n--; tls_00bdd1b0_0.f_0->rel(p, K, 7); } ~Ls() { while (h) { rm(h); } } };
extern "C" void fn_00bc8190(void*);
struct T { void operator delete(void* p) { fn_00bc8190(p); } virtual ~T(); Ls<4> a; int z; Ls<5> b; };
T::~T() {}
// as ._ZN1TD0Ev 00d35448
