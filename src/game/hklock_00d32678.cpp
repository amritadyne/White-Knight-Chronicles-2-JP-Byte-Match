extern "C" void stub_any();
#include "wkc2.h"
struct ND_00d32678 { ND_00d32678* nx; ND_00d32678* pv; };
struct Ma_00d32678;
extern "C" void fn_00c8e590(Ma_00d32678*, int, ND_00d32678*, int);
struct FL_00d32678 { ND_00d32678* h; int n; void put(ND_00d32678* p) { n++; p->nx = h; h = p; } };
struct Ma_00d32678 { int z[9]; int lim; FL_00d32678 f[8]; void rel(ND_00d32678* p, int k, int s) { if (f[k].n < lim) { FL_00d32678* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct M1_00d32678 { Ma_00d32678* f_0; };
extern __thread M1_00d32678 tls_00bdd1b0_0;
template<int K> struct Ls_00d32678 { ND_00d32678* h; int n; void rm(ND_00d32678* p) { ND_00d32678* x = p->nx; ND_00d32678* y = p->pv; if (x) x->pv = y; if (y) y->nx = x; else h = x; n--; tls_00bdd1b0_0.f_0->rel(p, K, 7); } ~Ls_00d32678() { while (h) { rm(h); } } };
struct T_00d32678 { virtual ~T_00d32678(); Ls_00d32678<4> a; int z; Ls_00d32678<5> b; };
T_00d32678::~T_00d32678() {}
// as ._ZN10T_00d32678D1Ev 00d32678
