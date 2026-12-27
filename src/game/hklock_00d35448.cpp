extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
struct ND_00d35448 { ND_00d35448* nx; ND_00d35448* pv; };
struct Ma_00d35448;
extern "C" void fn_00c8e590(Ma_00d35448*, int, ND_00d35448*, int);
struct FL_00d35448 { ND_00d35448* h; int n; void put(ND_00d35448* p) { n++; p->nx = h; h = p; } };
struct Ma_00d35448 { int z[9]; int lim; FL_00d35448 f[8]; void rel(ND_00d35448* p, int k, int s) { if (f[k].n < lim) { FL_00d35448* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct M1_00d35448 { Ma_00d35448* f_0; };
extern __thread M1_00d35448 tls_00bdd1b0_0;
template<int K> struct Ls_00d35448 { ND_00d35448* h; int n; void rm(ND_00d35448* p) { ND_00d35448* x = p->nx; ND_00d35448* y = p->pv; if (x) x->pv = y; if (y) y->nx = x; else h = x; n--; tls_00bdd1b0_0.f_0->rel(p, K, 7); } ~Ls_00d35448() { while (h) { rm(h); } } };
extern "C" void fn_00bc8190(void*);
struct T_00d35448 { void operator delete(void* p) { fn_00bc8190(p); } virtual ~T_00d35448(); Ls_00d35448<4> a; int z; Ls_00d35448<5> b; };
T_00d35448::~T_00d35448() {}
// as ._ZN10T_00d35448D0Ev 00d35448
