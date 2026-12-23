extern "C" void stub_any();
#include "wkc2.h"
struct ND_00ca7ad0 { ND_00ca7ad0* nx; };
struct FL_00ca7ad0 { ND_00ca7ad0* h; int n; ND_00ca7ad0* get() { ND_00ca7ad0* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND_00ca7ad0* p) { n++; p->nx = h; h = p; } };
extern "C" { void fn_00c8f930(struct MM_00ca7ad0*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00c97520(void*); void fn_00c922e8(void*); void fn_00cd8650(void*); void fn_00cb6928(void*); }
struct MM_00ca7ad0 { char z[36]; int lim; FL_00ca7ad0 f[17]; void rel(ND_00ca7ad0* p, int k, int s) { if (f[k].n < lim) { FL_00ca7ad0* q = &f[k]; q->put(p); } else fn_00c8e590(this, k, p, s); } };
struct MT_00ca7ad0 { MM_00ca7ad0* f_0; };
extern __thread MT_00ca7ad0 tls_00bdd1b0_0;
struct B0_00ca7ad0 { virtual ~B0_00ca7ad0() {} };
struct RO_00ca7ad0 : B0_00ca7ad0 { u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00ca7ad0*)p)->size, 27); } };
struct X_00ca7ad0 : RO_00ca7ad0 { virtual ~X_00ca7ad0() {} };
struct Y_00ca7ad0 : X_00ca7ad0 { virtual ~Y_00ca7ad0() {} };
template <class T_00ca7ad0> struct Hk_00ca7ad0 { T_00ca7ad0* d; int n; int cap; T_00ca7ad0& operator[](int i) { return d[i]; } void cd() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ca7ad0), 24); d = 0; n = 0; cap = (cap & 0x40000000) | 0x80000000; } ~Hk_00ca7ad0() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T_00ca7ad0), 24); } };
struct Q_00ca7ad0 { int sz; int cur; Hk_00ca7ad0<void*> a; void clr() { Hk_00ca7ad0<void*>& a = this->a; for (int i = 0; i < a.n; i++) fn_00c8f930(tls_00bdd1b0_0.f_0, a[i], sz, 1); a.cd(); cur = sz; } ~Q_00ca7ad0() { clr(); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND_00ca7ad0*)p, 2, 22); } };
struct T_00ca7ad0 : X_00ca7ad0 { Q_00ca7ad0* q; int x; virtual ~T_00ca7ad0(); };
T_00ca7ad0::~T_00ca7ad0() { if (!x) delete q; }
// as ._ZN10T_00ca7ad0D0Ev 00ca7ad0
